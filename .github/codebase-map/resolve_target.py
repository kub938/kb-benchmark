"""이슈 제목 · 본문에서 분석할 코드를 정한다.

  python resolve_target.py <issue.json> <이 저장소 owner/name>

- case/c3 처럼 적혀 있으면 이 저장소의 그 브랜치 (여러 개면 처음 나온 것, 제목이 본문보다 먼저)
- 없으면 OpenMetadata 원본의 최신 코드
결과는 GITHUB_OUTPUT 형식(repo=..., ref=...)으로 출력한다.
"""
import json
import re
import sys
from pathlib import Path

UPSTREAM = ("open-metadata/OpenMetadata", "main")
CASE_RE = re.compile(r"(?<![A-Za-z0-9_.-])case/c([0-9]+)(?![A-Za-z0-9_-])", re.I)


def resolve(title: str, body: str, this_repo: str) -> tuple[str, str]:
    m = CASE_RE.search(f"{title}\n{body}")
    return (this_repo, f"case/c{m.group(1)}") if m else UPSTREAM


if __name__ == "__main__":
    issue = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    repo, ref = resolve(issue.get("title") or "", issue.get("body") or "", sys.argv[2])
    print(f"repo={repo}\nref={ref}")
