#!/usr/bin/env python3
"""해결 방안을 나눠 만드는 단계(제안, 검토, 결정, 확정)의 결과 형식을 검사한다. 평가 브랜치 전용.

사용법: check_design.py <결과 파일>   파일 이름으로 종류를 정한다
"""
import json
import sys
from pathlib import Path

NEED = {  # 종류: (비면 안 되는 문장, 목록)
    "review": ([], ["problems", "better"]),
    "duo-decision": (["base", "reason"], ["limits", "findings"]),
    "duo-final": (["reason"], ["findings"]),
    "improve": ([], ["limits", "proposals"]),
    "duo-loop": (["reason"], ["findings", "remaining"]),
    "solution-plan": (["solution"], ["files"]),  # 자세한 검사는 validate_solution_plan.py 가 한다
}


def problems(name: str, data) -> list:
    kind = name if name in NEED else name.split("-")[0]
    if not isinstance(data, dict):
        return ["객체가 아님"]
    texts, lists = NEED[kind]
    out = [f"{k} 가 비어 있음" for k in texts if not isinstance(data.get(k), str) or not data[k].strip()]
    out += [f"{k} 가 목록이 아님" for k in lists if not isinstance(data.get(k), list)]
    return out


if __name__ == "__main__":
    path = Path(sys.argv[1])
    try:
        found = problems(path.stem, json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as e:
        found = [f"읽을 수 없음: {e}"]
    if found:
        sys.exit(f"::error::{path.name} 오류: " + " / ".join(found))
