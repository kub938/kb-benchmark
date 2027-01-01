#!/usr/bin/env python3
"""agy(Gemini) PreToolUse 훅. 작업 폴더 안의 읽기, 검색(grep), .issue 쓰기만 허용한다.

사용법: gemini_guard.py <작업 폴더> <기록 파일>   읽지 못한 요청은 거절한다
"""
import json
import os
import re
import shlex
import sys

READ = {"read_file", "list_dir", "find_by_name", "grep_search"}
WRITE = {"write_file", "edit_file", "multi_replace_file_content"}


def inside(path: str, base: str, root: str) -> bool:
    real = os.path.realpath(os.path.join(root, path))
    return real == base or real.startswith(base + os.sep)


def command_problem(cmd: str, root: str) -> str:
    """grep 과 head, wc 를 파이프로 이은 명령만 통과시킨다."""
    if "`" in cmd or "$(" in cmd or "${" in cmd or "\n" in cmd:
        return "허용하지 않은 셸 문법"
    lex = shlex.shlex(cmd, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ""
    parts = [[]]
    for token in lex:
        if token == "|":
            parts.append([])
        elif token and set(token) <= set("();<>|&"):
            return "허용하지 않은 셸 문법"
        else:
            parts[-1].append(token)
    for i, argv in enumerate(parts):
        if not argv or argv[0] not in ({"grep"} if i == 0 else {"grep", "head", "wc"}):
            return "grep 만 쓸 수 있음"
        for a in argv[1:]:
            value = a.split("=", 1)[1] if a.startswith("--") and "=" in a else a
            if value.startswith("~") or "$HOME" in value or "$PWD" in value:
                return "작업 폴더 밖"
            if a.startswith("--file") or (a.startswith("-") and not a.startswith("--") and "f" in a[1:]):
                return "파일에서 패턴을 읽는 옵션은 쓸 수 없음"
            # 검색어도 "/" 로 시작할 수 있으므로 실제로 있는 경로만 막는다. 셸이 펼칠 * 앞까지 본다
            fixed = re.split(r"[*?\[{]", value)[0]
            if fixed != value:
                fixed = fixed[:fixed.rfind("/") + 1]
            if fixed and os.path.lexists(os.path.join(root, fixed)) and not inside(fixed, root, root):
                return "작업 폴더 밖"
    return ""


def problem(call: dict, root: str) -> str:
    name, args = call["name"], call.get("args") or {}
    if name == "finish":
        return ""
    if name == "run_command":
        cwd = args.get("Cwd") or args.get("cwd") or root
        return command_problem(args["CommandLine"], root) if inside(cwd, root, root) else "작업 폴더 밖"
    if name not in READ | WRITE:
        return "허용하지 않은 도구"
    paths = [v for k, v in args.items() if isinstance(v, str) and ("path" in k.lower() or "directory" in k.lower())]
    if name in READ:
        return "" if all(inside(p, root, root) for p in paths) else "작업 폴더 밖"
    return "" if paths and all(inside(p, root + "/.issue", root) for p in paths) else ".issue 밖에 쓰기"


if __name__ == "__main__":
    root, log, call = os.path.realpath(sys.argv[1]), sys.argv[2], {}
    try:
        call = json.load(sys.stdin)["toolCall"]
        why = problem(call, root)
    except Exception as e:  # 훅이 실패하면 agy 는 허용하므로 반드시 거절을 출력한다
        why = f"요청을 읽지 못함: {e}"
    with open(log, "a", encoding="utf-8") as f:
        args = {k: str(v)[:300] for k, v in (call.get("args") or {}).items()}
        f.write(json.dumps({"tool": call.get("name"), "args": args, "deny": why}, ensure_ascii=False) + "\n")
    print(json.dumps({"decision": "deny", "reason": why} if why else {"decision": "allow"}))
