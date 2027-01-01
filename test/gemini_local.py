#!/usr/bin/env python3
"""이 컴퓨터에 로그인된 Antigravity CLI(agy)로 Gemini 단계만 실행한다. API 키는 쓰지 않는다. 평가 브랜치 전용.

사용법:
  gemini_local.py run <케이스> <앞선 평가 실행 번호> <작업 폴더>   Gemini 가 해결 방안을 내고 Claude 의 방안을 검토한다
  gemini_local.py pack <작업 폴더> <케이스>...                     결과를 워크플로 입력 gemini_results 로 묶어 출력한다

Claude 의 방안은 앞선 실행의 solution-plan.json 을 쓴다. 나머지 단계는 eval-gemini-duo.yml 이 GitHub 에서 한다.
"""
import base64
import gzip
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO, MODEL, LIMIT = "kub938/kb-benchmark", "gemini-4-neon-medium", 1500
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


def run(case: str, number: str, work: Path) -> None:
    work.mkdir(parents=True, exist_ok=True)
    prepare(case, number, work)
    start = time.time()
    plan = ask(work, "issue-solution-planner", {}, "solution-plan.json", "해결 방안을 쓰세요.")
    (work / "plan-gemini.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2))
    review = ask(work, "issue-solution-reviewer", {"plan-claude.json": work / "previous/solution-plan.json"},
                 "review-claude.json", "해결 방안을 검토하세요. 대상은 .issue/plan-claude.json 이고 "
                 "결과 파일은 .issue/review-claude.json 입니다.")
    (work / "review-claude.json").write_text(json.dumps(review, ensure_ascii=False, indent=2))
    print(f"{case} 완료 {time.time() - start:.0f}초")


def pack(base: Path, cases: list) -> None:
    data = {c: {f: json.loads((base / c / f).read_text()) for f in ("plan-gemini.json", "review-claude.json")} for c in cases}
    text = base64.b64encode(gzip.compress(json.dumps(data, ensure_ascii=False).encode(), 9)).decode()
    if len(text) > 60000:  # 워크플로 입력은 모두 합쳐 65,535자까지다
        sys.exit(f"결과가 너무 큼({len(text)}자). 케이스를 나눠 보내야 함")
    print(text)


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2], sys.argv[3], Path(sys.argv[4]).resolve() / sys.argv[2])
    else:
        pack(Path(sys.argv[2]).resolve(), sys.argv[3:])
