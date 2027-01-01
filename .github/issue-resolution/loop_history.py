#!/usr/bin/env python3
"""지금까지의 결정 기록을 한 파일로 모은다. 평가 브랜치 전용.

사용법: loop_history.py <평가 결과 폴더> <결과 파일>
"""
import json
import sys
from pathlib import Path


def history(folder: Path) -> list:
    out = []
    for name in ("r1-duo-decision.json", "r2-duo-final.json", *(f"l{n}-duo-loop.json" for n in range(1, 10))):
        path = folder / name
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            out.append({"step": name.removesuffix(".json")} | {k: data[k] for k in ("reason", "limits", "findings", "remaining") if k in data})
    return out


if __name__ == "__main__":
    found = history(Path(sys.argv[1]))
    if not found:
        sys.exit("::error::앞선 결정 기록이 없음")
    Path(sys.argv[2]).write_text(json.dumps(found, ensure_ascii=False, indent=2), encoding="utf-8")
