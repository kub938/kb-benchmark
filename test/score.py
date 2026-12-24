#!/usr/bin/env python3
"""테스트 실행을 채점해 문서 브랜치의 docs/test 에 기록한다. test.yml 이 모든 분석이 끝난 뒤 부른다.

사용법: python3 test/score.py <실행 결과 폴더> <docs/test 폴더>
  실행 결과 폴더: 실행마다 한 폴더에 meta.json, manifest.json, transcript.json(분석), write-transcript.json(문서 작성)
                  meta.json 의 name 은 result-<조건>-<케이스>-r<회차>
  만드는 파일 (<docs/test>/<조건>/ 아래)
    runs/<케이스>-r<회차>.json  실행 1회의 측정값
    results.csv                 실행 1회 = 1행
    summary.csv                 케이스별 회차 평균과 전체 평균
  <docs/test>/compare.csv       조건끼리 케이스별 평균 비교
  원인 일치는 같은 폴더의 cause.json 에서 읽는다: {"c1-r1": {"판정": "일치|일부|불일치", "이유": "..."}}
"""
import csv
import json
import re
import statistics as st
import sys
from collections import Counter
from pathlib import Path

MAX_FILES = 15  # 스킬이 정한 예측 파일 수의 상한
CORE_LINES = 10  # 수정 커밋에서 코드가 이 줄 수 이상 바뀐 정답 파일을 핵심 파일로 본다
RUN_RE = re.compile(r"result-([a-z0-9]+)-(c\d+)-r(\d+)")
AVERAGED = ["정답 적중률", "예측 적중률", "상위3 적중", "모듈 적중률", "토큰", "비용(달러)", "시간(초)", "도구 호출 수"]
SPLIT = ["핵심 적중률", "부수 적중률"]
COMPARED = ["정답 적중률", *SPLIT, "예측 적중률", "토큰", "비용(달러)", "시간(초)", "도구 호출 수"]
MAP_USE = ["고른 모듈의 정답", "후보의 정답", "읽은 정답", "후보 수", "설명 붙은 후보", "새 파일 설명", "고친 파일 설명", "고친 모듈 설명", "그대로 둔 모듈 설명", "고르기 토큰", "고르기 비용(달러)", "고르기 시간(초)", "관계도 준비(초)"]
WRITE_USE = ["문서 모델", "문서 토큰", "문서 비용(달러)", "문서 시간(초)"]
RELATED_USE = ["추가 전 정답 적중률", "추가 전 핵심 적중률", "추가한 파일 수", "추가해서 맞힌 수", "추가 확인 토큰", "추가 확인 비용(달러)", "추가 확인 시간(초)"]
KB_USE = ["KB 사용 횟수", "KB 생성(초)"]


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


def write_use(folder: Path) -> dict:
    """분석 결과로 HTML 문서를 만든 단계의 사용량. 분석과 다른 모델을 쓰므로 따로도 남긴다."""
    w = usage(load(folder / "write-transcript.json", []))
    return {"문서 모델": w["모델"], "문서 토큰": w["토큰"], "문서 비용(달러)": w["비용(달러)"], "문서 시간(초)": w["시간(초)"],
            "문서 도구 호출 수": w["도구 호출 수"], "문서 정상 종료": w["정상 종료"]}


def related_use(folder: Path, truth: list, lines: dict, files: list) -> dict:
    """비슷한 파일 30개를 주고 더 찾은 단계의 효과. 같은 분석에서 추가하기 전과 후를 비교한다."""
    before = load(folder / "manifest-before.json")
    if not before:
        return {}
    r, old = usage(load(folder / "related-transcript.json", [])), grade(truth, before["files"][:MAX_FILES])
    added = [f for f in files if f not in before["files"]]
    return {"추가 전 정답 적중률": old["정답 적중률"], "추가 전 핵심 적중률": core_grade(lines, old["놓친 파일"])["핵심 적중률"],
            "추가한 파일 수": len(added), "추가해서 맞힌 수": sum(f in truth for f in added),
            **{f"추가 확인 {k}": r[k] for k in ("토큰", "비용(달러)", "시간(초)", "도구 호출 수")}, "추가 확인 정상 종료": r["정상 종료"]}


def score_run(folder: Path, case: str, rnd: int, truth: dict) -> dict:
    manifest = load(folder / "manifest.json")
    files = manifest.get("files") if isinstance(manifest, dict) else None
    messages = load(folder / "transcript.json", [])
    use, extra, write = usage(messages), map_use(folder, truth[case], messages), write_use(folder)
    lines = load(Path(__file__).with_name("truth_lines.json"))[case]
    related = related_use(folder, truth[case], lines, [str(f) for f in files or []])
    # Claude 를 여러 번 부르므로 모두 더한 값을 이 실행의 값으로 쓴다
    for total in ("토큰", "비용(달러)", "시간(초)", "도구 호출 수"):
        use[total] = round(use[total] + write[f"문서 {total}"] + extra.get(f"고르기 {total}", 0) + related.get(f"추가 확인 {total}", 0), 4)
    ok = isinstance(files, list) and use["정상 종료"] and write["문서 정상 종료"] and related.get("추가 확인 정상 종료", True)
    meta = load(folder / "meta.json", {})
    return {"케이스": case, "회차": rnd, "성공": ok, **meta, **use, **write, **extra, **related, "KB 생성(초)": meta.get("kb_seconds", ""),
            **grade(truth[case], [str(f) for f in files or []][:MAX_FILES])}


def write_csv(path: Path, rows: list):
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def tables(cond_dir: Path):
    """runs/ 에 쌓인 모든 실행으로 표를 다시 만든다. 실패한 실행은 평균에서 뺀다."""
    cause = load(cond_dir / "cause.json", {})
    runs = sorted((load(p) for p in (cond_dir / "runs").glob("*.json")), key=lambda r: (r["케이스"], r["회차"]))
    # 놓친 파일로 계산하므로 예전 실행도 분석을 다시 돌리지 않고 채점된다
    lines = load(Path(__file__).with_name("truth_lines.json"))
    core = [core_grade(lines[r["케이스"]], r["놓친 파일"]) for r in runs]
    write_csv(cond_dir / "results.csv", [
        {"케이스": r["케이스"], "회차": r["회차"], "이슈": r.get("issue"), "성공": "O" if r["성공"] else "실패",
         "원인 일치 (Claude 판정)": cause.get(f"{r['케이스']}-r{r['회차']}", {}).get("판정", ""),
         **{k: r[k] for k in ["정답 파일 수", "예측 파일 수", "적중 파일 수", *AVERAGED, "모델", "버전"]}, **c,
         "막힌 도구": " ".join(map(str, r["막힌 도구"])),
         "놓친 파일": " ".join(r["놓친 파일"]), "정답 외 예측": " ".join(r["정답 외 예측"]),
         **{k: r.get(k, "") for k in [*WRITE_USE, *KB_USE]},
         **({k: r.get(k, "") for k in MAP_USE} if any("후보 수" in x for x in runs) else {}),
         **({k: r.get(k, "") for k in RELATED_USE} if any("추가한 파일 수" in x for x in runs) else {})} for r, c in zip(runs, core)])
    summary = []
    for case in sorted({r["케이스"] for r in runs}):
        done = [r for r in runs if r["케이스"] == case and r["성공"]]
        cores = [c for r, c in zip(runs, core) if r["케이스"] == case and r["성공"]]
        if done:
            summary.append({"케이스": case, "성공 횟수": len(done),
                            **{k: round(st.mean(r[k] for r in done), 4) for k in AVERAGED},
                            **{k: round(st.mean(c[k] for c in cores), 4) if cores[0][k] != "" else "" for k in SPLIT},
                            "정답 적중률 최소": min(r["정답 적중률"] for r in done),
                            "정답 적중률 최대": max(r["정답 적중률"] for r in done)})
    if summary:
        # 케이스마다 회차 수가 달라도 같은 비중이 되게 케이스 평균을 다시 평균 낸다
        summary.append({"케이스": "평균", "성공 횟수": sum(s["성공 횟수"] for s in summary),
                        **{k: round(st.mean(s[k] for s in summary), 4) for k in AVERAGED},
                        **{k: round(st.mean(s[k] for s in summary if s[k] != ""), 4) for k in SPLIT},
                        "정답 적중률 최소": "", "정답 적중률 최대": ""})
        write_csv(cond_dir / "summary.csv", summary)
    return runs


def compare(out: Path):
    """조건별 summary.csv 를 케이스마다 나란히 놓는다."""
    conds = {}
    for path in sorted(out.glob("*/summary.csv")):
        with path.open(encoding="utf-8-sig") as f:
            conds[path.parent.name] = {r["케이스"]: r for r in csv.DictReader(f)}
    cases = list(dict.fromkeys(c for rows in conds.values() for c in rows if c != "평균")) + ["평균"]
    write_csv(out / "compare.csv", [
        {"케이스": c, **{f"{k} ({cond})": rows.get(c, {}).get(k, "") for k in COMPARED for cond, rows in conds.items()}}
        for c in cases])


def main():
    results, out = Path(sys.argv[1]), Path(sys.argv[2])
    truth = load(Path(__file__).with_name("truth.json"))
    print("| 조건 | 케이스 | 회차 | 결과 | 정답 적중률 | 예측 적중률 | 상위3 | 토큰 | 비용 | 시간 |\n|" + "---|" * 10)
    conditions = set()
    # 결과가 하나뿐이면 폴더 없이 풀리므로 폴더 이름 대신 meta.json 으로 찾는다
    for meta in sorted(results.rglob("meta.json")):
        folder = meta.parent
        m = RUN_RE.fullmatch(load(meta, {}).get("name") or folder.name)
        if not m:
            continue
        cond, case, rnd = m[1], m[2], int(m[3])
        r = score_run(folder, case, rnd, truth)
        runs = out / cond / "runs"
        runs.mkdir(parents=True, exist_ok=True)
        (runs / f"{case}-r{rnd}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        conditions.add(cond)
        print(f"| {cond} | {case} | {rnd} | {'성공' if r['성공'] else '실패'} | {r['정답 적중률']:.1%} | {r['예측 적중률']:.1%} "
              f"| {r['상위3 적중']} | {r['토큰']:,} | ${r['비용(달러)']:.2f} | {r['시간(초)']:.0f}초 |")
    if not conditions:
        sys.exit("채점할 실행 결과가 없음")
    for cond in conditions:
        tables(out / cond)
    compare(out)


if __name__ == "__main__":
    main()
