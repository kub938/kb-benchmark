"""코드 파일 사이의 관계를 찾는다. module_map.py 가 불러 쓴다.

입력은 코드 파일뿐이다. git 기록과 이슈는 읽지 않는다. 같은 코드면 항상 같은 결과가 나온다.
  참조       Java 는 import 와 같은 패키지의 클래스 이름, TS/TSX 는 상대 경로 import 와 re-export
  API 연결   화면 rest 폴더의 요청 주소와 서버 @Path 를 가장 길게 맞는 것끼리 짝짓는다
  짝 구현    경로에서 Elasticsearch/OpenSearch 표기만 다른 파일
"""
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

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
