"""설정 읽기와 데이터 저장소(Google Apps Script) 전송.
표준 라이브러리만 사용 (pip 설치 불필요)."""
import json
import os
import urllib.request
from pathlib import Path

CONFIG_PATH = Path(__file__).with_name("config.json")


def load_config() -> dict:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    # 시크릿에 넣었다면 그쪽이 우선
    cfg["sink_url"] = os.environ.get("CODEBASE_MAP_SINK_URL") or cfg["sink_url"]
    return cfg


def sink_post(cfg: dict, payload: dict) -> dict:
    data = json.dumps({**payload, "token": os.environ["CODEBASE_MAP_TOKEN"]}).encode()
    req = urllib.request.Request(cfg["sink_url"], data=data, method="POST",
                                 headers={"Content-Type": "application/json"})
    # Apps Script는 POST 후 302 리다이렉트로 응답 -> urllib가 GET으로 따라가며 결과를 받음
    with urllib.request.urlopen(req, timeout=30) as res:
        raw = res.read().decode()
    return json.loads(raw) if raw else {}
