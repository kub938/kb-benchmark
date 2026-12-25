#!/usr/bin/env python3
"""수정 전 코드에서 돌린 결과를 보고, 이슈를 제대로 재현하는 테스트인지 판정한다.

사용법: verify_tests_fail_before_fix.py <solution-plan.json> <결과 폴더>
  result.json 의 outcome 을 accepted 또는 rejected 로 바꾸고, 거절한 이유를 failure-log.md 앞에 적는다.
  빌드 환경 문제(environment_error)는 그대로 둔다.

accepted 조건
  - before_fix 가 fail 인 테스트는 모두 단언(assertion)에서 실패했다. 실행 오류는 이슈를 재현한 것이 아니다
  - before_fix 가 pass 인 테스트(원래 동작을 지키는 테스트)는 모두 통과했다
  - 통과 기준마다 테스트가 있고, 실패해야 하는 테스트가 하나 이상 있다
"""
import json
import re
import sys
from pathlib import Path

NOT_ASSERTION = re.compile(r"^\s*(TypeError|ReferenceError|SyntaxError|RangeError|Cannot find module|Test suite failed)")
JEST_ASSERTION = re.compile(r"expect\(|TestingLibraryElementError|JestAssertionError|Unable to find")


def is_assertion(test) -> bool:
    if test["status"] != "failed":
        return False  # Java 는 단언이 아닌 예외를 error 로 적는다
    if test["path"].endswith(".java"):
        return True
    return not NOT_ASSERTION.search(test["message"]) and bool(JEST_ASSERTION.search(test["message"]))


def reasons(plan, result) -> list:
    if result["outcome"] == "compile_error":
        return ["테스트 코드가 빌드되지 않음. 지금 코드에 없는 클래스나 함수를 쓰면 안 된다"]
    out, tests = [], result["tests"]
    for t in tests:
        label = f"{t['path']} › {t['name']}"
        if t["status"] in ("not_run", "skipped"):
            out.append(f"{label}: 실행되지 않음. names 는 실제 테스트 이름과 같아야 한다")
        elif t["before_fix"] == "fail" and t["status"] == "passed":
            out.append(f"{label}: 수정 전 코드에서 통과함. 이슈를 재현하지 못했다")
        elif t["before_fix"] == "fail" and not is_assertion(t):
            out.append(f"{label}: 단언이 아닌 오류로 실패함. 테스트 준비 코드나 mock 을 확인한다")
        elif t["before_fix"] == "pass" and t["status"] != "passed":
            out.append(f"{label}: 원래 동작을 지키는 테스트인데 수정 전 코드에서 실패함")
    if not any(t["before_fix"] == "fail" for t in tests):
        out.append("수정 전에 실패해야 하는 테스트가 하나도 없음")
    missing = {c["id"] for c in plan["criteria"]} - {c for t in tests for c in t["criteria"]}
    if missing:
        out.append(f"테스트가 없는 통과 기준: {', '.join(sorted(missing))}")
    out += [f"{c['path']} › {c['name']}: 이 파일에 있던 다른 테스트가 실패함" for c in result.get("other_failures_in_test_files", [])]
    return out


def main(plan_path, folder):
    plan = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    path, log = Path(folder, "result.json"), Path(folder, "failure-log.md")
    result = json.loads(path.read_text(encoding="utf-8"))
    if result["outcome"] == "environment_error":
        return
    found = reasons(plan, result)
    result["outcome"], result["rejected_reasons"] = "rejected" if found else "accepted", found
    path.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if found:
        log.write_text("# 테스트를 받아들일 수 없는 이유\n\n" + "\n".join(f"- {r}" for r in found) + "\n\n" + log.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"판정: {result['outcome']}")


if __name__ == "__main__":
    main(*sys.argv[1:])
