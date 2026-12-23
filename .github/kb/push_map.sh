#!/usr/bin/env bash
# 관계도 폴더를 관계도 브랜치에 저장한다. 브랜치가 없으면 새로 만든다. GH_TOKEN 이 필요하다.
# 사용법: push_map.sh <관계도 폴더> <브랜치> <커밋 메시지>
set -euo pipefail
SRC="$1"; BR="$2"; MSG="$3"
case "$BR" in map-*) ;; *) echo "::error::관계도 브랜치 이름은 map- 으로 시작해야 함: $BR"; exit 1;; esac
W="$(mktemp -d)"; URL="https://github.com/${GITHUB_REPOSITORY}.git"
gh auth setup-git
git init -q "$W"
git -C "$W" config user.name "github-actions[bot]"
git -C "$W" config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git -C "$W" remote add origin "$URL"
if git -C "$W" fetch -q --depth 1 origin "$BR" 2>/dev/null; then git -C "$W" checkout -q -B "$BR" FETCH_HEAD; else git -C "$W" checkout -q --orphan "$BR"; fi
rm -rf "$W/module-map"
mkdir -p "$W/module-map"
cp -R "$SRC/." "$W/module-map/"
rm -f "$W/module-map/.gitignore"
git -C "$W" add -A module-map
if git -C "$W" diff --cached --quiet; then echo "관계도 변경 없음"; exit 0; fi
git -C "$W" commit -q -m "$MSG"
git -C "$W" push -q origin "HEAD:refs/heads/$BR"
git -C "$W" show --stat --format=%h | tail -1
