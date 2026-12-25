#!/usr/bin/env python3
"""이슈 테스트와 관련된 기존 테스트를 실행하고 결과를 result.json 과 failure-log.md 로 정리한다.

  select <코드> <test-list.json> <비교할 커밋> <before-fix|after-fix> <selection.json>
      실행할 테스트를 정한다. 필요한 환경을 java=, ui= 로 출력한다 ($GITHUB_OUTPUT 형식)
  run    <코드> <selection.json> <결과 폴더>
      openmetadata-service 는 Maven, openmetadata-ui 는 Jest 로 실행한다

outcome
  passed             이슈 테스트와 관련 테스트가 모두 통과 (원래 실패하던 관련 테스트는 뺀다)
  failed             실패한 테스트가 있거나 이슈 테스트가 실행되지 않음
  compile_error      바꾼 코드 때문에 빌드가 안 됨
  environment_error  내려받기나 도구 문제로 테스트를 시작하지 못함. 코드를 다시 고쳐도 소용없다
"""
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SERVICE = "openmetadata-service"
UI = "openmetadata-ui/src/main/resources/ui"
CORE = "openmetadata-ui-core-components/"
MAX_RELATED = 60  # 관련된 기존 테스트 파일 수. 넘으면 앞에서부터 돌리고 뺀 수를 결과에 적는다
JAVA_TEST = re.compile(r"(^Test\w*|\w*(Test|Tests|TestCase))\.java$")
JEST_TEST = re.compile(r"\.test\.[jt]sx?$")
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def out(*args, cwd) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout


def java_class(path: str) -> str:
    return path.split("src/test/java/", 1)[1][: -len(".java")].replace("/", ".")


def select(root, listing, base, mode, target):
    root = Path(root).resolve()
    tests = json.loads(Path(listing).read_text(encoding="utf-8"))["tests"]
    changed = [p for p in out("git", "diff", "--cached", "--no-renames", "--name-only", "-z", base, cwd=root).split("\0") if p]
    own = {t["path"] for t in tests}
    java = sorted(p for p in own if p.startswith(f"{SERVICE}/src/test/java/"))
    ui = sorted(p for p in own if p.startswith(f"{UI}/src/"))
    related = []
    if mode == "after-fix":
        packages = {str(Path(p).parent).replace("/src/main/", "/src/test/", 1) for p in changed if p.startswith(f"{SERVICE}/src/main/java/")}
        for folder in sorted(packages):
            related += [f"{folder}/{f.name}" for f in sorted((root / folder).glob("*.java")) if JAVA_TEST.search(f.name)]
    related = [p for p in related if p not in own]
    sources = [p[len(UI) + 1:] for p in changed if p.startswith(f"{UI}/src/") and re.search(r"\.[jt]sx?$", p) and (root / p).is_file()]
    data = {"mode": mode, "base": base, "tests": tests, "changed": changed, "java": java, "ui": ui,
            "related_java": related[:MAX_RELATED], "omitted": max(0, len(related) - MAX_RELATED),
            "ui_sources": sources if mode == "after-fix" else []}
    Path(target).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"java={str(bool(java or related)).lower()}")
    print(f"ui={str(bool(ui or data['ui_sources'])).lower()}")


class BuildError(Exception):
    def __init__(self, outcome, log):
        super().__init__(outcome)
        self.outcome, self.log = outcome, log


class Runner:
    def __init__(self, root, selection, target):
        self.root, self.sel, self.target = Path(root).resolve(), selection, Path(target).resolve()
        self.target.mkdir(parents=True, exist_ok=True)

    def sh(self, name, *args, cwd="."):
        """출력을 화면과 파일에 함께 남긴다"""
        log = self.target / f"{name}.log"
        print(f"::group::{name}: {' '.join(args)[:300]}", flush=True)
        with log.open("w", encoding="utf-8") as f:
            p = subprocess.Popen(args, cwd=self.root / cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
            for line in p.stdout:
                sys.stdout.write(line)
                f.write(line)
            code = p.wait()
        print("::endgroup::", flush=True)
        return code, ANSI.sub("", log.read_text(encoding="utf-8"))

    def touched(self, *prefixes) -> bool:
        return any(p.startswith(prefixes) or p.endswith("package.json") for p in self.sel["changed"])

    def java(self, paths, tag) -> list:
        # service 가 쓰는 이 저장소의 다른 모듈을 먼저 설치한다. 어떤 모듈인지는 pom 에서 읽는다
        ns = {"m": "http://maven.apache.org/POM/4.0.0"}
        pom = ET.parse(self.root / SERVICE / "pom.xml").getroot()
        needs = sorted({f":{d.findtext('m:artifactId', None, ns)}" for d in pom.findall("m:dependencies/m:dependency", ns)
                        if d.findtext("m:groupId", None, ns) == "org.open-metadata"})
        maven = ["mvn", "-B", "-ntp", "-Dspotless.check.skip=true"]
        code, log = self.sh(f"{tag}-java-dependencies", *maven, "install", "-DskipTests", "-pl", ",".join(needs), "-am")
        if code:
            broken = "COMPILATION ERROR" in log or self.touched("openmetadata-spec/", "common/", "openmetadata-shaded-deps/", "pom.xml")
            raise BuildError("compile_error" if broken else "environment_error", log)
        reports = self.root / SERVICE / "target/surefire-reports"
        shutil.rmtree(reports, ignore_errors=True)
        code, log = self.sh(f"{tag}-java-tests", *maven, "test", "-pl", SERVICE, f"-Dtest={','.join(map(java_class, paths))}",
                            "-Dsurefire.failIfNoSpecifiedTests=false", "-Dmaven.test.failure.ignore=true")
        if code:
            raise BuildError("compile_error" if "COMPILATION ERROR" in log else "environment_error", log)
        cases = []
        by_class = {java_class(p): p for p in paths}
        for report in sorted(reports.glob("TEST-*.xml")):
            for case in ET.parse(report).getroot().iter("testcase"):
                name = case.get("classname", "").split("$")[0]
                if name in by_class:
                    cases.append(self.case(case, by_class[name]))
        return cases

    def install_ui(self, tag):
        # Yarn 은 저장소에 든 것을 쓴다 (.yarnrc.yml 의 yarnPath)
        code, log = self.sh(f"{tag}-ui-install", "yarn", "install", "--immutable", cwd=UI)
        if code:
            raise BuildError("compile_error" if self.touched(CORE, "openmetadata-spec/", ".yarnrc.yml") else "environment_error", log)

    def ui(self, paths, tag) -> list:
        report = self.root / "openmetadata-ui/target/test-reports/jest-junit.xml"
        report.unlink(missing_ok=True)
        names = [p[len(UI) + 1:] for p in paths]
        code, log = self.sh(f"{tag}-ui-tests", "yarn", "jest", "--ci", "--runTestsByPath", *names, cwd=UI)
        if not report.is_file():
            raise BuildError("environment_error", log)
        cases, ran = [], set()
        for suite in ET.parse(report).getroot().iter("testsuite"):
            path = next((p for p, n in zip(paths, names) if suite.get("name", "").endswith(n)), None)
            for case in suite.iter("testcase") if path else ():
                ran.add(path)
                cases.append(self.case(case, path))
        for path in paths:
            if path not in ran:  # import 오류처럼 파일을 시작하지 못한 경우
                name = os.path.basename(path)
                near = log[max(0, log.find(name) - 200):][:3000] if name in log else log[-3000:]
                cases.append({"path": path, "name": "(파일 실행)", "status": "error", "type": "", "message": near})
        return cases

    @staticmethod
    def case(node, path) -> dict:
        status, detail = "passed", None
        for tag, value in (("skipped", "skipped"), ("failure", "failed"), ("error", "error")):
            if (found := node.find(tag)) is not None:
                status, detail = value, found
        message = "" if detail is None else ANSI.sub("", f"{detail.get('message') or ''}\n{detail.text or ''}").strip()
        return {"path": path, "name": node.get("name", ""), "status": status, "type": "" if detail is None else detail.get("type") or "", "message": message[:3000]}

    def related_ui(self) -> list:
        if not self.sel["ui_sources"]:
            return []
        done = subprocess.run(["yarn", "jest", "--ci", "--listTests", "--findRelatedTests", *self.sel["ui_sources"]],
                              cwd=self.root / UI, capture_output=True, text=True)
        found = sorted({line[line.index(f"/{UI}/") + 1:] for line in done.stdout.splitlines() if f"/{UI}/" in line and JEST_TEST.search(line)} - set(self.sel["ui"]))
        room = max(0, MAX_RELATED - len(self.sel["related_java"]))
        self.sel["omitted"] += max(0, len(found) - room)
        # 바꾼 파일과 같은 폴더의 테스트를 먼저 돌린다
        folders = {str(Path(UI, p).parent) for p in self.sel["ui_sources"]}
        return sorted(found, key=lambda p: (str(Path(p).parent) not in folders, p))[:room]

    def run_all(self) -> dict:
        s, own, related, ui_related = self.sel, [], [], []
        if s["java"] or s["related_java"]:
            cases = self.java([*s["java"], *s["related_java"]], "after")
            own += [c for c in cases if c["path"] in s["java"]]
            related += [c for c in cases if c["path"] not in s["java"]]
        if s["ui"] or s["ui_sources"]:
            self.install_ui("after")
            ui_related = self.related_ui()
            if s["ui"] or ui_related:
                cases = self.ui([*s["ui"], *ui_related], "after")
                own += [c for c in cases if c["path"] in s["ui"]]
                related += [c for c in cases if c["path"] not in s["ui"]]
        tests = [self.match(t, name, own) for t in s["tests"] for name in t["names"]]
        broken = [c for c in related if c["status"] in ("failed", "error")]
        known = self.failing_before(broken) if broken else set()
        # 이슈 테스트 파일에 원래 있던 테스트도 깨지면 안 된다. 수정 전 실패는 이름을 적은 테스트에서만 기대한다
        listed = {(t["path"], c["name"]) for t in tests for c in t["cases"]}
        beside = [c for c in own if c["status"] in ("failed", "error") and (c["path"], c["name"]) not in listed]
        new = [c for c in broken if (c["path"], c["name"]) not in known]
        ok = all(t["status"] == "passed" for t in tests) and not new and not beside
        return {"outcome": "passed" if ok else "failed", "tests": tests, "other_failures_in_test_files": beside,
                "related": {"files": sorted({c["path"] for c in related}), "count": len(related), "omitted_files": s["omitted"],
                            "new_failures": new, "known_failures": [c for c in broken if c not in new]}}

    @staticmethod
    def match(test, name, cases) -> dict:
        """목록에 적은 이름과 같은 테스트를 찾는다. 매개변수 테스트는 이름 뒤에 (…), […] 가 붙는다"""
        found = [c for c in cases if c["path"] == test["path"] and (c["name"] == name or re.match(re.escape(name) + r"[(\[{]", c["name"]))]
        order = ["error", "failed", "skipped", "passed"]
        worst = min(found, key=lambda c: order.index(c["status"])) if found else None
        return {"path": test["path"], "name": name, "before_fix": test["before_fix"], "criteria": test["criteria"], "description": test["description"],
                "status": worst["status"] if worst else "not_run", "type": worst["type"] if worst else "",
                "message": worst["message"] if worst else "이 이름의 테스트가 실행되지 않음. 파일에서 실행된 테스트: "
                + (", ".join(sorted({c["name"] for c in cases if c["path"] == test["path"]})[:20]) or "없음"),
                "cases": [{"name": c["name"], "status": c["status"]} for c in found]}

    def failing_before(self, broken) -> set:
        """실패한 관련 테스트만 수정 전 코드에서 다시 돌려, 원래 실패하던 것을 찾는다"""
        tree = out("git", "write-tree", cwd=self.root).strip()
        paths = sorted({c["path"] for c in broken})
        java = [p for p in paths if p.startswith(f"{SERVICE}/")]
        ui = [p for p in paths if p.startswith(f"{UI}/")]
        cases = []
        try:
            out("git", "read-tree", "-q", "--reset", "-u", self.sel["base"], cwd=self.root)
            if java:
                shutil.rmtree(self.root / SERVICE / "target/classes", ignore_errors=True)
                cases += self.java(java, "before")
            if ui:
                if self.touched(CORE, "openmetadata-spec/"):
                    self.install_ui("before")
                cases += self.ui(ui, "before")
        except BuildError as e:
            print(f"::warning::수정 전 코드와 비교하지 못함 ({e.outcome}). 실패한 관련 테스트를 모두 새 실패로 본다")
            return set()
        finally:
            out("git", "read-tree", "-q", "--reset", "-u", tree, cwd=self.root)
        return {(c["path"], c["name"]) for c in cases if c["status"] in ("failed", "error")}


def failure_log(result) -> str:
    """다음 시도의 Claude 와 사람이 함께 읽는 실패 요약"""
    lines = [f"# 테스트 결과: {result['outcome']}", ""]
    if result.get("build_log"):
        lines += ["## 빌드 로그", "```", result["build_log"], "```", ""]
    groups = [("이슈 테스트", [t for t in result.get("tests", []) if t["status"] != "passed"]),
              ("이슈 테스트 파일에 원래 있던 테스트", result.get("other_failures_in_test_files", [])),
              ("수정 뒤 새로 실패한 기존 테스트", result.get("related", {}).get("new_failures", []))]
    for title, cases in groups:
        if cases:
            lines += [f"## {title}", ""]
        for c in cases[:15]:
            lines += [f"### {c['path']} › {c['name']} ({c['status']})", "```", c["message"][:2500], "```", ""]
        if len(cases) > 15:
            lines += [f"그 밖에 {len(cases) - 15}개", ""]
    return "\n".join(lines)


def run(root, selection, target):
    sel = json.loads(Path(selection).read_text(encoding="utf-8"))
    runner = Runner(root, sel, target)
    try:
        result = runner.run_all()
    except BuildError as e:
        errors = [line for line in e.log.splitlines() if re.search(r"ERROR|error TS|YN\d{4}.*(fail|error)", line)]
        result = {"outcome": e.outcome, "tests": [], "build_log": ("\n".join(errors[:60]) or e.log[-6000:])[:8000]}
    result = {"mode": sel["mode"], **result}
    (runner.target / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (runner.target / "failure-log.md").write_text(failure_log(result), encoding="utf-8")
    print(f"결과: {result['outcome']}")


if __name__ == "__main__":
    {"select": select, "run": run}[sys.argv[1]](*sys.argv[2:])
