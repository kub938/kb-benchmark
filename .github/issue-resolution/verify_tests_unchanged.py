#!/usr/bin/env python3
"""승인된 테스트를 잠그고, 단계마다 고쳐도 되는 파일만 바뀌게 한다.

  record  <코드> <test-list.json> <test-hashes.json>   테스트 파일의 해시를 적는다 (이 값이 승인 대상이다)
  check   <코드> <test-hashes.json>                    해시와 다르면 종료 코드 1
  restore <코드> <tests|implementation> <결과.json>    git 에 올려 둔(add) 변경 중 허용하지 않는 것을 되돌린다
    tests: 테스트 파일만 바꿀 수 있다 / implementation: 테스트 파일을 바꿀 수 없다
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

TEST_PATH = re.compile(r"(^|/)src/test/|(^|/)(__tests__|__mocks__)/|\.(test|spec|mock)\.[jt]sx?$|(^|/)tests/|(^|/)playwright/")
# 테스트가 읽는 설정을 바꾸면 테스트를 고치지 않고도 통과시킬 수 있다
TEST_CONFIG = re.compile(r"(^|/)(jest\.config\.[a-z]+|vitest[\w.]*\.config\.ts|setupTests\.[jt]s|babel\.config\.\w+)$")
FORBIDDEN = re.compile(r"^\.(github|claude|tool|issue|git)/|(^|/)(CLAUDE|AGENTS)(\.local)?\.md$|(^|/)\.mcp\.json$")


def git(root, *args) -> str:
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True).stdout


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "없음"


def record(root, listing, out):
    paths = sorted({t["path"] for t in json.loads(Path(listing).read_text(encoding="utf-8"))["tests"]})
    # 테스트가 함께 쓰려고 만든 보조 파일도 잠근다
    changed = [p for p in git(root, "diff", "--cached", "--name-only", "-z", "HEAD").split("\0") if p]
    hashes = {p: digest(Path(root, p)) for p in sorted({*paths, *changed})}
    Path(out).write_text(json.dumps(hashes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def check(root, hashes):
    expected = json.loads(Path(hashes).read_text(encoding="utf-8"))
    changed = [p for p, h in expected.items() if digest(Path(root, p)) != h]
    if not expected or changed:
        sys.exit("승인된 테스트와 다름: " + (", ".join(changed) or "기록이 비어 있음"))


def allowed(kind: str, path: str) -> bool:
    if FORBIDDEN.search(path):
        return False
    is_test = bool(TEST_PATH.search(path))
    return is_test if kind == "tests" else not is_test and not TEST_CONFIG.search(path)


def restore(root, kind, out):
    reverted = []
    # 이름 바꾸기는 삭제와 추가로 나눠 봐야 옛 경로까지 되돌릴 수 있다
    fields = git(root, "diff", "--cached", "--no-renames", "--name-status", "-z", "HEAD").split("\0")
    for status, path in zip(fields[::2], fields[1::2]):
        if allowed(kind, path):
            continue
        git(root, "reset", "-q", "HEAD", "--", path)
        if status == "A":
            Path(root, path).unlink(missing_ok=True)
        else:
            git(root, "checkout", "-q", "HEAD", "--", path)
        reverted.append(path)
    Path(out).write_text(json.dumps(reverted, ensure_ascii=False) + "\n", encoding="utf-8")
    if reverted:
        print(f"::warning::이 단계에서 바꿀 수 없는 파일을 되돌림: {', '.join(reverted)}")


if __name__ == "__main__":
    {"record": record, "check": check, "restore": restore}[sys.argv[1]](*sys.argv[2:])
