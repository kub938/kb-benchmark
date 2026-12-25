#!/usr/bin/env python3
"""이슈 설명 문서에 해결 방안, 통과 기준, 테스트 코드, 수정 전 실행 결과와 검토 버튼을 넣는다.

사용법: render_user_review_page.py <상태 폴더> <결과 HTML>
  상태 폴더의 state.json, doc.html, solution-plan.json, test-list.json, tests.patch, before-fix-result.json 을 읽는다.
  Claude 를 거치지 않고 실제 파일을 그대로 보여 주므로, 사용자가 본 테스트와 승인되는 테스트가 같다.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

CONFIG = Path(__file__).resolve().parent.parent / "doc-feedback"
STYLE = """<style>
  .review-table { width: 100%; border-collapse: collapse; font-size: 14px; }
  .review-table th, .review-table td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--border); overflow-wrap: anywhere; }
  .review-table th { color: var(--muted); font-size: 13px; white-space: nowrap; }
  .scroll { overflow-x: auto; }
  details.code { margin: 12px 0; } details.code summary { cursor: pointer; font-weight: 600; overflow-wrap: anywhere; }
  .diff-add { background: rgba(46,160,67,.16); display: inline-block; min-width: 100%; }
  .diff-del { background: rgba(209,36,47,.14); display: inline-block; min-width: 100%; }
</style>"""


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
            rows.append((escape(", ".join(t["criteria"])), f"{escape(t['description'])}<br>{code(name)}", expected, f"<strong>{now}</strong>"))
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


def main(folder, target):
    folder = Path(folder)
    state, plan = load(folder, "state.json"), load(folder, "solution-plan.json")
    config = json.loads((CONFIG / "config.json").read_text(encoding="utf-8"))
    patch = (folder / "tests.patch").read_text(encoding="utf-8", errors="replace") if (folder / "tests.patch").is_file() else ""
    criteria = table(("기준", "내용"), [(escape(c["id"]), escape(c["text"])) for c in plan["criteria"]])
    panel = (CONFIG / "user-review-panel.html").read_text(encoding="utf-8")
    settings = {"sink_url": config["sink_url"], "issue": f"{config['issue_key_prefix']}{state['issue']}", "revision": state["revision"],
                "blocked": state.get("blocked") or "", "actions_url": config["actions_url"]}
    panel = panel.replace("__REVIEW_CONFIG__", json.dumps(settings, ensure_ascii=False).replace("<", "\\u003c"))
    body = "\n".join([STYLE, plan_section(plan), f'<h2>통과 기준</h2><div class="card">{criteria}</div>',
                      test_section(load(folder, "test-list.json"), load(folder, "before-fix-result.json"), patch), "<h2>사용자 검토</h2>", panel])
    html = (folder / "doc.html").read_text(encoding="utf-8")
    at = html.rfind("<footer")
    if at == -1:
        at = html.rfind("</main>")
    if at == -1:
        sys.exit("::error::설명 문서에서 검토 내용을 넣을 자리를 찾지 못함")
    Path(target).write_text(html[:at] + body + "\n" + html[at:], encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
