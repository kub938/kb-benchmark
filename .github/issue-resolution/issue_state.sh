#!/usr/bin/env bash
# 이슈마다 진행 상태를 문서 브랜치의 state/<이슈번호>/ 에서 읽고 쓴다. 단계 사이에 며칠이 지나도 이어서 할 수 있다.
# 사용법: issue_state.sh load <이슈번호> <폴더>
#         issue_state.sh save <이슈번호> <폴더> <커밋 메시지> [<올릴 HTML> <문서 브랜치 안의 경로>]
#   save 는 폴더의 파일을 덮어쓴다. REPLACE=1 이면 이전 상태를 모두 지우고 쓴다. GH_TOKEN 이 필요하다.
set -euo pipefail
CMD="$1"; ISSUE="$2"; DIR="$3"
if ! [[ "$ISSUE" =~ ^[0-9]+$ ]]; then echo "::error::이슈 번호가 아님: $ISSUE"; exit 1; fi
HERE="$(cd "$(dirname "$0")" && pwd)"
BR="$(jq -r .docs_branch "$HERE/../doc-feedback/config.json")"
URL="https://github.com/${GITHUB_REPOSITORY}.git"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT

if [ "$CMD" = load ]; then
  git clone -q --depth 1 --filter=blob:none --sparse --branch "$BR" "$URL" "$W/site"
  git -C "$W/site" sparse-checkout set "state/$ISSUE"
  mkdir -p "$DIR"
  if [ -d "$W/site/state/$ISSUE" ]; then cp -R "$W/site/state/$ISSUE/." "$DIR/"; fi
  exit 0
fi

MESSAGE="$4"; HTML="${5:-}"; DEST="${6:-}"
gh auth setup-git
for attempt in 1 2 3 4 5 6; do
  rm -rf "$W/site"
  git clone -q --depth 1 --branch "$BR" "$URL" "$W/site"
  S="$W/site/state/$ISSUE"
  if [ "${REPLACE:-}" = 1 ]; then rm -rf "$S"; fi
  mkdir -p "$S"
  cp -R "$DIR/." "$S/"
  if [ -n "$HTML" ]; then
    # 제목이 바뀌어 파일 이름이 달라져도 폴더마다 이슈의 문서는 하나만 둔다
    rm -f "$W/site/$(dirname "$DEST")/${ISSUE}"-*.html
    mkdir -p "$W/site/$(dirname "$DEST")"
    cp "$HTML" "$W/site/$DEST"
  fi
  git -C "$W/site" add -A docs state
  if git -C "$W/site" diff --cached --quiet; then echo "상태 변경 없음"; exit 0; fi
  git -C "$W/site" -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -q -m "$MESSAGE"
  if git -C "$W/site" push -q origin "HEAD:$BR"; then exit 0; fi
  echo "다른 이슈가 먼저 저장해 다시 시도한다 ($attempt)"
  sleep $((attempt * 3 + RANDOM % 5))
done
echo "::error::상태 저장 실패"; exit 1
