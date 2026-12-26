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
sys.path.insert(0, str(CONFIG))
from inject_snippet import feedback_block  # noqa: E402


def load(folder: Path, name: str, default=None):
    path = folder / name
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def rich(text, source) -> str:
    """백틱은 코드로, 경로:줄 은 파일 이름만 보이는 링크로 바꾼다. source 는 분석한 코드의 GitHub 주소다."""
    def location(m):
        path, first, last = m[1], m[2], m[3]
        name = f"{path.rsplit('/', 1)[-1]}:{first}" + (f"-{last}" if last else "")
        if "/" not in path:
            return f"<code>{name}</code>"
        return f'<a class="loc" href="{source}/{path}#L{first}{f"-L{last}" if last else ""}" title="{path}">{name}</a>'

    # "`이름` 가" 처럼 코드 뒤에 띄어 쓴 조사는 붙인다
    text = re.sub(r"(`[^`]+`) (?=(?:가|를|을|은|는|의|로|으로|와|과|에|도|만|에서|에만|에는)(?:[\s,.)]|$))", r"\1", text)
    out = []
    for i, part in enumerate(re.split(r"`([^`]+)`", text)):
        part = escape(part)
        linked = re.sub(r"(?<![\w./:@-])([\w.@-]+(?:/[\w.@-]+)*\.[A-Za-z]{1,5}):(\d+)(?:-(\d+))?", location, part)
        out.append(f"<code>{part}</code>" if i % 2 and linked == part else linked)
    return "".join(out)


def sentences(text) -> list:
    """문장마다 나눈다. 괄호나 백틱 안에서는 나누지 않는다."""
    found, now = [], ""
    for piece in re.split(r"(?<=[가-힣)]\.)\s+", text.strip()):
        now = f"{now} {piece}".strip()
        if now.count("`") % 2 == 0 and now.count("(") <= now.count(")"):
            found.append(now)
            now = ""
    return [*found, now] if now else found


def full_paths(plan: dict) -> dict:
    """앞에서 전체 경로로 적은 파일은 뒤에서 이름만 적어도 링크가 되게 전체 경로로 바꾼다."""
    text = json.dumps(plan, ensure_ascii=False)
    paths = {}
    for path in set(re.findall(r"[\w.@-]+(?:/[\w.@-]+)+\.[A-Za-z]{1,5}", text)):
        paths.setdefault(path.rsplit("/", 1)[-1], set()).add(path)
    for name, found in paths.items():
        if len(found) == 1:
            text = re.sub(rf"(?<![\w./@-]){re.escape(name)}(?=:\d)", lambda _: next(iter(found)), text)
    return json.loads(text)


def lines(text, source) -> str:
    return "".join(f"<p>{rich(s, source)}</p>" for s in sentences(text))


def items(values, source, tag="ul") -> str:
    return f"<{tag}>" + "".join(f"<li>{lines(v, source)}</li>" for v in values) + f"</{tag}>" if values else "<p>없음</p>"


def file_name(path) -> str:
    folder, _, name = path.rpartition("/")
    return f'<strong class="file">{escape(name)}</strong><span class="folder">{escape(folder)}</span>'


def plan_section(plan, source) -> str:
    files = "".join(
        f'<li>{file_name(f["path"])}{"<span class=badge>새 파일</span>" if f.get("new") else ""}'
        f'{lines(f["change"], source)}<div class="why"><b>이유</b><div>{lines(f["reason"], source)}</div></div></li>' for f in plan["files"])
    others = "".join(f'<li><strong>{rich(a["option"], source)}</strong>{lines(a["reason"], source)}</li>' for a in plan["alternatives"])
    return f"""<section id="solution"><h2>해결 방안</h2>
<h3>원인</h3>{lines(plan["cause"], source)}
<h3>고치는 방법</h3>{lines(plan["solution"], source)}
<h3>구현 순서</h3>{items(plan["steps"], source, "ol")}</section>
<section id="impact"><h2>영향을 받는 곳</h2>{items(plan["impact"], source)}
<details><summary>바꿀 파일 <span class="count">{len(plan["files"])}개</span></summary><ul class="rows">{files}</ul></details>
<details><summary>고르지 않은 방법 <span class="count">{len(plan["alternatives"])}개</span></summary><ul class="rows">{others or "<li>없음</li>"}</ul></details></section>"""


def question_section(plan, source) -> str:
    if not plan["policy_questions"]:
        return ""
    return f"""<section id="questions"><h2>승인하기 전에 정해 주세요</h2>
<div class="card ask">{items(plan["policy_questions"], source, "ol")}
<p class="note">이대로 괜찮으면 답하지 않아도 됩니다. 다르게 하려면 사용자 검토의 요청 내용에 적고 <strong>이슈 분석 다시</strong>를 눌러 주세요.</p></div></section>"""


def test_status(expected, results) -> str:
    """수정 전 코드에서 예상대로 나왔는지 한 마디로 보여 준다."""
    words = {"failed": "실패", "error": "오류", "passed": "통과", "skipped": "건너뜀", "not_run": "실행 안 됨"}
    want = "failed" if expected == "fail" else "passed"
    if not results or None in results:
        return '<span class="badge">수정 전 결과 없음</span>'
    if set(results) == {want}:
        return '<span class="badge fail">수정 전 실패 확인</span>' if want == "failed" else '<span class="badge pass">원래 되던 동작</span>'
    return f'<span class="badge warn">예상은 {words[want]}, 결과는 {", ".join(sorted({words.get(r, r) for r in results}))}</span>'


def test_section(listing, result, patch, source) -> str:
    state = {(t["path"], t["name"]): t["status"] for t in (result or {}).get("tests", [])}
    rows = []
    for t in (listing or {}).get("tests", []):
        ids = "".join(f'<span class="badge id">{escape(c)}</span>' for c in t["criteria"])
        names = "".join(f"<li><code>{escape(n)}</code></li>" for n in t["names"])
        status = test_status(t["before_fix"], [state.get((t["path"], n)) for n in t["names"]])
        rows.append(f'<li><div class="tags">{ids}{status}</div>{lines(t["description"], source)}<ul class="names">{names}</ul></li>')
    out = '<section id="tests"><h2>테스트 코드</h2>'
    if rows:
        out += ('<p class="note"><b>수정 전 실패 확인</b>은 이슈의 버그를 재현한 테스트이고, <b>원래 되던 동작</b>은 고친 뒤에도 그대로여야 하는 테스트입니다.</p>'
                f'<ul class="rows">{"".join(rows)}</ul>')
    for part in re.split(r"(?m)^(?=diff --git )", patch):
        if not part.startswith("diff --git "):
            continue
        name = part.splitlines()[0].rsplit(" b/", 1)[-1]
        body = []
        # 파일 머리말은 빼고 바뀐 부분만 보여 준다
        for line in part[part.find("\n@@") + 1:].splitlines() if "\n@@" in part else ["(내용 변경 없음)"]:
            kind = {"+": "diff-add", "-": "diff-del"}.get(line[:1])
            body.append(f'<span class="{kind}">{escape(line)}</span>' if kind else escape(line))
        out += f'<details><summary>{file_name(name)}</summary><pre><code>{chr(10).join(body)}</code></pre></details>'
    return out + "</section>"


def review_section(folder, state, config, plan, source) -> str:
    if state["status"] == "solution_ready":
        return '<section id="tests"><h2>테스트 코드</h2><div class="card">테스트를 쓰고 수정 전 코드에서 실패하는지 확인하고 있습니다. 끝나면 이 자리에 테스트 코드와 검토 버튼이 생깁니다. 이 화면은 저절로 바뀌지 않으므로 새로고침해 주세요.</div></section>' + question_section(plan, source)
    patch = (folder / "tests.patch").read_text(encoding="utf-8", errors="replace") if (folder / "tests.patch").is_file() else ""
    settings = {"sink_url": config["sink_url"], "issue": f"{config['issue_key_prefix']}{state['issue']}", "revision": state["revision"],
                "blocked": state.get("blocked") or "", "actions_url": config["actions_url"]}
    panel = (CONFIG / "user-review-panel.html").read_text(encoding="utf-8")
    panel = panel.replace("__REVIEW_CONFIG__", json.dumps(settings, ensure_ascii=False).replace("<", "\\u003c"))
    return "\n".join([test_section(load(folder, "test-list.json"), load(folder, "before-fix-result.json"), patch, source), question_section(plan, source), '<section id="review"><h2>사용자 검토</h2>', panel, "</section>"])


def feedback_section(state, config) -> str:
    # 이슈 설명 문서의 의견과 섞이거나 덮어쓰지 않게 이슈 키를 다르게 쓴다
    block = feedback_block({"issue": f"{config['solution_key_prefix']}{state['issue']}"}, config["sink_url"], "이 해결 방안이 도움이 됐나요?", "내용 오류")
    return f"""<section id="feedback"><h2>문서 의견</h2>
<p class="note">다음 이슈의 해결 방안과 테스트를 더 잘 만드는 데 씁니다. 이 이슈의 내용을 바꾸려면 여기가 아니라 <strong>사용자 검토</strong>에서 요청해 주세요.</p>
{block}</section>"""


def main(folder, target):
    folder = Path(folder)
    state, plan, issue = load(folder, "state.json"), full_paths(load(folder, "solution-plan.json")), load(folder, "issue.json")
    config = json.loads((CONFIG / "config.json").read_text(encoding="utf-8"))
    sha = state["code_sha"]
    source = f"https://github.com/{escape(state['code_repo'])}/blob/{sha}"
    criteria = "".join(f'<li><span class="badge id">{escape(c["id"])}</span><div>{lines(c["text"], source)}</div></li>' for c in plan["criteria"])
    meta = "".join(f"<span>{part}</span>" for part in (
        f'<a href="{escape(issue["url"])}">이슈 #{state["issue"]}</a>', f'<a href="{escape(state["doc_url"])}">이슈 설명 문서</a>',
        f'분석한 코드 <a href="https://github.com/{escape(state["code_repo"])}/tree/{sha}"><code>{sha[:9]}</code></a>'))
    menu = [("solution", "해결 방안"), ("impact", "영향을 받는 곳"), ("criteria", "통과 기준"), ("tests", "테스트 코드")]
    if plan["policy_questions"]:
        menu.append(("questions", f"정할 것 {len(plan['policy_questions'])}개"))
    if state["status"] != "solution_ready":
        menu.append(("review", "사용자 검토"))
    menu.append(("feedback", "문서 의견"))
    top = f'<p class="lead">{rich(plan["summary"], source)}</p><nav>' + "".join(f'<a href="#{i}">{t}</a>' for i, t in menu) + "</nav>"
    values = {"TITLE": escape(issue["title"]), "META": meta,
              "BODY": "\n".join([top, plan_section(plan, source), f'<section id="criteria"><h2>통과 기준</h2><ul class="criteria">{criteria}</ul></section>', review_section(folder, state, config, plan, source), feedback_section(state, config)])}
    # 한 번에 바꿔, 내용에 든 __BODY__ 같은 글자가 다시 바뀌지 않게 한다
    page = (CONFIG / "solution-page.html").read_text(encoding="utf-8")
    Path(target).write_text(re.sub(r"__(TITLE|META|BODY)__", lambda m: values[m[1]], page), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
