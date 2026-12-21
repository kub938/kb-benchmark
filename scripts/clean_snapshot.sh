#!/usr/bin/env bash
# 스냅샷에서 기존 KB 문서를 지운다: scripts/clean_snapshot.sh <코드 폴더>
set -euo pipefail
cd "$1"
rm -rf .claude .agents .gitar .github .cursor skills docs openspec
find . \( -iname 'CLAUDE.md' -o -iname 'AGENTS.md' -o -iname 'GEMINI.md' -o -iname 'ARCHITECTURE.md' -o -iname 'DEVELOPER.md' -o -iname 'CLAUDE.local.md' -o -iname '.cursorrules' \) -delete
find . -maxdepth 1 -name '*.md' ! -name README.md -delete
