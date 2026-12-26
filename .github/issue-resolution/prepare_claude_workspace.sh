#!/usr/bin/env bash
# 분석할 코드 폴더에서 Claude 가 일할 준비를 한다. 이 저장소를 .tool 에 받아 둔 상태에서 실행한다.
#  - 스크립트를 코드 폴더 밖($TOOL)으로 복사해, Claude 가 고친 파일이 다음 단계에서 실행되지 않게 한다
#  - 스킬과 이슈 상태(.issue/)를 넣고, 변경 내용(patch)에 섞이지 않게 git 에서 뺀다
# 사용법: TOOL=<폴더> prepare_claude_workspace.sh <이슈번호> <스킬 이름>
set -euo pipefail
ISSUE="$1"; SKILL="$2"
mkdir -p "$TOOL"
cp -R .tool/.github/issue-resolution .tool/.github/doc-feedback "$TOOL/"
# 받은 코드에 든 훅, MCP, 지시문이 이 저장소의 권한으로 실행되지 않게 지운다
find . \( -path ./.git -o -path ./.tool \) -prune -o \( -name .claude -o -name .mcp.json -o -name CLAUDE.md -o -name CLAUDE.local.md -o -name AGENTS.md \) -prune -exec rm -rf {} +
mkdir -p .claude/skills .issue
cp -R ".tool/.claude/skills/$SKILL" .claude/skills/
# 부정 의견에서 뽑아 사용자가 승인한 개선안. 있을 때만 읽는다
IMPROVEMENTS=".tool/.github/prompt-improvements/$SKILL.md"
printf '/.tool/\n/.issue/\n/.claude/\n' >> .git/info/exclude
bash "$TOOL/issue-resolution/issue_state.sh" load "$ISSUE" .issue
rm -f .issue/improvements.md
if [ -s "$IMPROVEMENTS" ]; then cp "$IMPROVEMENTS" .issue/improvements.md; fi
if [ ! -s .issue/analysis.md ]; then echo "::error::이슈 #$ISSUE 의 분석 결과가 없음. 분석부터 실행해야 함"; exit 1; fi
