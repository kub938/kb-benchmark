#!/usr/bin/env python3
"""해결 방안 문서를 만든다. 이슈 설명 문서와는 따로 올린다.

해결 방안이 나오면 바로 만들고, 테스트가 준비되면 테스트 코드, 수정 전 실행 결과, 검토 버튼을 더해 다시 만든다.
사용법: render_solution_page.py <상태 폴더> <결과 HTML>
  상태 폴더의 state.json, issue.json, solution-plan.json, test-list.json, tests.patch, before-fix-result.json 을 읽는다.
  Claude 를 거치지 않고 실제 파일을 그대로 보여 주므로, 사용자가 본 테스트와 승인되는 테스트가 같다.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

CONFIG = Path(__file__).resolve().parent.parent / "doc-feedback"


def load(folder: Path, name: str, default=None):
    path = folder / name
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def items(values) -> str:
    return "<ul>" + "".join(f"<li>{escape(v)}</li>" for v in values) + "</ul>" if values else "<p>없음</p>"


def table(heads, rows) -> str:
    head = "".join(f"<th>{escape(h)}</th>" for h in heads)
    return f'<div class="scroll"><table class="review-table"><tr>{head}</tr>' + "".join(f"<tr>{''.join(f'<td>{c}</td>' for c in row)}</tr>" for row in rows) + "</table></div>"


def code(text) -> str:
    return f"<code>{escape(text)}</code>"


def nowrap(text) -> str:
    return f'<span class="nowrap">{escape(text)}</span>'


def plan_section(plan) -> str:
    files = [(code(f["path"]) + (' <span class="badge role">새 파일</span>' if f.get("new") else ""), escape(f["change"]), escape(f["reason"])) for f in plan["files"]]
    questions = ""
    if plan["policy_questions"]:
        questions = f'<div class="card hot"><h3>승인하기 전에 정해 주세요</h3>{items(plan["policy_questions"])}</div>'
    steps = "<ol>" + "".join(f"<li>{escape(s)}</li>" for s in plan["steps"]) + "</ol>" if plan["steps"] else "<p>없음</p>"
    others = items([f"{a['option']} → {a['reason']}" for a in plan["alternatives"]])
    return f"""<h2>해결 방안</h2>
<div class="card"><dl><dt>원인</dt><dd>{escape(plan["cause"])}</dd><dt>해결 방안</dt><dd>{escape(plan["solution"])}</dd><dt>구현 순서</dt><dd>{steps}</dd></dl></div>
{questions}
<div class="card"><h3>바꿀 파일</h3>{table(("파일", "바꿀 내용", "이유"), files)}</div>
<div class="card"><h3>영향을 받는 곳</h3>{items(plan["impact"])}</div>
<details class="code"><summary>고르지 않은 방법</summary>{others}</details>"""


def test_section(listing, result, patch) -> str:
    state = {(t["path"], t["name"]): t["status"] for t in (result or {}).get("tests", [])}
    words = {"failed": "실패", "error": "오류", "passed": "통과", "skipped": "건너뜀", "not_run": "실행 안 됨"}
    rows = []
    for t in (listing or {}).get("tests", []):
        for name in t["names"]:
            now = words.get(state.get((t["path"], name)), "-")
            expected = "실패해야 함 (이슈 재현)" if t["before_fix"] == "fail" else "통과해야 함 (원래 동작)"
            rows.append((" ".join(map(nowrap, t["criteria"])), f"{escape(t['description'])}<br>{code(name)}", expected, f"<strong>{now}</strong>"))
    out = "<h2>테스트 코드</h2>"
    if rows:
        out += f'<div class="card"><h3>테스트가 확인하는 것</h3>{table(("기준", "확인하는 동작", "수정 전 예상", "수정 전 결과"), rows)}</div>'
    for part in re.split(r"(?m)^(?=diff --git )", patch):
        if not part.startswith("diff --git "):
            continue
        name = part.splitlines()[0].rsplit(" b/", 1)[-1]
        body = []
        # 파일 머리말은 빼고 바뀐 부분만 보여 준다
        for line in part[part.find("\n@@") + 1:].splitlines() if "\n@@" in part else ["(내용 변경 없음)"]:
            kind = {"+": "diff-add", "-": "diff-del"}.get(line[:1])
            body.append(f'<span class="{kind}">{escape(line)}</span>' if kind else escape(line))
        out += f'<details class="code"><summary>{escape(name)}</summary><pre><code>{chr(10).join(body)}</code></pre></details>'
    return out


def review_section(folder, state, config) -> str:
    if state["status"] == "solution_ready":
        return "<h2>테스트 코드</h2><div class=\"card\">테스트를 쓰고 수정 전 코드에서 실패하는지 확인하고 있습니다. 끝나면 이 자리에 테스트 코드와 검토 버튼이 생깁니다. 이 화면은 저절로 바뀌지 않으므로 새로고침해 주세요.</div>"
    patch = (folder / "tests.patch").read_text(encoding="utf-8", errors="replace") if (folder / "tests.patch").is_file() else ""
    settings = {"sink_url": config["sink_url"], "issue": f"{config['issue_key_prefix']}{state['issue']}", "revision": state["revision"],
                "blocked": state.get("blocked") or "", "actions_url": config["actions_url"]}
    panel = (CONFIG / "user-review-panel.html").read_text(encoding="utf-8")
    panel = panel.replace("__REVIEW_CONFIG__", json.dumps(settings, ensure_ascii=False).replace("<", "\\u003c"))
    return "\n".join([test_section(load(folder, "test-list.json"), load(folder, "before-fix-result.json"), patch), "<h2>사용자 검토</h2>", panel])


def main(folder, target):
    folder = Path(folder)
    state, plan, issue = load(folder, "state.json"), load(folder, "solution-plan.json"), load(folder, "issue.json")
    config = json.loads((CONFIG / "config.json").read_text(encoding="utf-8"))
    criteria = table(("기준", "내용"), [(nowrap(c["id"]), escape(c["text"])) for c in plan["criteria"]])
    sha, repo = state["code_sha"], state["code_repo"]
    meta = "".join(f"<span>{part}</span>" for part in (
        f'<a href="{escape(issue["url"])}">이슈 #{state["issue"]}</a>', f'<a href="{escape(state["doc_url"])}">이슈 설명 문서</a>',
        f'분석한 코드 <a href="https://github.com/{escape(repo)}/tree/{sha}"><code>{sha[:9]}</code></a>'))
    values = {"TITLE": escape(f"해결 방안: {issue['title']}"), "META": meta,
              "BODY": "\n".join([plan_section(plan), f'<h2>통과 기준</h2><div class="card">{criteria}</div>', review_section(folder, state, config)])}
    # 한 번에 바꿔, 내용에 든 __BODY__ 같은 글자가 다시 바뀌지 않게 한다
    page = (CONFIG / "solution-page.html").read_text(encoding="utf-8")
    Path(target).write_text(re.sub(r"__(TITLE|META|BODY)__", lambda m: values[m[1]], page), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
