#!/usr/bin/env bash
# Gemini 단계 하나를 실행한다. TOOL, STORE, RESULT, ISSUE_NUMBER 는 워크플로가 정한다.
set -euo pipefail
ACTION=$(cd "$(dirname "$0")" && pwd)
LOG="$RESULT/gemini-$NAME.jsonl"

# 다른 단계의 결과가 섞여 보이지 않게 작업 폴더를 매번 새로 채운다
rm -rf .issue .claude
mkdir -p .issue .claude/skills
cp -R "$TOOL/skills/$SKILL" .claude/skills/
for f in issue.json analysis.md manifest.json cause-review.json $SHOW; do cp "$STORE/$f" .issue/; done

# 시스템 설정은 root 소유가 아니면 무시되므로, 단계마다 새로 만드는 홈 폴더의 사용자 설정으로 넣는다
export GEMINI_CLI_HOME="$RUNNER_TEMP/gemini-home" GEMINI_CLI_TRUST_WORKSPACE=true
rm -rf "$GEMINI_CLI_HOME"
mkdir -p "$GEMINI_CLI_HOME/.gemini"
cp "$ACTION/settings.json" "$GEMINI_CLI_HOME/.gemini/"
code=0
timeout 1800 gemini --model gemini-4-neon --approval-mode default --extensions none \
  --admin-policy "$ACTION/policy.toml" --output-format stream-json \
  --prompt ".claude/skills/$SKILL/SKILL.md 를 읽고 그대로 따라 이슈 #$ISSUE_NUMBER 의 $TODO 셸과 웹은 쓸 수 없습니다. 결과 파일은 write_file 로 만드세요." \
  < /dev/null > "$LOG" 2> "$RUNNER_TEMP/gemini.err" || code=$?
unset GEMINI_API_KEY
if [ "$code" != 0 ] || [ "$(tail -n 1 "$LOG" | jq -r '.status? // empty')" != success ]; then
  tail -n 20 "$RUNNER_TEMP/gemini.err"
  echo "::error::$NAME 단계의 Gemini 가 끝나지 못함 (종료 코드 $code)"; exit 1
fi
tail -n 1 "$LOG" | jq -c .stats

if ! git diff --quiet; then echo "::warning::$NAME 단계가 코드를 고쳐 되돌림"; git checkout -- .; fi
git clean -fdq
for f in $OUT; do
  cp ".issue/$f" "$STORE/$f" || { echo "::error::$NAME 단계가 $f 를 만들지 못함"; exit 1; }
  cp "$STORE/$f" "$RESULT/$NAME-$f"
  python3 "$TOOL/issue-resolution/check_design.py" "$STORE/$f"
done
