#!/usr/bin/env python3
"""이슈 해결 워크플로의 결과를 독립 테스트로 채점한다. 평가용 브랜치에서만 쓴다.

  matrix <코드 저장소> <출력 파일>        이슈마다 돌릴 코드 상태를 정한다
  run    <코드> <이슈 번호> <상태> <결과 폴더>

상태
  before       수정 전. 독립 테스트가 실패해야 한다
  reference    수정 전 + 기준 수정. 독립 테스트가 통과해야 한다
  fix          워크플로의 수정. 통과하면 해결
  hunk-N       워크플로의 수정에서 N번째 바뀐 부분만 되돌림
  variant-N    워크플로의 수정을 일부만 망가뜨림 (variants.json). 계획에 없던 추가 검사라 따로 집계한다
  file-N       워크플로의 수정에서 N번째 파일만 되돌림 (바뀐 부분이 둘 이상인 파일)
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / ".github/issue-resolution"))
from run_issue_tests import SERVICE, UI, BuildError, Runner  # noqa: E402

ISSUES = json.loads((HERE / "issues.json").read_text(encoding="utf-8"))
VARIANTS = json.loads((HERE / "variants.json").read_text(encoding="utf-8"))
ONLY = json.loads((HERE / "states.json").read_text(encoding="utf-8"))  # 이번에 돌릴 상태
TEST = re.compile(r"\.md$|/src/test/|\.test\.[jt]sx?$|/__mocks__/|/mocks/")


def git(root, *args, data=None) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True, input=data).stdout


def pieces(root, issue) -> dict:
    """워크플로가 고친 코드를 바뀐 부분과 파일로 나눈다. 테스트는 뺀다"""
    base, fix = f"origin/issue/{issue}/before-fix", f"origin/issue/{issue}/fix"
    files = [p for p in git(root, "diff", "--no-renames", "--name-only", base, fix).splitlines() if not TEST.search(p) and "/locale/" not in p]  # 번역 문구는 되돌려도 버그가 살아나지 않는다
    found, n = {}, 0
    for i, path in enumerate(files, 1):
        patch = git(root, "diff", "--no-renames", base, fix, "--", path)
        head, *hunks = re.split(r"(?m)^(?=@@ )", patch)
        for hunk in hunks:
            n += 1
            found[f"hunk-{n}"] = {"path": path, "patch": head + hunk}
        if len(hunks) > 1:
            found[f"file-{i}"] = {"path": path, "patch": patch}
    return found


def matrix(root, target):
    rows = []
    for upstream, issue in ISSUES.items():
        kind = "ui" if any(UI in str(p) for p in (HERE / upstream).rglob("*.test.tsx")) or any(UI in str(p) for p in (HERE / upstream).rglob("*.test.ts")) else "java"
        has_fix = subprocess.run(["git", "rev-parse", "-q", "--verify", f"origin/issue/{issue}/fix"], cwd=root, capture_output=True).returncode == 0
        states = ["before", "reference"] + (["fix", *pieces(root, issue), *(f"variant-{i}" for i, _ in enumerate(VARIANTS.get(str(issue), []), 1))] if has_fix else [])
        rows += [{"issue": issue, "state": s, "kind": kind} for s in states if re.sub(r"-\d+$", "", s) in ONLY.get(str(issue), [])]
    with open(target, "a", encoding="utf-8") as f:
        f.write(f"matrix={json.dumps({'include': rows})}\n")
    print(json.dumps(rows, indent=1))


def run(root, issue, state, target):
    root, target = Path(root).resolve(), Path(target).resolve()
    upstream = next(k for k, v in ISSUES.items() if str(v) == str(issue))
    data = HERE / upstream
    base, fix = f"origin/issue/{issue}/before-fix", f"origin/issue/{issue}/fix"
    reverted = None
    if state in ("before", "reference"):
        git(root, "checkout", "-q", "--detach", base)
        if state == "reference":
            git(root, "apply", str(data / "reference-fix.patch"))
    else:
        git(root, "checkout", "-q", "--detach", fix)
        if state.startswith("variant-"):
            reverted = VARIANTS[str(issue)][int(state.split("-")[1]) - 1]
            file = root / reverted["path"]
            file.write_text(file.read_text(encoding="utf-8").replace(reverted["old"], reverted["new"]), encoding="utf-8")
        elif state != "fix":
            reverted = pieces(root, issue)[state]
            git(root, "apply", "-R", "--recount", data=reverted["patch"])
    runner = Runner(root, {"changed": [reverted["path"]] if reverted else []}, target)
    result = {"issue": issue, "upstream": upstream, "state": state, "reverted": reverted}

    # 1. 워크플로가 남긴 테스트. 되돌린 버그를 잡는지 본다
    if state not in ("before", "reference"):
        listing = json.loads((target.parent / "state/test-list.json").read_text(encoding="utf-8"))["tests"]
        result["workflow"] = measure(runner, sorted({t["path"] for t in listing}), "workflow")
        result["workflow"]["listed"] = [{"path": t["path"], "names": t["names"]} for t in listing]

    # 2. 독립 테스트. 같은 이름의 파일은 바꿔 넣는다
    paths = []
    for kind in ("written", "upstream"):
        for file in sorted((data / kind).rglob("*")):
            if file.is_file():
                path = str(file.relative_to(data / kind))
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(file, root / path)
                paths.append(path)
    result["independent"] = measure(runner, paths, "independent")
    result["upstream_names"] = json.loads((data / "upstream-names.json").read_text(encoding="utf-8"))
    (target / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for key in ("workflow", "independent"):
        if key in result:
            bad = [c["name"] for c in result[key]["cases"] if c["status"] != "passed"]
            print(key, result[key]["outcome"], len(result[key]["cases"]), "실패:", bad)


def measure(runner, paths, tag) -> dict:
    try:
        cases = []
        java = [p for p in paths if p.startswith(f"{SERVICE}/")]
        ui = [p for p in paths if p.startswith(f"{UI}/")]
        if java:
            cases += runner.java(java, tag)
        if ui:
            runner.install_ui(tag)
            cases += runner.ui(ui, tag)
    except BuildError as e:
        errors = [line for line in e.log.splitlines() if "ERROR" in line or "error TS" in line]
        return {"outcome": e.outcome, "cases": [], "log": "\n".join(errors[:40]) or e.log[-3000:]}
    ok = cases and all(c["status"] == "passed" for c in cases)
    return {"outcome": "passed" if ok else "failed", "cases": cases}


if __name__ == "__main__":
    {"matrix": matrix, "run": run}[sys.argv[1]](*sys.argv[2:])
