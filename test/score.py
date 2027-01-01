#!/usr/bin/env python3
"""원인 분석(manifest.json)과 해결 방안(solution-plan.json)이 고른 파일을 실제 수정 커밋과 비교한다.

사용법: score.py <실행 기록 폴더> <지난 결과 폴더(docs/test)> <결과 폴더>
  실행 기록 폴더: eval-<케이스>/ 마다 Artifacts 를 푼 것. 비어 있으면 지난 결과만 다시 계산한다
grade, core_grade, usage, map_use 는 지난 측정(930d152d0 이전 test/score.py)에서 그대로 가져왔다.
"""
import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path

MAX_FILES = 15  # 지난 측정과 같은 예측 파일 수의 상한
CORE_LINES = 10  # 수정 커밋에서 코드가 이 줄 수 이상 바뀐 정답 파일을 핵심 파일로 본다
BEFORE = ["sonnet", "mapfix", "map3"]
RATES = ["핵심 적중률", "정답 적중률", "예측 적중률"]
COUNTS = ["핵심 적중 수", "핵심 파일 수", "적중 파일 수", "정답 파일 수", "예측 파일 수"]
USE = ["토큰", "비용(달러)", "시간(초)"]
HERE = Path(__file__).parent


def load(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def grade(truth: list, predicted: list) -> dict:
    """예측 파일 목록을 실제로 수정된 파일 목록과 비교한다. 모듈은 파일이 든 폴더로 본다."""
    folder = lambda f: f.rsplit("/", 1)[0]
    hit = [f for f in truth if f in predicted]
    truth_dirs, predicted_dirs = {folder(f) for f in truth}, {folder(f) for f in predicted}
    return {
        "정답 파일 수": len(truth), "예측 파일 수": len(predicted), "적중 파일 수": len(hit),
        "정답 적중률": round(len(hit) / len(truth), 4),
        "예측 적중률": round(len(hit) / len(predicted), 4) if predicted else 0,
        "상위3 적중": sum(f in truth for f in predicted[:3]),
        "모듈 적중률": round(len(truth_dirs & predicted_dirs) / len(truth_dirs), 4),
        "놓친 파일": [f for f in truth if f not in predicted],
        "정답 외 예측": [f for f in predicted if f not in truth],
    }


def core_grade(lines: dict, missed: list) -> dict:
    """정답 파일을 바뀐 코드 줄 수로 핵심과 부수로 나눠 각각의 적중률을 구한다."""
    groups = {"핵심": [f for f, n in lines.items() if n >= CORE_LINES],
              "부수": [f for f, n in lines.items() if n < CORE_LINES]}
    out = {}
    for name, files in groups.items():
        hit = sum(f not in missed for f in files)
        out[f"{name} 파일 수"], out[f"{name} 적중 수"] = len(files), hit
        out[f"{name} 적중률"] = round(hit / len(files), 4) if files else ""
    return out


def usage(messages: list) -> dict:
    """실행 기록에서 토큰(입력 + 캐시 생성 + 캐시 읽기 + 출력, 모든 모델 합계), 비용, 시간, 도구 호출 수를 뽑는다."""
    init = next((m for m in messages if m.get("type") == "system" and m.get("subtype") == "init"), {})
    result = next((m for m in reversed(messages) if m.get("type") == "result"), {})
    calls = [b for m in messages if m.get("type") == "assistant" for b in (m.get("message") or {}).get("content") or []
             if isinstance(b, dict) and b.get("type") == "tool_use"]
    tools = Counter(b.get("name") for b in calls)
    # 사용법(GUIDE.md)을 읽은 것은 KB 를 쓴 것으로 세지 않는다
    looked = [str(b["input"].get("file_path") or b["input"].get("path") or b["input"].get("pattern") or "")
              for b in calls if b.get("name") in ("Read", "Grep", "Glob") and isinstance(b.get("input"), dict)]
    kb_use = sum(".kb/" in f"{p}/" and not p.endswith("GUIDE.md") for p in looked)
    kinds = ("inputTokens", "cacheCreationInputTokens", "cacheReadInputTokens", "outputTokens")
    parts = {k: sum(v.get(k, 0) for v in (result.get("modelUsage") or {}).values()) for k in kinds}
    return {
        "토큰": sum(parts.values()), "토큰 구성": parts, "비용(달러)": round(result.get("total_cost_usd") or 0, 4),
        "시간(초)": round((result.get("duration_ms") or 0) / 1000, 1),
        "도구 호출 수": sum(tools.values()), "도구별": dict(tools), "KB 사용 횟수": kb_use,
        "막힌 도구": [d.get("tool_name") for d in result.get("permission_denials") or []],
        "모델": init.get("model"), "버전": init.get("claude_code_version"),
        "정상 종료": result.get("subtype") == "success" and not result.get("is_error"),
    }


def map_use(folder: Path, truth: list, messages: list) -> dict:
    """관계도 조건에서 정답이 단계마다 얼마나 남았는지와 설명을 얼마나 다시 썼는지 센다."""
    found = load(folder / "candidates.json")
    if not found:
        return {}
    pick = usage(load(folder / "pick-transcript.json", []))
    merged, inside = load(folder / "merge.json", {}), set(found["inside"])
    looked = [str((b.get("input") or {}).get("file_path") or "") for m in messages if m.get("type") == "assistant"
              for b in (m.get("message") or {}).get("content") or [] if isinstance(b, dict) and b.get("name") == "Read"]
    return {
        "고른 모듈": found["modules"], "고른 모듈의 정답": len(inside & set(truth)),
        "후보의 정답": len((inside | set(found["linked"])) & set(truth)),
        "읽은 정답": sum(any(p.endswith("/" + t) and "/.map/" not in p for p in looked) for t in truth),
        "후보 수": len(inside) + len(found["linked"]), "설명 붙은 후보": load(folder / "expand.json", {}).get("reused_notes", 0),
        **{k: merged.get(k, 0) for k in ("새 파일 설명", "고친 파일 설명", "버린 파일 설명", "고친 모듈 설명", "그대로 둔 모듈 설명")},
        "고르기 토큰": pick["토큰"], "고르기 비용(달러)": pick["비용(달러)"], "고르기 시간(초)": pick["시간(초)"],
        "고르기 도구 호출 수": pick["도구 호출 수"], "관계도 준비(초)": load(folder / "map.json", {}).get("seconds", ""),
    }


def score(case: str, files: list, truth: dict, lines: dict) -> dict:
    g = grade(truth[case], list(dict.fromkeys(files))[:MAX_FILES])
    return {**g, **core_grade(lines[case], g["놓친 파일"])}


def before(folder: Path, truth: dict, lines: dict) -> dict:
    """지난 실행을 다시 채점한다. 이번에 없는 문서 작성 단계의 사용량은 뺀다."""
    out = {}
    for path in sorted(folder.glob("c*-r1.json")):
        r = load(path)
        hit = [f for f in truth[r["케이스"]] if f not in r["놓친 파일"]]
        g = score(r["케이스"], hit + r["정답 외 예측"], truth, lines)
        out[r["케이스"]] = {**g, **{k: r[k] - r[f"문서 {k}"] for k in USE}}
    return out


def missed_core(folder: Path, case: str, files: list, lines: dict) -> dict:
    """놓친 핵심 파일이 분석의 어느 단계에서 빠졌는지 나눈다."""
    found, messages = load(folder / "candidates.json", {}), load(folder / "transcript.json", []) + load(folder / "revise-transcript.json", [])
    candidates = set(found.get("inside", [])) | set(found.get("linked", []))
    read = [str((b.get("input") or {}).get("file_path") or "") for m in messages if m.get("type") == "assistant"
            for b in (m.get("message") or {}).get("content") or [] if isinstance(b, dict) and b.get("name") == "Read"]
    out = {}
    for f in (f for f, n in lines[case].items() if n >= CORE_LINES and f not in files):
        opened = any(p.endswith("/" + f) or p == f for p in read)
        out[f] = "읽고도 뺌" if opened else "후보였지만 안 읽음" if f in candidates else "후보에 없었음"
    return out


def total(rows: dict) -> dict:
    """비율은 케이스마다 같은 비중으로 평균 내고, 파일 수는 더한다."""
    return {**{k: st.mean(r[k] for r in rows.values()) for k in RATES}, **{k: sum(r[k] for r in rows.values()) for k in COUNTS},
            **{k: st.mean(r[k] for r in rows.values()) for k in USE}}


def main():
    runs, old, out = map(Path, sys.argv[1:4])
    truth, lines = load(HERE / "truth.json"), load(HERE / "truth_lines.json")
    tables = {name: before(old / name / "runs", truth, lines) for name in BEFORE}
    first, analysis, solution, detail = {}, {}, {}, {}
    for folder in sorted(runs.glob("eval-c*")):
        case = load(folder / "meta.json", {}).get("case") or folder.name[5:]
        pick, main_use, plan_use = (usage(load(folder / f, [])) for f in ("pick-transcript.json", "transcript.json", "solution-transcript.json"))
        extra = [usage(load(folder / f)) for f in ("verify-1-transcript.json", "revise-transcript.json", "verify-2-transcript.json") if (folder / f).exists()]
        # 해결 방안을 Claude 와 Gemini 가 비교해 만든 실행의 나머지 Claude 단계. 비용과 시간은 해결 방안에 더한다
        team = [usage(load(f)) for f in sorted(folder.glob("design-*-transcript.json"))]
        files = (load(folder / "manifest.json") or {}).get("files")
        # 보완 전 예측. 검증 단계가 없던 실행은 최종 예측과 같다
        before_review = (load(folder / "manifest-1.json") or {}).get("files", files)
        reviews = [load(folder / f"cause-review-{i}.json") for i in (1, 2) if (folder / f"cause-review-{i}.json").exists()]
        plan = (load(folder / "solution-plan.json") or {}).get("files")
        ok = all(u["정상 종료"] for u in (pick, main_use, plan_use, *extra, *team)) and isinstance(files, list) and isinstance(plan, list)
        detail[case] = {"성공": ok, "모델": [u["모델"] for u in (pick, main_use, *extra, *team, plan_use)], "버전": [u["버전"] for u in (pick, main_use, *extra, *team, plan_use)],
                        "검증 판정": [r["verdict"] for r in reviews],
                        "막힌 도구": [t for u in (main_use, *extra, *team, plan_use) for t in u["막힌 도구"]]}
        if not ok:
            continue
        planned = [f["path"] for f in plan if not f.get("new")]
        spent = {k: pick[k] + main_use[k] for k in USE}
        reviewed = {k: spent[k] + sum(u[k] for u in extra) for k in USE}
        first[case] = {**score(case, before_review, truth, lines), **spent}
        analysis[case] = {**score(case, files, truth, lines), **reviewed}
        solution[case] = {**score(case, planned, truth, lines), **{k: reviewed[k] + plan_use[k] + sum(u[k] for u in team) for k in USE}}
        detail[case] |= {"분석 예측": files, "해결 방안 예측": planned, "새 파일": [f["path"] for f in plan if f.get("new")],
                         "분석이 놓친 핵심 파일": missed_core(folder, case, files, lines),
                         "해결 방안이 놓친 핵심 파일": [f for f, n in lines[case].items() if n >= CORE_LINES and f not in planned],
                         "관계도": map_use(folder, truth[case], load(folder / "transcript.json", []))}
    tables |= {"원인 분석(보완 전)": first, "원인 분석": analysis, "해결 방안": solution}
    summary = {k: {"케이스 수": len(v), **total(v)} for k, v in tables.items() if v}
    out.mkdir(parents=True, exist_ok=True)
    (out / "score.json").write_text(json.dumps({"전체": summary, "케이스별": tables, "실행": detail}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("| 조건 | 건수 | 핵심 | 정답 | 예측 | 핵심 파일 | 맞힌/정답 | 예측 수 | 토큰 | 비용 | 시간 |\n|" + "---|" * 11)
    for k, t in summary.items():
        print(f"| {k} | {t['케이스 수']} | {t['핵심 적중률']:.1%} | {t['정답 적중률']:.1%} | {t['예측 적중률']:.1%} | {t['핵심 적중 수']}/{t['핵심 파일 수']} "
              f"| {t['적중 파일 수']}/{t['정답 파일 수']} | {t['예측 파일 수']} | {t['토큰']:,.0f} | ${t['비용(달러)']:.2f} | {t['시간(초)']:.0f}초 |")
    shown = [k for k in ("mapfix", "원인 분석(보완 전)", "원인 분석", "해결 방안") if tables[k]]
    print("\n| 이슈 | " + " | ".join(f"{k} 핵심/정답/예측" for k in shown) + " |\n|" + "---|" * (len(shown) + 1))
    for case in sorted(truth):
        print(f"| {case} | " + " | ".join(" / ".join(f"{tables[k][case][r]:.0%}" for r in RATES) if case in tables[k] else "-" for k in shown) + " |")


if __name__ == "__main__":
    main()
