#!/usr/bin/env python3
"""이 컴퓨터에 로그인된 Antigravity CLI(agy)로 Gemini 단계만 실행한다. API 키는 쓰지 않는다. 평가 브랜치 전용.

사용법: gemini_local.py gemini <작업 폴더> <케이스=앞선 평가 실행 번호>...   Gemini 의 제안과 검토만 한다
        gemini_local.py all    <작업 폴더> <케이스=앞선 평가 실행 번호>...   끝까지 한다
        gemini_local.py loop   <작업 폴더> <케이스=방안을 정한 실행 번호>...   정한 방안을 최대 3바퀴 개선한다

loop 의 한 바퀴: Gemini 가 남은 한계를 없애는 구현을 냄 -> GitHub 에서 Claude 가 코드로 확인해 반영
낼 것이 없거나, 받아들인 것도 보완해 볼 것(accept_if)도 없으면 멈춘다. 바퀴마다 <작업 폴더>/loop1~3 에 남는다.

all 의 순서: Gemini 제안과 Claude 안 검토 -> GitHub 에서 Claude 의 검토와 초안 -> Gemini 가 초안 확인
-> 지적이 있을 때만 GitHub 에서 확정. 초안은 <작업 폴더>/drafts, 최종 결과는 <작업 폴더>/results 에 모은다.
끝난 단계는 건너뛰므로 중간에 끊기면 같은 명령을 다시 실행한다.
Claude 의 제안은 앞선 실행의 solution-plan.json 을 쓴다.
"""
import base64
import gzip
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO, MODEL, LIMIT, ROUNDS = "kub938/kb-benchmark", "gemini-4-neon-medium", 1500, 3
CLAUDE = os.environ.get("EVAL_CLAUDE_MODEL", "claude-sonnet-5-6")  # GitHub 에서 검토하고 결정할 Claude 모델
CHECK = ROOT / ".github/issue-resolution"
# eval-gemini-duo.yml 의 "준비"와 똑같이 문서를 지운다
CLEAN = r"""
find . \( -name .claude -o -name .mcp.json -o -name CLAUDE.md -o -name CLAUDE.local.md -o -name AGENTS.md \) -prune -exec rm -rf {} +
find . \( -name GEMINI.md -o -name ARCHITECTURE.md -o -name DEVELOPER.md \) -type f -exec rm -f {} +
rm -rf .agents .gitar .github .cursor skills docs openspec eval-issues
find . -maxdepth 1 -name '*.md' ! -name README.md -delete
git init -q . && git config core.hooksPath /dev/null && git config gc.auto 0
printf '/.issue/\n/.claude/\n/.agents/\n' >> .git/info/exclude
git add -A && git -c user.name=eval -c user.email=eval@example.invalid commit -qm base
"""


def sh(script: str, cwd: Path, **env: str) -> None:
    # 만료된 GITHUB_TOKEN 이 있으면 gh 로그인보다 먼저 쓰이므로 뺀다
    clean = {k: v for k, v in os.environ.items() if k != "GITHUB_TOKEN"}
    subprocess.run(["bash", "-euo", "pipefail", "-c", script], cwd=cwd, env=clean | env, check=True)


def prepare(case: str, run: str, work: Path) -> None:
    prev, code = work / "previous", work / "code"
    if not prev.exists():
        sh('gh run download "$RUN" -R "$REPO" -n "eval-$CASE" -D previous', work, RUN=run, REPO=REPO, CASE=case)
    if not (code / ".git").exists():
        shutil.rmtree(code, ignore_errors=True)
        code.mkdir()
        repo = json.loads((prev / "run.json").read_text())["code_repo"]
        sha = json.loads((prev / "meta.json").read_text())["code_sha"]
        sh('curl -sSfL "https://codeload.github.com/$R/tar.gz/$C" | tar xz --strip-components 1', code, R=repo, C=sha)
        sh(CLEAN, code)


def ask(work: Path, skill: str, show: dict, result: str, todo: str) -> dict:
    """skill 을 Gemini 에게 시키고 .issue/<result> 를 돌려준다. show 는 {보일 이름: 원본 경로}."""
    prev, code = work / "previous", work / "code"
    review = prev / "cause-review-2.json"
    files = {f: prev / f for f in ("issue.json", "analysis.md", "manifest.json")} | show
    files["cause-review.json"] = review if review.exists() else prev / "cause-review-1.json"
    for d in (".issue", ".claude", ".agents"):
        shutil.rmtree(code / d, ignore_errors=True)
    (code / ".issue").mkdir()
    (code / ".agents").mkdir()
    shutil.copytree(ROOT / ".claude/skills" / skill, code / ".claude/skills" / skill)
    for name, src in files.items():
        shutil.copy(src, code / ".issue" / name)
    log, out = work / f"guard-{result}l", work / f"gemini-{result}l"
    log.unlink(missing_ok=True)
    hook = {"type": "command", "timeout": 10,
            "command": f"python3 '{ROOT / 'test/gemini_guard.py'}' '{code}' '{log}'"}
    (code / ".agents/hooks.json").write_text(json.dumps({"guard": {"PreToolUse": [{"matcher": ".*", "hooks": [hook]}]}}))
    # 이 실행에만 쓰는 설정이라 사용자의 agy 설정은 바뀌지 않는다
    settings = {"trustedWorkspaces": [str(code)], "permissions": {
        "allow": ["command(grep)", "command(head)", "command(wc)"],  # 실제 명령은 훅이 다시 거른다
        "deny": ["read_url(*)", "search_web(*)", "mcp(*)"]}}
    number = json.loads((prev / "meta.json").read_text())["issue"]
    prompt = (f".claude/skills/{skill}/SKILL.md 를 읽고 그대로 따라 이슈 #{number} 의 {todo} 웹은 쓸 수 없고, "
              "셸은 grep 만(head, wc 로 잇는 것은 가능) 쓸 수 있습니다. 결과 파일은 write_file 로 만드세요.")
    # API 키가 있으면 구독 대신 요금이 나갈 수 있으므로 넘기지 않는다
    env = {k: v for k, v in os.environ.items() if k not in ("GEMINI_API_KEY", "GOOGLE_API_KEY")}
    with open(out, "w") as f, open(work / "agy.err", "w") as e:
        subprocess.run(["agy", "--model", MODEL, "--mode", "accept-edits", "--sandbox", "--settings", json.dumps(settings),
                        "--output-format", "stream-json", "-p", prompt],
                       cwd=code, env=env, stdin=subprocess.DEVNULL, stdout=f, stderr=e, timeout=LIMIT, check=True)
    last = json.loads(out.read_text().splitlines()[-1]).get("result", {})
    if last.get("status") != "SUCCESS" or last.get("denied_actions"):
        sys.exit(f"Gemini 가 중간에 멈춤: {json.dumps(last, ensure_ascii=False)[:500]}")
    if not log.exists():
        sys.exit("훅이 한 번도 실행되지 않아 도구 제한을 확인할 수 없음")
    changed = subprocess.run(["git", "status", "--porcelain"], cwd=code, capture_output=True, text=True).stdout
    if changed:
        sys.exit(f"Gemini 가 코드를 바꿈:\n{changed[:500]}")
    made = code / ".issue" / result
    subprocess.run([sys.executable, str(CHECK / "check_design.py"), str(made)], check=True)
    if result == "solution-plan.json":
        subprocess.run([sys.executable, str(CHECK / "validate_solution_plan.py"), str(code), str(made)], check=True)
    return json.loads(made.read_text())


def propose(base: Path, case: str, number: str) -> None:
    work = base / case
    work.mkdir(parents=True, exist_ok=True)
    prepare(case, number, work)
    for name, *args in (
        ("plan-gemini.json", "issue-solution-planner", {}, "solution-plan.json", "해결 방안을 쓰세요."),
        ("review-claude.json", "issue-solution-reviewer", {"plan-claude.json": work / "previous/solution-plan.json"}, "review-claude.json",
         "해결 방안을 검토하세요. 대상은 .issue/plan-claude.json 이고 결과 파일은 .issue/review-claude.json 입니다."),
    ):
        save(work, name, args)


def check_draft(base: Path, case: str) -> None:
    draft = base / "drafts" / f"eval-{case}"
    show = {"plan-final.json": draft / "solution-plan.json", "duo-decision.json": draft / "r1-duo-decision.json"}
    save(base / case, "review-final.json", [
        "issue-solution-reviewer", show, "review-final.json",
        "최종안을 확인하세요. 대상은 .issue/plan-final.json 이고 결과 파일은 .issue/review-final.json 입니다."])


def save(work: Path, name: str, args: list) -> None:
    if (work / name).exists():
        return
    start = time.time()
    data = ask(work, *args)
    (work / name).write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"{work.name} Gemini {name} {time.time() - start:.0f}초", flush=True)


def each(job, cases: list) -> None:
    """케이스마다 동시에 실행한다. 하나가 실패해도 나머지는 끝까지 한다."""
    def safe(case):
        try:
            job(case)
        except (Exception, SystemExit) as e:
            return f"{case}: {e}"
    with ThreadPoolExecutor(4) as pool:
        failed = [x for x in pool.map(safe, cases) if x]
    if failed:
        sys.exit("실패\n" + "\n".join(failed))


def pack(base: Path, cases: list, files: list) -> str:
    data = {c: {f: json.loads((base / c / f).read_text()) for f in files} for c in cases}
    text = base64.b64encode(gzip.compress(json.dumps(data, ensure_ascii=False).encode(), 9)).decode()
    if len(text) > 60000:  # 워크플로 입력은 모두 합쳐 65,535자까지다
        sys.exit(f"결과가 너무 큼({len(text)}자). 케이스를 나눠 실행해야 함")
    return text


def gh(*args: str) -> str:
    # 만료된 GITHUB_TOKEN 이 있으면 gh 로그인보다 먼저 쓰이므로 뺀다
    env = {k: v for k, v in os.environ.items() if k != "GITHUB_TOKEN"}
    return subprocess.run(["gh", *args, "-R", REPO], env=env, capture_output=True, text=True, check=True).stdout


def remote(base: Path, stage: str, runs: dict, files: list) -> None:
    """GitHub 에서 stage(drafts 또는 results)를 만들어 받는다. 기다리다 끊겼으면 그 실행부터 이어서 기다린다."""
    state = base / f"{stage}-run.json"

    def collect() -> None:
        job = json.loads(state.read_text())
        while (view := json.loads(gh("run", "view", job["run"], "--json", "status,jobs")))["status"] != "completed":
            time.sleep(30)
        good = {j["name"].split(" / ")[-1] for j in view["jobs"] if j["conclusion"] == "success"}
        for c in good & set(job["cases"]):
            folder = base / stage / f"eval-{c}"
            shutil.rmtree(folder, ignore_errors=True)
            gh("run", "download", job["run"], "-n", f"eval-{c}", "-D", str(folder))
            (base / c / f"{stage}-run").write_text(job["run"])
        state.unlink()

    left = lambda: [c for c in runs if not (base / c / f"{stage}-run").exists()]
    if state.exists():
        collect()
    if left():
        out = gh("workflow", "run", "weekly-prompt-improvement.yml", "--ref", "eval/analysis-solution",
                 "-f", f"cases={json.dumps(left())}", "-f", f"analysis_runs={json.dumps({c: runs[c] for c in left()})}",
                 "-f", f"model={CLAUDE}", "-f", f"gemini_results={pack(base, left(), files)}")
        number = out.strip().rsplit("/", 1)[-1]
        if not number.isdigit():
            sys.exit(f"실행 번호를 찾지 못함: {out}")
        state.write_text(json.dumps({"run": number, "cases": left()}))
        print(f"GitHub {stage} 실행 {number}: {' '.join(left())}", flush=True)
        collect()
    if left():
        sys.exit(f"GitHub {stage} 단계가 실패함: {' '.join(left())}. 원인을 고친 뒤 같은 명령으로 이어서 할 수 있음")


def finish(base: Path, runs: dict) -> None:
    cases = list(runs)
    remote(base, "drafts", runs, ["plan-gemini.json", "review-claude.json"])
    each(lambda c: check_draft(base, c), cases)
    again = []
    for c in cases:
        review = json.loads((base / c / "review-final.json").read_text())
        if review["better"] or any(p.get("kind") != "outside" for p in review["problems"]):
            again.append(c)
        elif not (base / "results" / f"eval-{c}").exists():
            shutil.copytree(base / "drafts" / f"eval-{c}", base / "results" / f"eval-{c}")
            shutil.copy(base / c / "review-final.json", base / "results" / f"eval-{c}")
    print(f"확정이 필요한 케이스: {' '.join(again) or '없음'}", flush=True)
    remote(base, "results", {c: (base / c / "drafts-run").read_text() for c in again}, ["review-final.json"])


def improve(base: Path, case: str, number: str, n: int) -> None:
    work = base / case
    work.mkdir(parents=True, exist_ok=True)
    prepare(case, number, work)
    now = work / "previous" if n == 1 else base / f"loop{n - 1}" / f"eval-{case}"
    past = work / f"loop-history-{n}.json"
    subprocess.run([sys.executable, str(CHECK / "loop_history.py"), str(now), str(past)], check=True)
    show = {"plan-final.json": now / "solution-plan.json", "loop-history.json": past,
            "plan-claude.json": now / "plan-claude.json", "plan-gemini.json": now / "plan-gemini.json"}
    save(work, f"improve-{n}.json", [
        "issue-solution-improver", show, f"improve-{n}.json",
        f"해결 방안보다 나은 구현을 찾으세요. 결과 파일은 .issue/improve-{n}.json 입니다."])


def loop(base: Path, runs: dict) -> None:
    runs, active, last = dict(runs), list(runs), {c: base / c / "previous" for c in runs}
    for n in range(1, ROUNDS + 1):
        each(lambda c: improve(base, c, runs[c], n), active)
        go = []
        for c in active:
            if json.loads((base / c / f"improve-{n}.json").read_text())["proposals"]:
                shutil.copy(base / c / f"improve-{n}.json", base / c / "improve.json")
                go.append(c)
            else:
                print(f"{c} {n}바퀴에서 멈춤: 더 나은 구현이 나오지 않음", flush=True)
        remote(base, f"loop{n}", {c: runs[c] for c in go}, ["improve.json"])
        active = []
        for c in go:
            runs[c], last[c] = (base / c / f"loop{n}-run").read_text(), base / f"loop{n}" / f"eval-{c}"
            found = json.loads((last[c] / f"l{n}-duo-loop.json").read_text())["findings"]
            taken, retry = sum(bool(f.get("applied")) for f in found), sum(bool(f.get("accept_if")) for f in found if not f.get("applied"))
            print(f"{c} {n}바퀴: 제안 {len(found)}개 중 {taken}개 반영, 보완해 볼 것 {retry}개", flush=True)
            if taken or retry:
                active.append(c)
    for c, folder in last.items():
        shutil.rmtree(base / "results" / f"eval-{c}", ignore_errors=True)
        shutil.copytree(folder, base / "results" / f"eval-{c}")


if __name__ == "__main__":
    command, folder = sys.argv[1], Path(sys.argv[2]).resolve()
    wanted = dict(x.split("=", 1) for x in sys.argv[3:])
    if command not in ("gemini", "all", "loop") or not wanted:
        sys.exit(__doc__)
    if command == "loop":
        loop(folder, wanted)
    else:
        each(lambda c: propose(folder, c, wanted[c]), list(wanted))
        if command == "all":
            finish(folder, wanted)
    print("끝", flush=True)
