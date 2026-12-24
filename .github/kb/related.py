#!/usr/bin/env python3
"""분석이 끝난 뒤, 분석 내용과 비슷한 코드 파일을 전체 코드에서 찾아 함께 고칠 파일을 한 번 더 확인하게 한다.

사용법:
  related.py find <코드 폴더> <.issue 폴더>    analysis.md 와 단어가 비슷한 파일 30개를 related.md 에 쓴다
  related.py merge <코드 폴더> <.issue 폴더>   Claude 가 고른 additions.json 을 예측(manifest.json) 뒤에 덧붙인다

비슷한 정도는 BM25(드문 단어가 많이 겹칠수록 높은 점수)로 계산한다. Claude 는 쓰지 않는다.
이미 예측한 파일은 목록에서 빼고, 합칠 때도 지우지 않는다. 다시 판단하면서 맞힌 파일을 잃지 않게 하기 위해서다.
"""
import json
import math
import os
import re
import sys
from collections import Counter
from pathlib import Path

import module_map as mm

MAX_RELATED = 30
MAX_FILES = 15  # issue-explainer 스킬이 정한 예측 파일 수의 상한
WORD = re.compile(r"[A-Za-z][A-Za-z0-9]+")
PART = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+")
_split = {}


def words(text: str) -> Counter:
    """영어 단어를 센다. getUserName 은 get, user, name 과 통째로 된 이름을 모두 센다."""
    out = Counter()
    for word, n in Counter(WORD.findall(text)).items():
        if word not in _split:
            parts = [p.lower() for p in PART.findall(word) if len(p) > 2]
            _split[word] = parts + ([word.lower()] if len(parts) > 1 else [])
        for part in _split[word]:
            out[part] += n
    return out


def rank(code, text: str, skip: set) -> list:
    docs = {p: words(" ".join([os.path.basename(p), *code.symbols(p) * 2, mm.LICENSE.sub("", s, count=1)])) for p, s in code.src.items()}
    seen = Counter()
    for doc in docs.values():
        seen.update(doc.keys())
    size = {p: sum(d.values()) for p, d in docs.items()}
    mean = sum(size.values()) / len(docs)
    query = {w: min(n, 3) * math.log(1 + (len(docs) - seen[w] + 0.5) / (seen[w] + 0.5)) for w, n in words(text).items() if w in seen}

    def score(p):
        doc, base = docs[p], 1.2 * (0.25 + 0.75 * size[p] / mean)
        return sum(weight * doc[w] * 2.2 / (doc[w] + base) for w, weight in query.items() if w in doc)
    return sorted((p for p in docs if p not in skip), key=lambda p: (-score(p), p))


def predicted(issue: Path) -> list:
    return [f for f in (mm.load(issue / "manifest.json", {}) or {}).get("files") or [] if isinstance(f, str)]


def cmd_find(root, issue):
    code, files = mm.Code(root).relate(), predicted(issue)
    found = rank(code, (issue / "analysis.md").read_text(encoding="utf-8"), set(files))[:MAX_RELATED]
    lines = ["# 분석 내용과 비슷한 파일", "", "이름과 코드의 단어가 분석 결과와 많이 겹치는 순서다. 관련이 있다는 뜻은 아니다.", ""]
    for p in found:
        links = {}
        for kind, q in code.near(p):
            if q in files:
                links.setdefault(q, []).append(kind)
        names = code.symbols(p)
        lines.append(f"- `{p}`")
        if names:
            lines.append(f"  - 이름: {', '.join(names[:12])}" + (f" 외 {len(names) - 12}개" if len(names) > 12 else ""))
        for q, kinds in links.items():
            lines.append(f"  - 예측한 `{os.path.basename(q)}` 와의 관계: {', '.join(dict.fromkeys(kinds))}")
    (issue / "related.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    mm.dump(issue / "related.json", {"files": found})
    print(json.dumps({"predicted": len(files), "related": len(found)}))


def cmd_merge(root, issue):
    files = predicted(issue)
    mm.dump(issue / "manifest-before.json", {"files": files})
    added = []
    for item in (mm.load(issue / "additions.json", {}) or {}).get("files") or []:
        path = item.get("path") if isinstance(item, dict) else None
        reason = " ".join(str(item.get("reason") or "").split())[:300] if path else ""
        if isinstance(path, str) and path not in files and ".." not in path.split("/") and (Path(root) / path).is_file() and len(files) < MAX_FILES:
            files.append(path)
            added.append((path, reason))
    mm.dump(issue / "manifest.json", {"files": files})
    if added:
        # 문서의 "참고 파일"은 분석 결과의 마지막 제목이라 끝에 덧붙이면 된다
        with (issue / "analysis.md").open("a", encoding="utf-8") as f:
            f.write("\n" + "\n".join(f"- {p}: 함께 고칠 가능성이 있음. {r}" for p, r in added) + "\n")
    print(json.dumps({"added": [p for p, _ in added], "total": len(files)}, ensure_ascii=False))


if __name__ == "__main__":
    {"find": cmd_find, "merge": cmd_merge}[sys.argv[1]](Path(sys.argv[2]).resolve(), Path(sys.argv[3]))
