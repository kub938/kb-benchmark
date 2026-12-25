#!/usr/bin/env python3
"""이슈에 다는 댓글을 만든다. 자세한 내용은 문서에 있으므로 링크와 짧은 요약만 쓴다.

사용법: write_issue_comment.py <상태 폴더> <결과 마크다운>
  state.json, solution-plan.json, issue-summary.json(없으면 요약을 뺀다)을 읽는다.
"""
import json
import re
import sys
from pathlib import Path


def plain(value) -> str:
    """한 줄로 만들고 코드 위치를 뺀다. 위치는 문서에 있다."""
    text = str(value or "").replace("@", "@\u200b")
    text = re.sub(r"\s*\(\s*\[[^\]]*\]\([^)]*\)\s*\)", "", text)  # ([`경로:줄`](주소))
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\s*\(\s*`?[\w./-]+\.\w+(?::\d+(?:-\d+)?)?`?\s*\)", "", text)  # (경로:줄)
    return re.sub(r"\s+", " ", text).strip()


def summary_lines(summary) -> list:
    causes = summary.get("causes") or []
    causes = [plain(c) for c in (causes if isinstance(causes, list) else [causes])]
    cause = " " + causes[0] if len(causes) == 1 else "".join(f"\n  {n}. {c}" for n, c in enumerate(causes, 1))
    return ["### 이슈 요약", "", f"- **문제**: {plain(summary.get('problem'))}", f"- **문제 원인**:{cause}", f"- **결과**: {plain(summary.get('result'))}", ""]


def main(folder, out):
    folder = Path(folder)
    state, plan = (json.loads((folder / name).read_text(encoding="utf-8")) for name in ("state.json", "solution-plan.json"))
    lines = ["## 📄 이슈 분석과 해결 방안", "", f"- **[이슈 설명 문서]({state['doc_url']})**", f"- **[해결 방안 문서]({state['solution_url']})**", ""]
    path = folder / "issue-summary.json"
    if path.is_file():
        lines += summary_lines(json.loads(path.read_text(encoding="utf-8")))
    lines += ["### 해결 방안", "", plain(plan.get("summary") or plan["solution"]), ""]
    if plan["policy_questions"]:
        lines += [f"승인하기 전에 정할 것이 {len(plan['policy_questions'])}개 있습니다. 해결 방안 문서에서 확인해 주세요.", ""]
    if state.get("blocked"):
        tests = "⚠️ 준비하지 못했습니다. 이유는 해결 방안 문서에 있습니다."
    elif state["status"] == "solution_ready":
        tests = "⏳ 준비하고 있습니다. 끝나면 이 줄이 바뀌고 해결 방안 문서에 테스트와 승인 버튼이 생깁니다."
    else:
        tests = "✅ 준비됐습니다. 해결 방안 문서에서 확인하고 구현을 시작할 수 있습니다."
    lines += [f"**테스트 코드**: {tests}", "", "_문서에 반영되기까지 1~2분 걸릴 수 있어요._"]
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
