#!/usr/bin/env bash
# 무료 도구 codebase-memory-mcp 로 현재 폴더의 Java 호출을 찾아 파일로 남긴다.
# 사용법: code_calls.sh <module_map.py> <결과 파일>
set -euo pipefail
SCRIPT="$1"; OUT="$2"
W="$RUNNER_TEMP/code-calls"; rm -rf "$W"; mkdir -p "$W/bin" "$W/home" "$W/cache"
curl -fsSL --retry 3 -o "$W/tool.tgz" https://github.com/DeusData/codebase-memory-mcp/releases/download/v0.13.0/codebase-memory-mcp-linux-amd64-portable.tar.gz
echo "1d5faa15a19db9237fc5ccba5820f9c8c097b9e5001e28e99df7af98614c7681  $W/tool.tgz" | sha256sum -c -
tar -xzf "$W/tool.tgz" -C "$W/bin"
# 토큰이 든 환경 변수를 넘기지 않고 따로 만든 폴더만 쓰게 한다
env -i PATH=/usr/bin:/bin HOME="$W/home" CBM_CACHE_DIR="$W/cache" CBM_ALLOWED_ROOT="$PWD" CBM_MEM_BUDGET_MB=8000 CBM_WORKERS=4 \
  "$W/bin/codebase-memory-mcp" cli --quiet index_repository --repo-path "$PWD" --name code --mode moderate --doc-candidates false | tail -c 600
python3 "$SCRIPT" calls "$W/cache/code.db" "$OUT"
rm -rf "$W"
