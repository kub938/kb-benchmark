#!/usr/bin/env python3
"""모듈 관계도(module-map/)를 만들고, 이슈마다 채운다.

모듈은 코드가 든 폴더 하나다. 모듈은 areas.json 의 공식 기능 영역으로 묶어 보여 준다.
관계는 코드에서 다시 계산하고, Claude 가 쓴 설명(notes.json)만 이어서 쌓는다.

  calls   <도구 DB> <출력>               codebase-memory-mcp 가 찾은 Java 호출을 파일 단위로 뽑는다
  plan    <이름=코드 폴더>... <출력>   설명이 필요한 모듈을 모아 묶음으로 나눈다
  areas   <관계도> <출력>                공식 설명이 없는 영역과 그 모듈 설명을 모은다
  collect <묶음 폴더> <관계도>           Claude 가 쓴 모듈 설명을 검사해 관계도에 넣는다
  refresh <코드> <관계도>                현재 코드로 관계를 계산하고 설명을 붙인다
  expand  <코드> <관계도> <선택> <출력>  고른 모듈과 직접 이어진 파일을 후보로 펼친다
  merge   <코드> <관계도> <이슈 폴더> <기록>...  읽은 파일의 설명만 골라 저장한다
  check   <코드> <후보 파일> <기록>      분석한 Claude 가 후보 파일을 끝까지 읽었는지 확인한다

refresh 와 expand 는 환경 변수 CALLS 에 적힌 파일(calls 의 출력)이 있으면 관계에 더한다. 변수의 타입으로만
알 수 있는 호출(dao.relationshipDAO().find())은 이름이 코드에 나오지 않아 code_relations.py 로는 찾지 못한다.

refresh 는 문서를 새로 덮어쓰며 설명과 코드가 어긋난 표시(⚠)는 남기지 않는다. MARK_CHANGED=1 이면 표시를 붙인다.
분석하는 Claude 가 새로 쓸 설명을 고를 때 보는 임시 사본에만 쓴다.

파이썬 표준 라이브러리만 쓴다.
"""
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import code_relations as kb

SCHEMA_ROOT = "openmetadata-spec/src/main/resources/json/schema/"
UI_ROOT = "openmetadata-ui/src/main/resources/ui/src/"
CORE_ROOT = "openmetadata-ui-core-components/src/main/resources/ui/src/"
CORE_NAME = "@openmetadata/ui-core-components"
KINDS = {"ref": "참조", "call": "호출", "schema": "스키마", "api": "API", "twin": "짝 구현"}
MAX_AREAS, MAX_MODULES, MAX_LINKED = 5, 10, 300  # 고르는 영역, 모듈, 이어진 후보 파일의 최대 수
MAX_DESC, MAX_NOTE = 300, 600                    # 모듈 설명, 파일 설명의 최대 글자 수
BATCH = 60                                       # 한 번에 설명할 모듈 수
LEGEND = "경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다."
IMPORT = re.compile(r"""\b(?:import|export)\s+(?:type\s+)?([^'";]*?)\s*from\s*['"]([^'"\n]+)['"]"""
                    r"""|(?:\bimport|\brequire)\s*\(?\s*['"]([^'"\n]+)['"]""")
JAVA_TYPE = re.compile(r'"javaType"\s*:\s*"([\w.]+)"')
JAVA_SYMBOL = re.compile(r"^\s*(?:@\w+\s+)*(?:(?:public|protected|private|static|final|abstract|sealed|default|synchronized)\s+)+"
                         r"(?:(?:class|interface|enum|record)\s+(\w+)|(?:<[^>\n]+>\s*)?[\w.<>,?\[\] ]+?\s+(\w+)\s*\()", re.M)
TS_SYMBOL = re.compile(r"^\s*export\s+(?:default\s+)?(?:declare\s+)?(?:abstract\s+)?(?:async\s+)?"
                       r"(?:const|let|function\*?|class|interface|type|enum)\s+(\w+)", re.M)
LICENSE = re.compile(r"\A\s*/\*.*?\*/", re.S)
DOC = re.compile(r"/\*\*(.*?)\*/\s*(?:@[\w.]+(?:\([^)]*\))?\s*)*(?:export\s+|public\s+|abstract\s+|final\s+|default\s+)*(?:class|interface|record|enum|const|function)\b", re.S)


def digest(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


def load(path, default=None):
    path = Path(path)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def dump(path, data, **kw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True, **kw) + "\n", encoding="utf-8")


def folder(path: str) -> str:
    return path.rsplit("/", 1)[0] if "/" in path else "."


# ---------- 코드에서 관계 찾기 ----------

def read_schemas(root: Path) -> dict:
    base = root / SCHEMA_ROOT
    return {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8", errors="ignore")
            for p in sorted(base.rglob("*.json")) if not p.is_symlink()} if base.is_dir() else {}


def schema_types(schemas: dict) -> dict:
    """빌드할 때 스키마에서 만들어지는 Java 클래스 이름 -> 스키마 파일"""
    out, guess = {}, {}
    for p, s in schemas.items():
        for name in JAVA_TYPE.findall(s):
            out.setdefault(name, p)
        # javaType 이 없으면 폴더가 패키지, 파일 이름이나 정의 이름이 클래스 이름이 된다
        key = p[len(SCHEMA_ROOT):-5]
        package = ".".join(["org.openmetadata.schema", *key.split("/")[:-1]])
        names = [key.split("/")[-1]]
        try:
            data = json.loads(s)
            names += [n for k in ("definitions", "properties") for n in (data.get(k) or {})]
        except (ValueError, AttributeError):
            pass
        for i, n in enumerate(names):
            if n:
                guess.setdefault((i > 0, f"{package}.{n[0].upper()}{n[1:]}"), p)
    for (_, name), p in sorted(guess.items()):
        out.setdefault(name, p)
    return out


def schema_links(src: dict, schemas: dict) -> dict:
    """코드 파일 -> {스키마 파일: 횟수}, 스키마 파일 -> {참조하는 스키마 파일: 횟수}"""
    types, by_package = schema_types(schemas), defaultdict(dict)
    for full, p in types.items():
        package, name = full.rsplit(".", 1)
        by_package[package][name] = p
    links = defaultdict(Counter)
    for p, s in src.items():
        if p.endswith(".java"):
            for full, wildcard in kb.JAVA_IMPORT.findall(s):
                if not full.startswith("org.openmetadata."):
                    continue
                if wildcard and full in by_package:
                    words = set(re.findall(r"\b[A-Z]\w*", kb.COMMENT.sub("", s)))
                    for name in sorted(words & by_package[full].keys()):
                        links[p][by_package[full][name]] += 1
                    continue
                parts = full.split(".")
                target = next((types[n] for i in range(len(parts), 3, -1) if (n := ".".join(parts[:i])) in types), None)
                if target:
                    links[p][target] += 1
        else:
            for _, a, b in IMPORT.findall(kb.COMMENT.sub("", s)):
                spec = a or b
                if spec.startswith(".") and "generated/" in spec:
                    target = SCHEMA_ROOT + spec.split("generated/", 1)[1] + ".json"
                    if target in schemas:
                        links[p][target] += 1
    for p, s in schemas.items():
        for ref in re.findall(r'"\$ref"\s*:\s*"([^"#]+\.json)', s):
            target = os.path.normpath(os.path.join(os.path.dirname(p), ref))
            if target in schemas and target != p:
                links[p][target] += 1
    return links


def alias_refs(src: dict) -> dict:
    """화면의 별칭 import 를 실제 파일로 잇는다. 공용 컴포넌트 패키지는 이름이 정의된 파일까지 따라간다."""
    def find(base):
        return next((base + x for x in ("", ".ts", ".tsx", "/index.ts", "/index.tsx") if base + x in src), None)

    cleaned = {}

    def clean(p):
        if p not in cleaned:
            cleaned[p] = kb.COMMENT.sub("", src[p])
        return cleaned[p]

    def resolve(p, spec):
        if spec.startswith("@/") and p.startswith(CORE_ROOT):
            return find(CORE_ROOT + spec[2:])
        if spec == CORE_NAME or spec.startswith(CORE_NAME + "/"):
            return find((CORE_ROOT + spec[len(CORE_NAME) + 1:]).rstrip("/"))
        if spec.startswith("."):
            return find(os.path.normpath(os.path.join(os.path.dirname(p), spec)))
        return None

    exports = {}

    def exported(p):
        """index 파일이 내보내는 이름 -> 정의된 파일"""
        if p in exports:
            return exports[p]
        exports[p] = out = {name: p for name in TS_SYMBOL.findall(clean(p))}
        for m in re.finditer(r"\bexport\s+(?:type\s+)?(\*(?:\s+as\s+\w+)?|\{[^}]*\})\s*from\s*['\"]([^'\"\n]+)['\"]", clean(p)):
            target = resolve(p, m[2])
            if not target:
                continue
            inner = exported(target)
            if m[1] == "*":
                for name, q in inner.items():
                    out.setdefault(name, q)
            elif m[1].startswith("*"):
                out.setdefault(m[1].split()[-1], target)
            else:
                for item in m[1].strip("{} \n").split(","):
                    names = re.sub(r"^\s*type\s+", "", item).split(" as ")
                    if names[0].strip():
                        out[names[-1].strip()] = inner.get(names[0].strip(), target)
        return out

    refs = defaultdict(Counter)
    for p in src:
        if p.endswith(".java"):
            continue
        for what, a, b in IMPORT.findall(clean(p)):
            spec = a or b
            if spec.startswith("."):
                continue  # 상대 경로는 code_relations.ts_refs 가 찾는다
            target = resolve(p, spec)
            if not target:
                continue
            names = re.search(r"\{([^}]*)\}", what)
            found = set()
            if names and os.path.basename(target).startswith("index."):
                table = exported(target)
                for item in names[1].split(","):
                    name = re.sub(r"^\s*type\s+", "", item).split(" as ")[0].strip()
                    if name:
                        found.add(table.get(name, target))
            for q in found or {target}:
                if q != p:
                    refs[p][q] += 1
    return refs


def symbols(path: str, text: str) -> list:
    body = kb.COMMENT.sub("", text)
    names = [a or b for a, b in JAVA_SYMBOL.findall(body)] if path.endswith(".java") else TS_SYMBOL.findall(body)
    return list(dict.fromkeys(names))


class Code:
    """코드 폴더 하나를 읽어 파일, 모듈, 관계를 계산한다."""

    def __init__(self, root):
        root = Path(root).resolve()
        self.src = kb.read_sources(root)
        self.schemas = read_schemas(root)
        self.hash = {p: digest(s) for p, s in self.src.items()}
        self.modules = defaultdict(list)
        for p in sorted(self.src):
            self.modules[folder(p)].append(p)

    def composition(self, module: str) -> str:
        return digest("\n".join(os.path.basename(p) for p in self.modules[module]))

    def symbols(self, path: str) -> list:
        return symbols(path, self.src[path])

    def relate(self):
        """쓰는 쪽 -> 쓰이는 쪽 방향의 관계. API 와 짝 구현은 양쪽 모두에 넣는다."""
        src = self.src
        ref = {p: Counter(c) for p, c in {**kb.java_refs(src), **kb.ts_refs(src)}.items()}
        for p, c in alias_refs(src).items():
            ref.setdefault(p, Counter()).update(c)
        call = defaultdict(dict)
        for p, q in load(os.environ.get("CALLS") or "-", []):
            if p in src and q in src and q not in ref.get(p, ()):
                call[p][q] = 1
        self.out = {
            "ref": ref,
            "call": call,
            "schema": schema_links(src, self.schemas),
            "api": {p: {q: 1 for q in t} for p, t in kb.api_links(src).items()},
            "twin": {p: {q: 1 for q in t} for p, t in kb.twins(src).items()},
        }
        self.into = {kind: defaultdict(dict) for kind in KINDS}
        for kind, table in self.out.items():
            for p, targets in table.items():
                for q, n in targets.items():
                    self.into[kind][q][p] = n
        self.degree = Counter()
        for kind in KINDS:
            for table in (self.out[kind], self.into[kind]):
                for p, t in table.items():
                    self.degree[p] += len(t)
        return self

    def near(self, path: str) -> list:
        """직접 이어진 파일 [(관계 설명, 상대 파일)]"""
        found = []
        for kind in KINDS:
            if kind in ("api", "twin"):
                found += [(KINDS[kind], q) for q in sorted(self.out[kind].get(path, {}))]
            else:
                found += [("이 스키마를 씀" if kind == "schema" else "이 파일을 씀", q) for q in sorted(self.into[kind].get(path, {}))]
                found += [("쓰는 스키마" if kind == "schema" else "이 파일이 씀", q) for q in sorted(self.out[kind].get(path, {}))]
        return found


# ---------- 영역 ----------

def glob_re(pattern: str) -> str:
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return out


class Areas:
    def __init__(self):
        data = load(Path(__file__).with_name("areas.json"))
        self.desc = {a["name"]: a["description"] for a in data["areas"] if a["description"]}
        self.rules = [(a["name"], a["side"], re.compile("(?:" + "|".join(map(glob_re, a["sources"])) + r")\Z")) for a in data["areas"]]

    def of(self, path: str) -> list:
        """파일이 속한 영역 모두. 공식 구분에 없으면 화면이나 패키지의 바로 아래 폴더 이름을 쓴다."""
        side, module = "java" if path.endswith(".java") else "ui", folder(path)
        found = {name for name, s, rule in self.rules if s == side and rule.match(path)}
        if found:
            return sorted(found)
        for root, label in ((UI_ROOT + "components/", "ui-components"), (UI_ROOT, "ui"), (CORE_ROOT, "ui-core")):
            if (module + "/").startswith(root):
                rest = module[len(root):].split("/")[0]
                return [f"{label}-{rest}" if rest else label]
        return [module.split("/")[0]]

    def members(self, code) -> dict:
        """영역 -> {모듈: 그 영역에 속한 파일}. 큰 폴더는 영역마다 일부 파일만 속할 수 있다."""
        out = defaultdict(lambda: defaultdict(list))
        for module, files in code.modules.items():
            for p in files:
                for area in self.of(p):
                    out[area][module].append(p)
        return out


# ---------- 설명 ----------

def valid_text(text, limit) -> str:
    """설명으로 쓸 수 있으면 한 줄로 다듬어 돌려주고, 아니면 빈 문자열을 돌려준다."""
    if not isinstance(text, str):
        return ""
    text = " ".join(text.split())
    if not 5 <= len(text) <= limit or re.search(r"(?<!\w)#\d+|이슈|\bissues?\b\s*#?\d|https?://", text, re.I):
        return ""
    return text


def baseline(code: Code, module: str) -> dict:
    """설명을 쓸 때의 코드 상태. 나중에 무엇이 바뀌었는지 비교한다."""
    return {os.path.basename(p): [code.hash[p], code.symbols(p)] for p in code.modules[module]}


def module_note(notes: dict, code: Code, module: str):
    """(설명 항목, 상태). 상태는 ok, changed(내용만 바뀜), stale(파일 구성이 달라짐), none"""
    entries = notes["modules"].get(module) or {}
    entry = entries.get(code.composition(module))
    if entry:
        same = all(entry["files"].get(os.path.basename(p), [None])[0] == code.hash[p] for p in code.modules[module])
        return entry, "ok" if same else "changed"
    if entries:
        return max(entries.values(), key=lambda e: e["seq"]), "stale"
    return None, "none"


def module_diff(entry: dict, code: Code, module: str) -> str:
    changed, plus, minus = [], [], []
    for p in code.modules[module]:
        name = os.path.basename(p)
        old_hash, old_symbols = entry["files"].get(name, [None, []])
        if old_hash != code.hash[p]:
            now = code.symbols(p)
            changed.append(name)
            plus += [s for s in now if s not in old_symbols]
            minus += [s for s in old_symbols if s not in now]

    def names(items, limit=12):
        return ", ".join(items[:limit]) + (f" 외 {len(items) - limit}개" if len(items) > limit else "")
    text = f"파일 {len(changed)}개 바뀜({names(changed, 6)})"
    text += f"; 새 이름: {names(plus)}" if plus else ""
    text += f"; 없어진 이름: {names(minus)}" if minus else ""
    return text if plus or minus else text + "; 이름은 그대로"


def empty_notes():
    return {"modules": {}, "files": {}, "areas": {}, "seq": 0}


def read_notes(folder_):
    return load(Path(folder_) / "notes.json") or empty_notes()


def module_digest(code: Code, module: str) -> str:
    """모듈 설명을 쓰는 데 필요한 요약: 파일마다 클래스와 함수 이름, 맨 위 설명 주석"""
    lines, files = [], code.modules[module]
    for p in files[:40]:
        text = LICENSE.sub("", code.src[p], count=1)
        doc = DOC.search(text)
        first = ""
        if doc:
            first = re.split(r"(?<=[.!?])\s|\s@\w", " ".join(re.sub(r"^\s*\*", "", doc[1], flags=re.M).split()))[0][:160]
        names = code.symbols(p)
        lines.append(f"- {os.path.basename(p)}: {', '.join(names[:14])}" + (f" 외 {len(names) - 14}개" if len(names) > 14 else "")
                     + (f" — {first}" if first else ""))
    if len(files) > 40:
        lines.append("- 그 밖의 파일: " + ", ".join(os.path.basename(p) for p in files[40:160]) + (f" 외 {len(files) - 160}개" if len(files) > 160 else ""))
    return "\n".join(lines)


# ---------- 명령 ----------

def cmd_calls(args):
    """타입을 분석해 확정한(lsp_) 호출만 쓴다. 이름만 맞춰 짐작한 호출과 import 관계는 틀린 것이 많아 뺀다."""
    db = sqlite3.connect(f"file:{args[0]}?mode=ro", uri=True)
    rows = db.execute("""select distinct a.file_path, b.file_path from edges e
        join nodes a on a.id = e.source_id join nodes b on b.id = e.target_id
        where e.type = 'CALLS' and a.file_path like '%.java' and b.file_path like '%.java' and a.file_path != b.file_path
        and json_extract(e.properties, '$.strategy') like 'lsp%' and json_extract(e.properties, '$.confidence') >= 0.9""")
    pairs = sorted(map(list, rows))
    if not pairs:
        sys.exit("도구 결과에 Java 호출이 하나도 없음")
    dump(args[1], pairs)
    print(json.dumps({"calls": len(pairs)}))


def cmd_plan(args):
    """여러 코드에서 (모듈, 파일 구성)이 다른 것마다 한 번씩만 설명하도록 일을 나눈다."""
    out = Path(args[-1])
    have = read_notes(os.environ["MAP"]) if os.environ.get("MAP") else empty_notes()
    tasks, seen = [], set()
    for item in args[:-1]:
        name, path = item.split("=", 1)
        code = Code(path)
        for module in sorted(code.modules):
            key = (module, code.composition(module))
            if key in seen or key[1] in (have["modules"].get(module) or {}):
                continue
            seen.add(key)
            tasks.append({"module": module, "composition": key[1], "code": name, "files": baseline(code, module), "digest": module_digest(code, module)})
    # 코드를 찾아 읽을 수 있게 한 묶음에는 같은 코드의 모듈만 넣는다
    by_code = defaultdict(list)
    for t in tasks:
        by_code[t["code"]].append(t)
    batches = [ts[i:i + BATCH] for ts in by_code.values() for i in range(0, len(ts), BATCH)]
    for n, batch in enumerate(batches):
        dump(out / f"{n}" / "tasks.json", [{k: v for k, v in t.items() if k != "digest"} for t in batch])
        text = "\n\n".join(f"## {i}. {t['module']}\n{t['digest']}" for i, t in enumerate(batch))
        (out / f"{n}" / "modules.md").write_text(f"# 설명할 모듈 {len(batch)}개\n\n{text}\n", encoding="utf-8")
    print(json.dumps({"tasks": sum(map(len, batches)), "batches": [{"batch": n, "code": b[0]["code"]} for n, b in enumerate(batches)]}))


def cmd_collect(args):
    source, target = Path(args[0]), Path(args[1])
    notes, added, missing = read_notes(target), 0, []
    for folder_ in sorted((p.parent for p in source.rglob("tasks.json")), key=lambda p: int(re.search(r"(\d+)$", p.name)[1])):
        answers = load(folder_ / "descriptions.json", {}) or {}
        for i, task in enumerate(load(folder_ / "tasks.json")):
            text = valid_text(answers.get(str(i)), MAX_DESC)
            if not text:
                missing.append(task["module"])
                continue
            notes["seq"] += 1
            notes["modules"].setdefault(task["module"], {})[task["composition"]] = {
                "text": text, "files": task["files"], "seq": notes["seq"], "by": task["code"]}
            added += 1
    for path in source.rglob("areas.json"):
        for area, text in (load(path, {}) or {}).items():
            if valid_text(text, MAX_DESC):
                notes["areas"][area] = valid_text(text, MAX_DESC)
    dump(target / "notes.json", notes)
    print(json.dumps({"areas": len(notes["areas"]), "added": added, "missing": len(missing), "missing_modules": missing[:20]}, ensure_ascii=False))


def cmd_areas(args):
    notes, areas, texts = read_notes(args[0]), Areas(), defaultdict(dict)
    for module, entries in sorted(notes["modules"].items()):
        entry = min(entries.values(), key=lambda e: e["seq"])
        for name in entry["files"]:
            for area in areas.of(f"{module}/{name}"):
                if area not in areas.desc and area not in notes["areas"]:
                    texts[area][module] = entry["text"]
    out = Path(args[1])
    out.mkdir(parents=True, exist_ok=True)
    text = "\n\n".join(f"## {a}\n" + "\n".join(f"- {short(m)}: {t[:90]}" for m, t in list(ms.items())[::-(-len(ms) // 40)]) for a, ms in sorted(texts.items()))
    (out / "areas.md").write_text(f"# 설명할 영역 {len(texts)}개\n\n{text}\n", encoding="utf-8")
    print(json.dumps({"areas": len(texts)}))


def write_graph(code: Code, target: Path):
    names = sorted({*code.src, *code.schemas})
    index = {p: i for i, p in enumerate(names)}
    edges = {kind: sorted([index[p], index[q], n] for p, t in code.out[kind].items() for q, n in t.items()) for kind in KINDS}
    (target / "graph.json").write_text(json.dumps({"files": names, "edges": edges}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return {kind: len(v) for kind, v in edges.items()}


def linked_modules(code: Code, files: list, module: str, limit=4) -> list:
    count = Counter(folder(q) for p in files for kind, q in code.near(p) if folder(q) != module)
    return [m for m, _ in sorted(count.items(), key=lambda x: (-x[1], x[0]))[:limit]]


TAGS = {"service": "openmetadata-service/src/main/java/org/openmetadata/service", "ui": UI_ROOT[:-1], "ui-core": CORE_ROOT[:-1], "schema": SCHEMA_ROOT[:-1]}


def short(path: str) -> str:
    """폴더 경로에서 어디에나 있는 앞부분을 줄인다. service:jdbi3 처럼 쓴다."""
    for tag, root in TAGS.items():
        if (path + "/").startswith(root + "/"):
            return f"{tag}:{path[len(root) + 1:]}"
    return path


def full(path: str) -> str:
    tag, _, rest = path.strip().rstrip("/").partition(":")
    return f"{TAGS[tag]}/{rest}".rstrip("/") if tag in TAGS else path.strip().rstrip("/")


def cmd_refresh(args):
    start = time.time()
    code, target = Code(args[0]).relate(), Path(args[1])
    target.mkdir(parents=True, exist_ok=True)
    notes, areas, mark = read_notes(target), Areas(), os.environ.get("MARK_CHANGED") == "1"
    for name in ("areas", "modules"):
        for old in (target / name).rglob("*.md") if (target / name).is_dir() else ():
            old.unlink()
    links, members, state = write_graph(code, target), areas.members(code), Counter()
    for area, modules in members.items():
        lines = [f"# 영역: {area}", "", areas.desc.get(area) or notes["areas"].get(area, ""), "", LEGEND, ""]
        for module, files in sorted(modules.items()):
            entry, status = module_note(notes, code, module)
            total = len(code.modules[module])
            lines.append(f"## {short(module)}")
            lines.append(entry["text"] if entry else "(설명 없음)")
            if len(files) < total:
                lines.append(f"- 이 영역의 파일 {len(files)}개 (폴더 전체 {total}개): " + ", ".join(os.path.basename(p) for p in files))
            else:
                lines.append(f"- 파일 {total}개")
            if mark and status == "changed":
                lines.append(f"- ⚠ 설명을 쓴 뒤 코드가 바뀜: {module_diff(entry, code, module)}")
            elif mark and status == "stale":
                lines.append("- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐")
            near = linked_modules(code, files, module)
            lines += [*(["- 이어진 모듈: " + ", ".join(map(short, near))] if near else []), ""]
        (target / "areas").mkdir(exist_ok=True)
        (target / "areas" / f"{area}.md").write_text("\n".join(lines), encoding="utf-8")
    for module in code.modules:
        state[module_note(notes, code, module)[1]] += 1
        write_module(code, notes, module, target, mark)
    lines = ["# 기능 영역", "", "영역마다 `areas/<영역>.md` 에 모듈(폴더)별 설명이 있다.", LEGEND, ""]
    for area in sorted(members):
        # 공식 설명이 없는 영역은 어떤 폴더가 들었는지로 알린다
        desc = areas.desc.get(area) or notes["areas"].get(area) or ", ".join(short(m) for m in sorted(members[area])[:6])
        lines.append(f"- **{area}** (모듈 {len(members[area])}개): {desc}")
    (target / "AREAS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    fresh = sum(code.hash.get(p) == n["hash"] for p, n in notes["files"].items())
    print(json.dumps({"files": len(code.src), "modules": len(code.modules), "areas": len(members), "links": links,
                      "module_notes": dict(state), "file_notes": len(notes["files"]), "file_notes_fresh": fresh,
                      "seconds": round(time.time() - start, 1)}, ensure_ascii=False))


def file_note(notes: dict, code: Code, path: str, mark: bool) -> str:
    note = notes["files"].get(path)
    if not note:
        return ""
    return note["text"] + ("" if not mark or note["hash"] == code.hash.get(path) else " (⚠ 이 설명을 쓴 뒤 코드가 바뀜)")


def write_module(code: Code, notes: dict, module: str, target: Path, mark: bool):
    entry, _ = module_note(notes, code, module)
    lines = [f"# {module}", "", entry["text"] if entry else "(설명 없음)", ""]
    for p in code.modules[module]:
        lines.append(f"## {os.path.basename(p)}")
        text = file_note(notes, code, p, mark)
        if text:
            lines.append(f"- 설명: {text}")
        groups = defaultdict(lambda: defaultdict(list))
        for kind, q in code.near(p):
            groups[kind][folder(q)].append(os.path.basename(q))
        for kind, by_folder in groups.items():
            total = sum(map(len, by_folder.values()))
            # 폴더별로 묶어 짧게 적는다. 개수는 줄이지 않는다
            lines.append(f"- {kind} ({total}): " + "; ".join(f"{short(f)}/ {', '.join(n)}" for f, n in sorted(by_folder.items())))
        lines.append("")
    path = target / "modules" / f"{module}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def picked(path, code: Code) -> dict:
    """고른 모듈 -> 볼 파일. 고른 영역에 속한 파일이 있으면 그 파일만, 없으면 폴더 전체"""
    data = load(path, {}) or {}
    areas = {a for a in (data.get("areas") or [])[:MAX_AREAS] if isinstance(a, str)}
    names = dict.fromkeys(full(m) for m in data.get("modules") or [] if isinstance(m, str))
    rules = Areas()
    return {m: [p for p in code.modules[m] if areas & set(rules.of(p))] or code.modules[m]
            for m in [m for m in names if m in code.modules][:MAX_MODULES]}


def cmd_expand(args):
    code, target, out = Code(args[0]).relate(), Path(args[1]), Path(args[3])
    notes, modules = read_notes(target), picked(args[2], code)
    inside = [p for files in modules.values() for p in files]
    chosen, score, why = set(inside), Counter(), defaultdict(Counter)
    for p in inside:
        for kind, q in code.near(p):
            if q not in chosen:
                score[q] += 1
                why[q][kind] += 1
    # 고른 모듈과 많이 이어질수록 앞, 여기저기 다 이어진 공용 파일일수록 뒤
    ranked = sorted(score, key=lambda q: (-score[q] / (2 + code.degree[q]) ** 0.5, q))
    lines = ["# 후보 파일", "", "1depth 에서 고른 모듈의 파일과, 그 파일에 직접 이어진 파일이다. 더 깊이 가려면 `.map/modules/<폴더>.md` 에서 그 파일을 찾는다.", ""]

    def item(p, extra=""):
        text = file_note(notes, code, p, mark=True)  # 후보 문서는 저장하지 않는다
        return f"- {os.path.basename(p)}{extra}" + (f" — {text}" if text else "")
    for m, files in modules.items():
        entry, _ = module_note(notes, code, m)
        rest = len(code.modules[m]) - len(files)
        lines += [f"## 고른 모듈: {m}", entry["text"] if entry else "", *(item(p) for p in files),
                  *([f"- (다른 영역의 파일 {rest}개는 `.map/modules/{m}.md` 에 있다)"] if rest else []), ""]
    shown = ranked[:MAX_LINKED]
    lines += [f"# 이어진 파일 ({len(ranked)}개" + (f" 중 {MAX_LINKED}개" if len(ranked) > MAX_LINKED else "") + ")", ""]
    by_folder = defaultdict(list)
    for q in shown:
        by_folder[folder(q)].append(q)
    for f, paths in by_folder.items():  # 순위가 높은 파일이 든 폴더부터
        entry, _ = module_note(notes, code, f) if f in code.modules else (None, None)
        lines += [f"## {f}", *([entry["text"]] if entry else []),
                  *(item(q, " [" + ", ".join(f"{k} {n}" for k, n in sorted(why[q].items())) + "]") for q in paths), ""]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    dump(out.with_name("expand.json"), {"modules": list(modules), "inside": inside, "linked": shown, "linked_total": len(ranked)})
    print(json.dumps({"picked_modules": len(modules), "inside": len(inside), "linked": len(shown), "linked_total": len(ranked),
                      "reused_notes": sum(p in notes["files"] for p in [*inside, *shown])}))


def files_read(transcript, code_root: Path) -> set:
    """실행 기록에서 끝까지 성공한 Read 의 경로"""
    asked, failed = {}, set()
    for message in load(transcript, []) or []:
        content = (message.get("message") or {}).get("content")
        for block in content if isinstance(content, list) else ():
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use" and block.get("name") == "Read":
                asked[block.get("id")] = str((block.get("input") or {}).get("file_path") or "")
            elif block.get("type") == "tool_result" and block.get("is_error"):
                failed.add(block.get("tool_use_id"))
    base = f"{code_root}/"
    return {p[len(base):] if p.startswith(base) else p for i, p in asked.items() if i not in failed}


def cmd_merge(args):
    root, target, issue = Path(args[0]).resolve(), Path(args[1]), Path(args[2])
    code, notes = Code(root), read_notes(target)
    read = set().union(*(files_read(t, root) for t in args[3:]))
    by, stats = os.environ.get("BY", ""), Counter()
    notes["seq"] += 1
    for path, text in (load(issue / "notes.json", {}) or {}).items():
        text = valid_text(text, MAX_NOTE)
        if path not in code.src or path not in read or not text:
            stats["버린 파일 설명"] += 1
            continue
        stats["고친 파일 설명" if path in notes["files"] else "새 파일 설명"] += 1
        notes["files"][path] = {"text": text, "hash": code.hash[path], "seq": notes["seq"], "by": by}
    # 읽은 영역 문서에 나온 모듈만 확인한 것으로 본다
    updates = (load(issue / "pick.json", {}) or {}).get("updates") or {}
    updates = {full(m): t for m, t in updates.items()} if isinstance(updates, dict) else {}
    opened = {Path(p).stem for p in read if "/areas/" in f"/{p}"}
    seen_modules = {m for area, modules in Areas().members(code).items() if area in opened for m in modules}
    for module in code.modules:
        seen = module in seen_modules
        entry, status = module_note(notes, code, module)
        if not seen or status not in ("changed", "stale", "none"):
            continue
        text = valid_text(updates.get(module), MAX_DESC)
        if status != "changed" and not text:
            continue  # 파일 구성이 달라진 모듈은 새 설명이 있어야 한다
        stats["고친 모듈 설명" if text else "그대로 둔 모듈 설명"] += 1
        notes["modules"].setdefault(module, {})[code.composition(module)] = {
            "text": text or entry["text"], "files": baseline(code, module), "seq": notes["seq"], "by": by if text else entry["by"]}
    dump(target / "notes.json", notes)
    print(json.dumps(dict(stats), ensure_ascii=False))


def cmd_check(args):
    """읽지 않았으면 경고만 남긴다. 결과의 줄 번호로 어디까지 읽었는지 센다."""
    root, candidates = Path(args[0]).resolve(), Path(args[1])
    asked, lines = set(), set()
    for message in load(args[2], []) or []:
        content = (message.get("message") or {}).get("content")
        for block in content if isinstance(content, list) else ():
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use" and block.get("name") == "Read":
                if (root / str((block.get("input") or {}).get("file_path") or "")) == root / candidates:
                    asked.add(block.get("id"))
            elif block.get("type") == "tool_result" and block.get("tool_use_id") in asked and not block.get("is_error"):
                text = block.get("content")
                text = text if isinstance(text, str) else "\n".join(b.get("text", "") for b in text or [])
                lines |= {int(n) for n in re.findall(r"^\s*(\d+)[\t→]", text, re.M)}
    total = len((root / candidates).read_text(encoding="utf-8").splitlines())
    read = len(lines & set(range(1, total + 1)))
    if read < total:
        print(f"::warning::이슈 분석이 모듈맵 후보 {total}줄 가운데 {read}줄만 읽음", file=sys.stderr)
    print(f"모듈맵 후보 파일: {total}줄 가운데 {read}줄 읽음" + (" ⚠️" if read < total else "") + "\n")


if __name__ == "__main__":
    {"calls": cmd_calls, "plan": cmd_plan, "areas": cmd_areas, "collect": cmd_collect, "refresh": cmd_refresh, "expand": cmd_expand, "merge": cmd_merge, "check": cmd_check}[sys.argv[1]](sys.argv[2:])
