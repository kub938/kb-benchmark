#!/usr/bin/env python3
"""PR 설명과 댓글의 글을 만든다. Claude 가 쓴 요약과 실제 테스트 결과를 합친다.

  body    <상태 폴더> <change-summary.json> <result.json> <reverted.json> <제목 파일> <본문 파일>
  change  <상태 폴더> <change-summary.json> <result.json> <reverted.json> <댓글 파일>    /fix 를 반영한 뒤
  review  <solution-plan.json> <code-review.json> <댓글 파일>                            형식이 틀리면 종료 코드 1
  merged  <result.json> <댓글 파일>                                                      머지 후 테스트
"""
import json
import re
import sys
from pathlib import Path


def load(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def safe(text) -> str:
    """코드 표시 밖의 @이름 이 알림을 보내지 않게 한다"""
    return re.sub(r"`[^`]*`|@", lambda m: "@\u200b" if m[0] == "@" else m[0], str(text or "")).strip()


def cell(text) -> str:
    return safe(text).replace("|", "\\|").replace("\n", " ")


def bullets(values) -> str:
    return "\n".join(f"- {safe(v)}" for v in values)


def write(path, *parts):
    Path(path).write_text("\n\n".join(p for p in parts if p) + "\n", encoding="utf-8")


def tests(result) -> str:
    own, related = result.get("tests", []), result.get("related", {})
    lines = [f"- 이슈 테스트: {sum(t['status'] == 'passed' for t in own)}/{len(own)} 통과"]
    if related.get("count"):
        lines.append(f"- 관련된 기존 테스트: 파일 {len(related['files'])}개에서 {related['count']}개 실행, 새로 실패한 것 {len(related['new_failures'])}개")
    else:
        lines.append("- 관련된 기존 테스트: 찾지 못함")
    if related.get("known_failures"):
        lines.append(f"- 수정 전부터 실패하던 테스트 {len(related['known_failures'])}개는 결과에서 뺐습니다: "
                     + ", ".join(f"`{c['name']}`" for c in related["known_failures"][:5]))
    if related.get("omitted_files"):
        lines.append(f"- 관련 테스트가 많아 파일 {related['omitted_files']}개는 실행하지 않았습니다")
    return "\n".join(lines)


def changes(summary, reverted) -> list:
    rows = "\n".join(f"| `{cell(c.get('path'))}` | {cell(c.get('change'))} |" for c in summary.get("changes") or [] if isinstance(c, dict))
    out = [f"| 파일 | 바꾼 내용 |\n|---|---|\n{rows}" if rows else ""]
    if summary.get("plan_differences"):
        out.append("### 승인된 계획과 다른 점\n\n" + bullets(summary["plan_differences"]))
    if reverted:
        out.append("### 되돌린 파일\n\nClaude가 바꿨지만 이 단계에서 바꿀 수 없어 되돌렸습니다.\n\n" + "\n".join(f"- `{p}`" for p in reverted))
    return out


def body(folder, summary, result, reverted, title, out):
    folder, summary, result = Path(folder), load(summary, {}), load(result, {})
    state, plan = load(folder / "state.json"), load(folder / "solution-plan.json")
    name = re.sub(r"\s+", " ", safe(summary.get("title"))) or "이슈 해결"
    Path(title).write_text(f"fix: {name[:120]} (이슈 #{state['issue']})\n", encoding="utf-8")
    rows = []
    for c in plan["criteria"]:
        mine = [t for t in result.get("tests", []) if c["id"] in t["criteria"]]
        rows.append(f"| {c['id']} | {cell(c['text'])} | " + "<br>".join(f"{'✅' if t['status'] == 'passed' else '❌'} `{cell(t['name'])}`" for t in mine) + " |")
    write(out, f"이슈 #{state['issue']} · [이슈 설명]({state['doc_url']}) · [해결 방안]({state.get('solution_url') or state['doc_url']})", "## 해결 내용", safe(summary.get("summary") or plan["solution"]),
          *changes(summary, load(reverted, [])), "## 통과 기준\n\n| 기준 | 내용 | 테스트 |\n|---|---|---|\n" + "\n".join(rows), "## 테스트 결과\n\n" + tests(result),
          "## 다음에 할 일\n\n- 고칠 것이 있으면 이 PR에 `/fix 요청 내용` 댓글을 남겨 주세요. 고친 뒤 테스트와 코드 리뷰를 다시 합니다.\n"
          "- 괜찮으면 직접 머지해 주세요. 머지하면 30분 안팎으로 합쳐진 코드에서 테스트를 다시 돌리고 이슈에 결과를 남깁니다. 바로 돌리려면 `/test-after-merge` 댓글을 남겨 주세요.\n"
          f"- 이 PR은 분석한 시점의 코드([`{state['code_sha'][:9]}`](https://github.com/{state['code_repo']}/tree/{state['code_sha']}))를 기준으로 하며, 머지해도 {state['code_repo']} 저장소에는 반영되지 않습니다.")


def change(folder, summary, result, reverted, out):
    summary = load(summary, {})
    write(out, "## 🔧 수정 요청을 반영했습니다", safe(summary.get("summary")), *changes(summary, load(reverted, [])), "### 테스트 결과\n\n" + tests(load(result, {})),
          "_이어서 코드 리뷰를 다시 합니다._")


def review(plan, path, out):
    data, ids = load(path), {c["id"] for c in load(plan)["criteria"]}
    try:
        if data["verdict"] not in ("merge", "fix_first"):
            raise ValueError("verdict 는 merge 또는 fix_first")
        if {c["id"] for c in data["criteria"]} != ids:
            raise ValueError(f"criteria 에 모든 통과 기준이 있어야 함: {sorted(ids)}")
        blocking = any(f["severity"] == "high" for f in data["findings"]) or not all(c["met"] is True for c in data["criteria"])
        criteria = "\n".join(f"| {c['id']} | {'✅' if c['met'] is True else '❌'} | {cell(c['reason'])} |" for c in data["criteria"])
        words = {"high": "🔴 높음", "medium": "🟠 중간", "low": "🟡 낮음"}
        findings = "\n\n".join(f"**{n}. {words[f['severity']]}** `{f['path']}:{f['line']}`\n\n{safe(f['problem'])}\n\n- 이런 때 생김: {safe(f['scenario'])}\n- 고치는 방법: {safe(f['suggestion'])}"
                               for n, f in enumerate(data["findings"], 1))
        checks, summary = bullets(data["manual_checks"]), safe(data["summary"])
    except (KeyError, TypeError, ValueError) as e:
        sys.exit(f"::error::code-review.json 오류: {type(e).__name__}: {e}")
    merge = data["verdict"] == "merge" and not blocking
    write(out, "## 🔍 코드 리뷰: " + ("머지해도 됩니다" if merge else "먼저 고치는 것이 좋습니다"), summary, f"### 통과 기준\n\n| 기준 | 만족 | 근거 |\n|---|---|---|\n{criteria}",
          "### 발견한 문제\n\n" + (findings or "없음"), f"### 직접 확인할 것\n\n{checks}" if checks else "",
          "_고치려면 `/fix 리뷰의 1번을 고쳐 주세요`처럼 댓글을 남겨 주세요. 머지할지는 직접 정합니다._")


def merged(result, out):
    result = load(result, {})
    ok = result.get("outcome") == "passed"
    fails = [f"{c['path']} › {c['name']}" for c in [*[t for t in result.get("tests", []) if t["status"] != "passed"], *result.get("related", {}).get("new_failures", [])]]
    write(out, "## " + ("✅ 머지 후 테스트를 통과했습니다" if ok else f"❌ 머지 후 테스트를 통과하지 못했습니다 ({result.get('outcome', '결과 없음')})"),
          tests(result) if result.get("tests") else safe(" ".join(result.get("rejected_reasons", []))), "\n".join(f"- `{f}`" for f in fails[:20]))


if __name__ == "__main__":
    {"body": body, "change": change, "review": review, "merged": merged}[sys.argv[1]](*sys.argv[2:])
