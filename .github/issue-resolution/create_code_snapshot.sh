#!/usr/bin/env bash
# 분석한 코드를 issue/<이슈번호>/before-fix 브랜치로 올린다. PR 은 이 브랜치를 기준으로 만든다.
# 분석한 코드를 받은 폴더에서 실행한다. 같은 코드로 만든 브랜치가 이미 있으면 그대로 쓴다. GH_TOKEN 이 필요하다.
# 사용법: create_code_snapshot.sh <이슈번호>
set -euo pipefail
ISSUE="$1"; SHA="$(git rev-parse HEAD)"
URL="https://github.com/${GITHUB_REPOSITORY}.git"
BASE="issue/$ISSUE/before-fix"; TITLE="chore: 이슈 #$ISSUE 를 분석한 코드 ($SHA)"
gh auth setup-git
if git fetch -q --depth 1 "$URL" "$BASE" 2>/dev/null && [ "$(git log -1 --format=%s FETCH_HEAD)" = "$TITLE" ]; then
  echo "이미 같은 코드의 브랜치가 있음"; exit 0
fi
# 기준 코드가 바뀌므로 이전 코드로 만든 PR 은 닫는다
for pr in $(gh pr list --head "issue/$ISSUE/fix" --state open --json number --jq '.[].number'); do
  gh pr close "$pr" --comment "이슈를 다시 분석해 기준 코드가 바뀌었습니다. 이 PR은 닫고, 새로 승인하면 PR을 다시 만듭니다."
done
git checkout -q --orphan snapshot
# .github 는 워크플로 권한이 없어 올릴 수 없고, 나머지는 Claude 실행에 영향을 주는 설정이라 뺀다
rm -rf .github
find . -path ./.git -prune -o \( -name .claude -o -name .mcp.json -o -name CLAUDE.md -o -name CLAUDE.local.md -o -name AGENTS.md \) -prune -exec rm -rf {} +
git add -A
git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -q -m "$TITLE"
# 테스트를 통과하지 않은 커밋은 이 브랜치에 올릴 수 없고 새로 만드는 것만 된다. 그래서 지우고 다시 만든다
if [ -n "$(git ls-remote --heads "$URL" "refs/heads/$BASE")" ]; then git push -q "$URL" --delete "refs/heads/$BASE"; fi
git push -q "$URL" "HEAD:refs/heads/$BASE"
