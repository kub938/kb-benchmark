#!/usr/bin/env bash
# Claude 작업 하나의 비용과 시간을 실행 요약에 적는다. 기록이 없어도 다음 단계를 막지 않는다.
# 사용법: record_cost.sh <작업 이름> <실행 기록 JSON>
set -euo pipefail
NAME="$1"; TRANSCRIPT="${2:-}"
if [ ! -s "$TRANSCRIPT" ]; then echo "::warning::$NAME 의 실행 기록이 없어 비용을 적지 못함"; exit 0; fi
{
  printf '| Claude 작업 | 비용 | 시간 |\n|---|---|---|\n'
  jq -r --arg name "$NAME" '[.[] | select(.type == "result")] | last | "| \($name) | $\(.total_cost_usd // 0 | . * 100 | round / 100) | \((.duration_ms // 0) / 1000 | round)초 |"' "$TRANSCRIPT"
  echo
} >> "$GITHUB_STEP_SUMMARY" || echo "::warning::$NAME 의 비용을 읽지 못함"
