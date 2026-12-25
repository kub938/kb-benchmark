#!/usr/bin/env python3
"""Claude 가 쓴 test-list.json 의 형식과 경로를 검사한다. 실행할 수 없는 모듈이면 unsupported 로 알린다.

사용법: validate_test_list.py <코드 폴더> <test-list.json> <solution-plan.json>
  출력: unsupported=true|false ($GITHUB_OUTPUT 형식)
"""
import json
import re
import sys
from pathlib import Path

RUNNABLE = re.compile(r"^openmetadata-service/src/test/java/.+(Test|Tests|TestCase)\.java$|^openmetadata-ui/src/main/resources/ui/src/.+(?<!\.browser)\.test\.[jt]sx?$")


def main(root, listing, plan):
    try:
        data = json.loads(Path(listing).read_text(encoding="utf-8"))
        ids = {c["id"] for c in json.loads(Path(plan).read_text(encoding="utf-8"))["criteria"]}
        if data.get("unsupported"):
            print("unsupported=true")
            return
        if not data["tests"]:
            raise ValueError("tests 가 비어 있음")
        for t in data["tests"]:
            if not RUNNABLE.search(t["path"]) or ".." in t["path"] or not Path(root, t["path"]).is_file():
                raise ValueError(f"실행할 수 없는 테스트 파일: {t['path']}")
            if not t["names"] or not all(isinstance(n, str) and n.strip() for n in t["names"]):
                raise ValueError(f"names 가 비어 있음: {t['path']}")
            if t["before_fix"] not in ("fail", "pass"):
                raise ValueError(f"before_fix 는 fail 또는 pass: {t['path']}")
            if not t["criteria"] or set(t["criteria"]) - ids:
                raise ValueError(f"계획에 없는 통과 기준: {t['criteria']}")
            if not isinstance(t["description"], str):
                raise ValueError("description 은 문장이어야 함")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        sys.exit(f"::error::test-list.json 오류: {type(e).__name__}: {e}")
    print("unsupported=false")


if __name__ == "__main__":
    main(*sys.argv[1:])
