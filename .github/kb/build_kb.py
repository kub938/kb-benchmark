#!/usr/bin/env python3
"""코드 폴더를 정적 분석해 파일마다 관계 문서를 만든다. explain.yml 이 KB 조건에서 분석 전에 부른다.

사용법: python3 build_kb.py <코드 폴더> <KB 폴더>
  만드는 파일: <KB 폴더>/<원본 경로>.md   관계가 하나도 없는 파일은 만들지 않는다
  출력: 만든 문서 수와 걸린 시간 (JSON 한 줄)

입력은 코드 파일뿐이다. git 기록, 이슈, 정답은 읽지 않는다. 같은 코드면 항상 같은 결과가 나온다.
  참조       Java 는 import 와 같은 패키지의 클래스 이름, TS/TSX 는 상대 경로 import 와 re-export
  API 연결   화면 rest 폴더의 요청 주소와 서버 @Path 를 가장 길게 맞는 것끼리 짝짓는다
  짝 구현    경로에서 Elasticsearch/OpenSearch 표기만 다른 파일
"""
import json
import math
import os
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

MAX_ITEMS = 8  # 관계 종류마다 적는 최대 개수
SKIP_DIRS = {"node_modules", "target", "dist", "build", "generated", "test", "tests", "__tests__", "__mocks__", "mocks", "playwright", "cypress"}
SKIP_FILE = re.compile(r"\.(test|spec|mock|d)\.tsx?$|\.mock\.|Mock\.(java|tsx?)$")
TS_IMPORT = re.compile(r"""(?:\bfrom|\bimport|\brequire)\s*\(?\s*['"](\.[^'"]+)['"]""")
JAVA_IMPORT = re.compile(r"^import\s+(?:static\s+)?([\w.]+?)(\.\*)?;", re.M)
JAVA_PACKAGE = re.compile(r"^package\s+([\w.]+);", re.M)
COMMENT = re.compile(r"/\*.*?\*/|^\s*//[^\n]*", re.S | re.M)
SERVER_PATH = re.compile(r'^@Path\("/?(?:v1/)?([^"]+?)/?"\)', re.M)
UI_PATH = re.compile(r"""['"`]/([A-Za-z][^'"`?\s]*)""")
ENGINE = [("elasticsearch", "opensearch"), ("ElasticSearch", "OpenSearch"), ("Elasticsearch", "OpenSearch"),
          ("Elastic", "OpenSearch"), ("ES", "OS"), ("Es", "Os")]


def read_sources(root: Path) -> dict:
    out = {}
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
        for name in sorted(files):
            if name.endswith((".java", ".ts", ".tsx")) and not SKIP_FILE.search(name):
                path = Path(folder, name)
                if not path.is_symlink():
                    out[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8", errors="ignore")
    return out


def java_refs(src: dict) -> dict:
    """파일 -> {참조하는 파일: 코드에 이름이 나온 횟수}"""
    java = {p: s for p, s in src.items() if p.endswith(".java")}
    package = {p: (m[1] if (m := JAVA_PACKAGE.search(s)) else "") for p, s in java.items()}
    by_package = defaultdict(dict)  # 패키지 -> {클래스 이름: 파일}
    for p in java:
        by_package[package[p]][Path(p).stem] = p
    refs = {}
    for p, s in java.items():
        known = dict(by_package[package[p]])
        for full, wildcard in JAVA_IMPORT.findall(s):
            if wildcard and full in by_package:
                known = {**by_package[full], **known}
            # a.b.Class, a.b.Class.Inner, a.b.Class.staticMethod
            parts = full.split(".")
            for i in range(len(parts) - 1, 0, -1):
                target = by_package.get(".".join(parts[:i]), {}).get(parts[i])
                if target:
                    known.update({name: target for name in parts[i:]})
                    break
        words = Counter(re.findall(r"\b\w+\b", COMMENT.sub("", JAVA_IMPORT.sub("", s))))
        found = Counter()
        for name, target in known.items():
            if target != p and words[name]:
                found[target] += words[name]
        refs[p] = found
    return refs


def ts_refs(src: dict) -> dict:
    refs = {}
    for p, s in src.items():
        if p.endswith(".java"):
            continue
        found = Counter()
        for spec in TS_IMPORT.findall(COMMENT.sub("", s)):
            base = os.path.normpath(os.path.join(os.path.dirname(p), spec))
            target = next((base + x for x in ("", ".ts", ".tsx", "/index.ts", "/index.tsx") if base + x in src), None)
            if target and target != p:
                found[target] += 1
        refs[p] = found
    return refs


def api_links(src: dict) -> dict:
    """화면 API 파일과 서버 리소스를 주소로 잇는다. 파일 -> {상대 파일: 주소 목록}"""
    server = defaultdict(set)
    for p, s in src.items():
        if p.endswith(".java"):
            for path in SERVER_PATH.findall(s):
                server[path].add(p)
    links = defaultdict(lambda: defaultdict(set))
    for p, s in src.items():
        if p.endswith(".java") or "/rest/" not in p:
            continue
        for url in UI_PATH.findall(COMMENT.sub("", s)):
            url = url.split("${")[0].strip("/")
            match = max((k for k in server if url == k or url.startswith(k + "/")), key=len, default=None)
            for target in server.get(match, ()):
                links[p][target].add("/" + match)
                links[target][p].add("/" + match)
    return links


def twins(src: dict) -> dict:
    """두 검색 엔진용으로 나란히 있는 파일을 묶는다."""
    def neutral(p):
        folder, name = os.path.split(p)
        for a, b in ENGINE[:3]:
            folder, name = folder.replace(a, b), name.replace(a, b)
        for a, b in ENGINE[3:]:
            if name.startswith(a):
                name = b + name[len(a):]
        return f"{folder}/{name}"
    groups = defaultdict(list)
    for p in src:
        groups[neutral(p)].append(p)
    return {p: [q for q in g if q != p] for g in groups.values() if len(g) > 1 for p in g}


def build(root: Path, out: Path) -> int:
    src = read_sources(root)
    uses = {**java_refs(src), **ts_refs(src)}
    used_by = defaultdict(Counter)
    for p, targets in uses.items():
        for q, n in targets.items():
            used_by[q][p] = n
    api, twin = api_links(src), twins(src)
    degree = {p: len(uses[p]) + len(used_by[p]) for p in src}

    def section(title, related):
        # 많이 쓸수록 앞에, 여러 곳에서 두루 쓰는 파일일수록 뒤에 둔다
        ranked = sorted(related, key=lambda q: (-math.log(1 + related[q]) / math.log(2 + degree[q]), q))
        if not ranked:
            return []
        count = f"{len(ranked)}개" + (f" 중 {MAX_ITEMS}개" if len(ranked) > MAX_ITEMS else "")
        return [f"## {title} ({count})", *(f"- {q}" for q in ranked[:MAX_ITEMS])]

    written = 0
    for p in src:
        lines = []
        if p in twin:
            lines += ["## 짝 구현 (검색 엔진별로 나란히 있는 파일)", *(f"- {q}" for q in sorted(twin[p]))]
        lines += section("이 파일을 쓰는 곳", used_by[p])
        lines += section("이 파일이 쓰는 곳", uses[p])
        if p in api:
            pairs = sorted((", ".join(sorted(urls)), q) for q, urls in api[p].items())
            lines += [f"## API 로 이어진 곳 ({len(pairs)}개)", *(f"- `{url}` {q}" for url, q in pairs[:MAX_ITEMS])]
        if lines:
            doc = out / f"{p}.md"
            doc.parent.mkdir(parents=True, exist_ok=True)
            doc.write_text("\n".join([f"# {p}", *lines]) + "\n", encoding="utf-8")
            written += 1
    # 코드를 검색할 때 KB 가 섞여 나오지 않게 한다. 경로로 읽는 것은 된다
    (out / ".gitignore").write_text("*\n", encoding="utf-8")
    return written


if __name__ == "__main__":
    start = time.time()
    n = build(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
    if not n:
        sys.exit("KB 문서를 하나도 만들지 못함")
    print(json.dumps({"kb_files": n, "kb_seconds": round(time.time() - start, 1)}))
