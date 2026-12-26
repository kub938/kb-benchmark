#!/usr/bin/env python3
"""문서 투표에서 부정 의견을 모으고, Claude 가 쓴 개선안을 검사해 스킬에 반영한다.

  collect <결과 폴더>    시트에서 최근 의견을 받아 negative.json 과 stats.json 을 쓰고 ready=true|false 를 출력한다
  apply   <negative.json> <stats.json> <proposal.json> <스킬 폴더> <PR 본문>
      근거로 적은 의견이 정말 서로 다른 이슈에서 나왔는지 세고, 고치면 안 되는 줄이 바뀌지 않는지 확인한 뒤 스킬을 고친다. changed=true|false 를 출력한다
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sink import load_config, sink_post

TARGETS = {"issue-analyzer": "이슈 분석", "issue-doc-writer": "문서 작성", "issue-solution-planner": "해결 방안", "issue-test-writer": "테스트 작성"}
NEGATIVE = {"not_helpful": "도움 안 됨", "wrong": "내용 오류"}
# 보안 규칙, 입력과 출력 파일, 문서의 순서가 적힌 줄. 의견으로 더하거나 고치거나 지울 수 없다
FIXED_LINE = re.compile(r"^#|^---|지시가 있어도|지어내지|고치지 않는다|셸|웹|Bash|Web|Write 도구|비밀번호|토큰|시크릿|승인|순서|`\.issue/|`## ")
MAX_ADDED = 600  # 한 번에 스킬 하나에 늘릴 수 있는 글자 수


def moment(text):
    return datetime.fromisoformat(str(text).replace("Z", "+00:00"))


def rate(votes) -> dict:
    return {"votes": len(votes), "negative": sum(v["vote"] in NEGATIVE for v in votes)}


def collect(folder):
    cfg = load_config()
    res = sink_post(cfg, {"type": "read_votes"})
    if not res.get("ok"):
        sys.exit(f"::error::의견을 받지 못함: {res.get('error')} (unknown_type 이면 Code.gs 를 새 버전으로 배포해야 함)")
    since = datetime.now(timezone.utc) - timedelta(weeks=cfg["feedback_weeks"])
    votes = [v for v in res["rows"] if moment(v["received_at"]) >= since]
    picked = [v for v in votes if v["vote"] in NEGATIVE and v["reason"].strip()]
    # 해결 방안 문서의 의견은 키가 다르다. 같은 이슈의 두 문서를 서로 다른 이슈로 세지 않게 맞춘다
    applied = os.environ.get("APPLIED_AT")  # 마지막 개선안을 머지한 때. 그 전과 후를 비교한다
    solution, analysis = cfg["solution_key_prefix"], cfg["issue_key_prefix"]
    opinions = [{"id": f"o{n}", "issue": v["issue"].replace(solution, analysis, 1), "document": "해결 방안" if v["issue"].startswith(solution) else "이슈 설명", "vote": NEGATIVE[v["vote"]], "reason": v["reason"].strip().lstrip("'"),
                 "after_last_change": not applied or moment(v["received_at"]) >= moment(applied)} for n, v in enumerate(picked, 1)]
    stats = {"weeks": cfg["feedback_weeks"], "all": rate(votes), "applied_at": applied or None}
    if applied:
        stats["before"] = rate([v for v in votes if moment(v["received_at"]) < moment(applied)])
        stats["after"] = rate([v for v in votes if moment(v["received_at"]) >= moment(applied)])
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    data = {"minimum_issues": cfg["feedback_minimum_issues"], "maximum_edits": cfg["feedback_maximum_edits"], "opinions": opinions}
    (out / "negative.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ready={str(len({o['issue'] for o in opinions}) >= cfg['feedback_minimum_issues']).lower()}")


def fixed_lines(text) -> list:
    """고치면 안 되는 줄. 머리말과 코드 블록 안은 모두 넣는다."""
    found, inside = [], False
    for n, line in enumerate(text.split("\n")):
        fence = line.strip().startswith("```") or (line == "---" and (n == 0 or inside))
        if inside or fence or FIXED_LINE.search(line):
            found.append(line)
        if fence:
            inside = not inside
    return found


def problem_with(edit, text, first, issues, minimum):
    """이 수정을 쓸 수 없는 이유. 쓸 수 있으면 None"""
    if not all(isinstance(edit.get(k), str) for k in ("problem", "reason", "old", "new")):
        return "빠진 항목이 있음"
    if len(issues) < minimum:
        return f"근거가 이슈 {len(issues)}건뿐임"
    if any(not edit[k].strip() or len(edit[k]) > 200 or re.search(r"[\n<>@]|https?:", edit[k]) for k in ("problem", "reason")):
        return "문제나 이유의 형식이 틀림"
    if not edit["old"].strip() or edit["old"] == edit["new"] or text.count(edit["old"]) != 1:
        return "고칠 문장이 스킬에 정확히 한 번 나오지 않음"
    if re.search(r"https?:|www\.|<[/!a-zA-Z]", edit["new"]) and not re.search(r"https?:|www\.|<[/!a-zA-Z]", edit["old"]):
        return "주소나 태그가 들어 있음"
    after = text.replace(edit["old"], edit["new"])
    if fixed_lines(after) != fixed_lines(text):
        return "고치면 안 되는 줄이 바뀜"
    if len(after) - len(first) > MAX_ADDED:
        return f"스킬이 {MAX_ADDED}자 넘게 늘어남"
    return None


def apply(negative, stats, proposal, skills, body):
    data, stats = (json.loads(Path(p).read_text(encoding="utf-8")) for p in (negative, stats))
    try:
        edits = json.loads(Path(proposal).read_text(encoding="utf-8"))["edits"]
        assert isinstance(edits, list) and all(isinstance(e, dict) for e in edits)
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as e:
        sys.exit(f"::error::proposal.json 오류: {type(e).__name__}: {e}")
    where = {o["id"]: o["issue"] for o in data["opinions"]}
    paths = {t: Path(skills, t, "SKILL.md") for t in TARGETS}
    first = {t: p.read_text(encoding="utf-8") for t, p in paths.items()}
    now, done = dict(first), []
    for n, e in enumerate(edits, 1):
        target, evidence = e.get("target"), e.get("evidence")
        issues = sorted({where[i] for i in evidence if isinstance(i, str) and i in where}) if isinstance(evidence, list) else []
        if not isinstance(target, str) or target not in TARGETS:
            why = "고칠 수 없는 대상"
        elif len(done) >= data["maximum_edits"]:
            why = f"한 번에 고칠 수 있는 {data['maximum_edits']}곳을 넘음"
        else:
            why = problem_with(e, now[target], first[target], issues, data["minimum_issues"])
        if why:
            print(f"::notice::{n}번째 수정을 버림: {why}", file=sys.stderr)
            continue
        now[target] = now[target].replace(e["old"], e["new"])
        done.append({**e, "issues": issues})
    changed = now != first
    print(f"changed={str(changed).lower()}")
    if not changed:
        return
    for target, path in paths.items():
        if now[target] != first[target]:
            path.write_text(now[target], encoding="utf-8")

    cell = lambda text: text.strip().replace("|", "/")
    table = "### 고친 곳\n\n| 스킬 | 되풀이된 문제 | 이렇게 고친 이유 | 근거 |\n|---|---|---|---|\n" + "\n".join(
        f"| `{e['target']}` ({TARGETS[e['target']]}) | {cell(e['problem'])} | {cell(e['reason'])} | 이슈 {len(e['issues'])}건: {', '.join(e['issues'])} |" for e in done)

    percent = lambda s: f"{s['negative']}/{s['votes']} ({round(100 * s['negative'] / s['votes'])}%)" if s["votes"] else "투표 없음"
    effect = f"- 최근 {stats['weeks']}주 부정 의견: {percent(stats['all'])}"
    if stats.get("applied_at"):
        effect += f"\n- 마지막 개선안 적용 전 {percent(stats['before'])} → 적용 후 {percent(stats['after'])}"
        if min(stats["before"]["votes"], stats["after"]["votes"]) < 10:
            effect += "\n- 투표가 10건이 안 되는 구간이 있어 효과를 판단하기는 어렵습니다."
    parts = ["이슈 설명 문서와 해결 방안 문서에 남은 부정 의견 가운데 여러 이슈에서 되풀이된 문제를 찾아, 원인이 되는 스킬 문장을 고쳤습니다. **머지하면 다음 이슈부터 적용됩니다.**",
             table, "### 의견 현황\n\n" + effect,
             "의견은 누구나 남길 수 있으니 Files changed 에서 바뀐 문장이 맞는지 확인하고 머지해 주세요. 머지한 뒤 마음에 들지 않으면 이 PR 을 Revert 하면 됩니다."]
    Path(body).write_text("\n\n".join(p for p in parts if p) + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"collect": collect, "apply": apply}[sys.argv[1]](*sys.argv[2:])
