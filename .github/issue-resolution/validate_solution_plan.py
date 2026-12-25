#!/usr/bin/env python3
"""Claude 가 쓴 solution-plan.json 이 다음 단계와 검토 화면에서 쓸 수 있는 형식인지 검사한다.

사용법: validate_solution_plan.py <코드 폴더> <solution-plan.json>
"""
import json
import re
import sys
from pathlib import Path


def text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def problems(root: Path, plan) -> list:
    if not isinstance(plan, dict):
        return ["객체가 아님"]
    out = [f"{key} 가 비어 있음" for key in ("cause", "summary", "solution") if not text(plan.get(key))]
    for key in ("steps", "impact", "alternatives", "policy_questions", "files", "criteria"):
        if not isinstance(plan.get(key), list):
            out.append(f"{key} 가 목록이 아님")
    if out:
        return out
    if not plan["files"] or not plan["criteria"]:
        out.append("files 와 criteria 는 하나 이상 있어야 함")
    for f in plan["files"]:
        path = f.get("path") if isinstance(f, dict) else None
        if not text(path) or not text(f.get("change")) or not text(f.get("reason")):
            out.append(f"files 항목에 path, change, reason 이 있어야 함: {f}")
        elif Path(path).is_absolute() or ".." in Path(path).parts:
            out.append(f"저장소 루트 기준 경로가 아님: {path}")
        elif not f.get("new") and not (root / path).is_file():
            out.append(f"없는 파일: {path} (새 파일이면 new: true)")
    ids = [c.get("id") if isinstance(c, dict) else None for c in plan["criteria"]]
    if len(set(ids)) != len(ids) or not all(isinstance(i, str) and re.fullmatch(r"AC-\d+", i) for i in ids):
        out.append(f"criteria 의 id 는 겹치지 않는 AC-번호여야 함: {ids}")
    elif not all(text(c.get("text")) for c in plan["criteria"]):
        out.append("criteria 의 text 가 비어 있음")
    for a in plan["alternatives"]:
        if not isinstance(a, dict) or not text(a.get("option")) or not text(a.get("reason")):
            out.append("alternatives 항목에 option, reason 이 있어야 함")
    if not all(text(x) for key in ("steps", "impact", "policy_questions") for x in plan[key]):
        out.append("steps, impact, policy_questions 는 문장 목록이어야 함")
    return out


if __name__ == "__main__":
    try:
        found = problems(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")))
    except (OSError, ValueError) as e:
        found = [f"읽을 수 없음: {e}"]
    if found:
        sys.exit("::error::solution-plan.json 오류: " + " / ".join(found))
