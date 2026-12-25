#!/usr/bin/env bash
# 문서 두 개의 링크와 요약을 이슈 댓글 하나로 단다. 이미 단 댓글이 있으면 그 댓글을 고친다.
# 댓글 번호를 state.json 에 적으므로 상태를 저장하기 전에 실행한다. GH_TOKEN 과 GH_REPO 가 필요하다.
# 사용법: update_issue_comment.sh <이슈번호> <상태 폴더>
set -euo pipefail
ISSUE="$1"; STATE="$2"
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
python3 "$HERE/write_issue_comment.py" "$STATE" "$W/comment.md"
ID="$(jq -r '.comment_id // empty' "$STATE/state.json")"
if [ -n "$ID" ] && gh api --silent -X PATCH "repos/$GH_REPO/issues/comments/$ID" -F "body=@$W/comment.md"; then exit 0; fi
ID="$(gh api -X POST "repos/$GH_REPO/issues/$ISSUE/comments" -F "body=@$W/comment.md" --jq .id)"
jq --argjson id "$ID" '.comment_id = $id' "$STATE/state.json" > "$W/state.json"
cp "$W/state.json" "$STATE/state.json"
