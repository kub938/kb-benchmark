#!/usr/bin/env bash
# 이번 분석에서 쓴 설명을 관계도 브랜치에 저장한다. 분석한 코드 폴더에서 실행한다. GH_TOKEN 이 필요하다.
# 매번 브랜치의 최신 관계도를 새로 받아 그 위에 합치므로, 여러 이슈가 동시에 끝나도 먼저 저장된 설명을 지우지 않는다.
# 사용법: BY=<단계 이름> CALLS=<호출 파일> save_map.sh <브랜치> <합친 결과 파일> <Claude 실행 기록>...
set -euo pipefail
BR="$1"; OUT="$2"; shift 2
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
URL="${MAP_URL:-https://github.com/${GITHUB_REPOSITORY}.git}"
if [ -n "${GH_TOKEN:-}" ]; then gh auth setup-git; fi
for attempt in 1 2 3 4 5 6; do
  rm -rf "$W/repo"
  git clone -q --depth 1 --branch "$BR" "$URL" "$W/repo"
  MAP="$W/repo/module-map"
  python3 "$HERE/module_map.py" merge . "$MAP" .issue "$@" | tee "$OUT"
  python3 "$HERE/module_map.py" refresh . "$MAP"
  if [ ! -s "$MAP/applied.json" ]; then echo '[]' > "$MAP/applied.json"; fi
  jq --arg by "$BY" '. + [$by]' "$MAP/applied.json" > "$W/applied.json"
  cp "$W/applied.json" "$MAP/applied.json"
  # 관계도 폴더만 커밋한다
  git -C "$W/repo" add -A module-map
  git -C "$W/repo" -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -q -m "map: $BY 분석 내용 추가"
  if git -C "$W/repo" push -q origin "HEAD:refs/heads/$BR"; then git -C "$W/repo" show --stat --format=%h | tail -1; exit 0; fi
  echo "다른 이슈가 먼저 저장해 다시 합친다 ($attempt)"
  sleep $((attempt * 2 + RANDOM % 4))
done
echo "::error::관계도 저장 실패"; exit 1
