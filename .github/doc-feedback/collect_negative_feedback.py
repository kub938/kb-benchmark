#!/usr/bin/env python3
"""문서 투표에서 부정 의견을 모으고, Claude 가 쓴 개선안을 검사해 저장한다.

  collect <결과 폴더>    시트에서 최근 의견을 받아 negative.json 과 stats.json 을 쓰고 ready=true|false 를 출력한다
  apply   <negative.json> <stats.json> <proposal.json> <개선안 폴더> <PR 본문>
      근거로 적은 의견이 정말 서로 다른 이슈에서 나왔는지 세어 보고, 모자라면 버린다. changed=true|false 를 출력한다
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sink import load_config, sink_post

TARGETS = {"issue-explainer": "이슈 분석", "issue-doc-writer": "문서 작성", "issue-solution-planner": "해결 방안", "issue-test-writer": "테스트 작성"}
NEGATIVE = {"not_helpful": "도움 안 됨", "wrong": "내용 오류"}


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
    solution, analysis = cfg["solution_key_prefix"], cfg["issue_key_prefix"]
    opinions = [{"id": f"o{n}", "issue": v["issue"].replace(solution, analysis, 1), "document": "해결 방안" if v["issue"].startswith(solution) else "이슈 설명", "vote": NEGATIVE[v["vote"]], "reason": v["reason"].strip().lstrip("'")} for n, v in enumerate(picked, 1)]
    # 지금 적용 중인 개선안이 머지되기 전과 후를 비교한다
    applied = os.environ.get("APPLIED_AT")
    stats = {"weeks": cfg["feedback_weeks"], "all": rate(votes), "applied_at": applied or None}
    if applied:
        stats["before"] = rate([v for v in votes if moment(v["received_at"]) < moment(applied)])
        stats["after"] = rate([v for v in votes if moment(v["received_at"]) >= moment(applied)])
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    data = {"minimum_issues": cfg["feedback_minimum_issues"], "maximum_rules": cfg["feedback_maximum_rules"], "opinions": opinions}
    (out / "negative.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ready={str(len({o['issue'] for o in opinions}) >= cfg['feedback_minimum_issues']).lower()}")


def valid(rule) -> bool:
    texts = (rule.get("problem"), rule.get("rule"))
    return rule.get("target") in TARGETS and all(isinstance(t, str) and t.strip() and len(t) <= 200 and not re.search(r"[\n<>@]|https?:", t) for t in texts)


def apply(negative, stats, proposal, folder, body):
    data, stats = (json.loads(Path(p).read_text(encoding="utf-8")) for p in (negative, stats))
    try:
        wanted = json.loads(Path(proposal).read_text(encoding="utf-8"))
        rules, removals = wanted["improvements"], wanted.get("removed", [])
        assert all(isinstance(r, dict) for r in [*rules, *removals])
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as e:
        sys.exit(f"::error::proposal.json 오류: {type(e).__name__}: {e}")
    source = Path(folder, "improvements.json")
    old = {r["id"]: r for r in json.loads(source.read_text(encoding="utf-8"))["improvements"]}
    where = {o["id"]: o["issue"] for o in data["opinions"]}
    number = max([int(i[1:]) for i in old], default=0)
    today = datetime.now(timezone.utc).date().isoformat()
    keep, added, edited, dropped = [], [], [], []
    for r in rules:
        before = old.get(r.get("id"))
        if before and any(k["id"] == before["id"] for k in keep):
            continue
        if before and all(r.get(k) == before[k] for k in ("target", "problem", "rule")):
            keep.append(before)
            continue
        issues = sorted({where[e] for e in r.get("evidence") or [] if e in where})
        if not valid(r) or len(issues) < data["minimum_issues"]:
            dropped.append(r)
            if before:
                keep.append(before)
            continue
        if before is None:
            number += 1
        new = {"id": before["id"] if before else f"R{number}", "target": r["target"], "problem": r["problem"].strip(), "rule": r["rule"].strip(), "issues": issues, "date": today}
        keep.append(new)
        (edited if before else added).append(new)
    # 이유를 적지 않고 빠뜨린 규칙은 남긴다
    reasons = {r.get("id"): str(r.get("reason") or "") for r in removals}
    kept = {k["id"] for k in keep}
    keep += [r for i, r in old.items() if i not in kept and not reasons.get(i)]
    removed = [r for i, r in old.items() if i not in {k["id"] for k in keep}]
    for target in TARGETS:
        if len([k for k in keep if k["target"] == target]) > data["maximum_rules"]:
            sys.exit(f"::error::{target} 의 규칙이 {data['maximum_rules']}개를 넘음")
    changed = bool(added or edited or removed)
    print(f"changed={str(changed).lower()}")
    if dropped:
        print(f"::notice::근거가 모자라거나 형식이 틀려 버린 개선안 {len(dropped)}개", file=sys.stderr)
    if not changed:
        return
    keep.sort(key=lambda r: int(r["id"][1:]))
    source.write_text(json.dumps({"improvements": keep}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for target in TARGETS:
        mine, path = [k for k in keep if k["target"] == target], Path(folder, f"{target}.md")
        if mine:
            path.write_text(f"# {TARGETS[target]}에 더 지킬 것\n\n이전 문서에서 되풀이된 문제를 고치는 규칙이다. 스킬과 충돌하면 스킬을 우선한다.\n\n"
                            + "\n".join(f"- {k['rule']}" for k in mine) + "\n", encoding="utf-8")
        else:
            path.unlink(missing_ok=True)

    def table(title, rows):
        return f"### {title}\n\n| 대상 | 되풀이된 문제 | 규칙 | 근거 |\n|---|---|---|---|\n" + "\n".join(
            f"| {TARGETS[r['target']]} | {r['problem'].replace('|', '/')} | {r['rule'].replace('|', '/')} | 이슈 {len(r['issues'])}건: {', '.join(r['issues'])} |" for r in rows) if rows else ""

    percent = lambda s: f"{s['negative']}/{s['votes']} ({round(100 * s['negative'] / s['votes'])}%)" if s["votes"] else "투표 없음"
    effect = f"- 최근 {stats['weeks']}주 부정 의견: {percent(stats['all'])}"
    if stats.get("applied_at"):
        effect += f"\n- 지금 개선안 적용 전 {percent(stats['before'])} → 적용 후 {percent(stats['after'])}"
        if min(stats["before"]["votes"], stats["after"]["votes"]) < 10:
            effect += "\n- 투표가 10건이 안 되는 구간이 있어 효과를 판단하기는 어렵습니다."
    gone = "### 지운 규칙\n\n" + "\n".join(f"- {r['rule']} (이유: {re.sub(r'[<>@]|https?:', '', reasons.get(r['id'], ''))[:200]})" for r in removed) if removed else ""
    parts = ["이슈 설명 문서와 해결 방안 문서에 남은 부정 의견 가운데 여러 이슈에서 되풀이된 것을 프롬프트 개선안으로 정리했습니다. **머지하면 다음 이슈부터 적용됩니다.**",
             table("더한 규칙", added), table("고친 규칙", edited), gone, "### 의견 현황\n\n" + effect,
             "의견은 누구나 남길 수 있으니 규칙이 맞는지 확인하고 머지해 주세요. 필요 없는 규칙은 `improvements.json`과 같은 이름의 `.md` 파일에서 함께 지우면 됩니다."]
    Path(body).write_text("\n\n".join(p for p in parts if p) + "\n", encoding="utf-8")


if __name__ == "__main__":
    {"collect": collect, "apply": apply}[sys.argv[1]](*sys.argv[2:])
