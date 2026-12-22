# kb-benchmark

이슈 설명 HTML을 자동으로 만들 때 **Knowledge Base(KB)가 토큰, 시간, 정확도를 개선하는지** 비교하는 실험입니다.
측정은 처음부터 다시 설계하는 중이며, 이전 측정 파일과 결과는 git 기록에만 남아 있습니다.

## 구성
| 위치 | 내용 |
|---|---|
| `case/c1` ~ `case/c10` 브랜치 | OpenMetadata에서 실제로 해결된 버그 이슈 10건의 수정 직전 코드. 기존 KB 문서를 지웠고 원본 히스토리는 없음 |
| `.claude/skills/issue-explainer/` | 이슈 설명 스킬과 HTML 템플릿 |
| `.github/codebase-map/` | 분석할 코드 결정, 투표·의견 패널, 시트 전송 |
| `.github/workflows/claude-issue-explainer.yml` | 이슈 설명 자동 생성 워크플로 |

## 이슈 설명 자동 생성 (Claude Issue Explainer)
이슈를 등록하면 라벨과 상관없이 바로 Claude가 관련 코드를 설명하는 HTML을 만들어 GitHub Pages에 올리고, 이슈에 링크와 요약 댓글을 단다. 저장소 구성원이 쓴 이슈만 자동 실행한다.

| 이슈 제목이나 본문 | 분석하는 코드 |
|---|---|
| `case/c3` 처럼 케이스 브랜치가 적혀 있음 | 이 저장소의 그 브랜치 (여러 개면 처음 나온 것) |
| 적혀 있지 않음 | [OpenMetadata](https://github.com/open-metadata/OpenMetadata) `main` 의 최신 코드 |

- 다시 만들기: Actions → Claude Issue Explainer → Run workflow 에 이슈 번호 입력
- HTML 오른쪽 아래에서 도움이 됐는지 고르고 의견을 남길 수 있다. 저장한 뒤에도 바꿀 수 있고 마지막 내용만 남는다
- 열람, 투표, 의견, 예측 파일 목록은 Hello-Job 과 같은 구글 시트에 `KB-이슈번호` 로 쌓인다 (`view`, `vote`, `manifest` 탭. 의견은 `vote` 의 `reason` 열)

설치 (관리자 1회)
1. Actions 시크릿 등록: `CLAUDE_CODE_OAUTH_TOKEN` (`claude setup-token` 으로 발급), `CODEBASE_MAP_SINK_URL`, `CODEBASE_MAP_TOKEN` (Hello-Job 과 같은 값)
2. 구글 시트의 Apps Script 를 `.github/codebase-map/apps-script/Code.gs` 로 바꾸고 배포 관리 → 수정 → 새 버전으로 배포. 하지 않으면 투표 수정이 저장되지 않는다
3. `issue-docs` 브랜치를 만들고 Settings → Pages 를 `issue-docs` / `docs` 로 설정

## `case/*` 브랜치에서 지운 것
`CLAUDE.md` `AGENTS.md` `GEMINI.md` `ARCHITECTURE.md` `DEVELOPER.md` (모든 폴더), `.claude/` `.agents/` `.gitar/` `.github/` `.cursor/` `skills/` `docs/` `openspec/`, 루트의 README 외 `.md`

하위 폴더의 개별 문서(예: `CACHE_USAGE.md`, UI의 `DEVELOPER_HANDBOOK.md`, UI `specs/`)는 남아 있습니다.

## 출처
`case/*` 브랜치의 코드는 [OpenMetadata](https://github.com/open-metadata/OpenMetadata)에서 가져와 일부 파일을 삭제한 것입니다. 라이선스는 각 브랜치의 `LICENSE`, `NOTICE` 를 따릅니다.
