# kb-benchmark

이슈 설명 HTML을 자동으로 만들 때 **Knowledge Base(KB)가 토큰, 시간, 정확도를 개선하는지** 비교하는 실험입니다.
측정은 처음부터 다시 설계하는 중이며, 이전 측정 파일과 결과는 git 기록에만 남아 있습니다.

## 구성
| 위치 | 내용 |
|---|---|
| `.github/workflows/issue-explainer.yml` | 이슈 설명 워크플로 |
| `case/c1` ~ `case/c10` 브랜치 | 이후 테스트 환경에서 쓸 수 있게 남겨 둔 코드. 워크플로는 쓰지 않음. OpenMetadata에서 실제로 해결된 버그 이슈 10건의 수정 직전 코드. 기존 KB 문서를 지웠고 원본 히스토리는 없음 |
| `.claude/skills/issue-explainer/` | 이슈 설명 스킬과 HTML 템플릿 |
| `.github/codebase-map/` | 투표·의견 패널, 시트 전송, 설정 |

## 이슈 설명 자동 생성 (Issue Explainer)
이슈 등록 → 이슈와 해결에 필요한 모듈 관계 분석 → 설명 HTML 생성 순서로 진행한다. 저장소 구성원이 쓴 이슈만 자동 실행한다.

1. [OpenMetadata](https://github.com/open-metadata/OpenMetadata) `main` 의 최신 코드를 받는다
2. 이슈 내용과 스킬을 준비한다
3. Claude가 코드를 분석해 설명 HTML을 만든다
4. HTML에 투표·의견 패널을 넣고 예측 파일 목록을 구글 시트로 보낸다
5. HTML을 GitHub Pages에 올리고 이슈에 링크와 요약을 댓글로 단다

- 다시 만들기: Actions → Issue Explainer → Run workflow 에 이슈 번호 입력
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
