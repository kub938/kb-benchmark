#!/usr/bin/env bash
# 원인 검증 결과(.issue/cause-review.json)의 형식을 확인하고 판정을 출력한다. 분석한 코드 폴더에서 실행한다.
# 설명되지 않은 증상이 있으면 confirmed 라고 적었어도 확인되지 않은 것으로 본다.
set -euo pipefail
F=.issue/cause-review.json
if ! jq -e '(.verdict | IN("confirmed", "incomplete", "wrong")) and ([.symptoms, .wrong_claims, .leads, .causes] | all(type == "array")) and (.symptoms | length > 0)' "$F" > /dev/null; then
  echo "::error::$F 형식 오류"; exit 1
fi
jq -r 'if .verdict == "confirmed" and any(.symptoms[]; .explained_by == null) then "incomplete" else .verdict end | "verdict=\(.)"' "$F" | tee -a "$GITHUB_OUTPUT"
