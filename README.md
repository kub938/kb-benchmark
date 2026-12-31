# kb-benchmark

[OpenMetadata](https://github.com/open-metadata/OpenMetadata) 이슈를 등록하면 **분석 → 해결 방안과 테스트 → 사용자 승인 → 구현 → PR → 코드 리뷰**까지 진행하는 저장소입니다.
이슈가 해결됐는지는 사용자가 승인한 테스트의 통과 여부로 판단합니다.

## 진행 순서

[![이슈 등록부터 머지까지의 단계, 워크플로 파일, 단계마다 쓰는 Claude 스킬](docs/issue-workflow.svg)](https://kub938.github.io/kb-benchmark/issue-workflow.svg)

그림을 누르면 크게 열리고, 거기서 스킬 칸을 누르면 스킬 페이지가 새 탭으로 열립니다.

| 단계 | 사용자가 하는 일 | 워크플로 | 스킬(프롬프트) |
|---|---|---|---|
| 원인 모듈 고르기 | 이슈 등록 | `issue-opened.yml` → `issue-analysis.yml` | `issue-module-picker` |
| 이슈 분석 | | `issue-analysis.yml` | `issue-analyzer` |
| 원인 검증, 확인 안 되면 분석 보완 1회 | | `issue-analysis.yml` | `issue-cause-verifier`, `issue-analyzer` |
| 설명 문서 작성 | | `issue-analysis.yml` | `issue-doc-writer` |
| 해결 방안 문서, 이슈 댓글 | | `solution-prepare.yml` | `issue-solution-planner` |
| 테스트 작성, 수정 전 실패 확인 | | `test-prepare.yml` | `issue-test-writer` |
| 사용자 검토 ① | 해결 방안 문서의 버튼 3개 중 하나 | `user-review.yml` | |
| 구현, 반복, PR 생성 | | `implement.yml` | `issue-implementer` |
| 테스트 실행 | | `implementation-test.yml` | |
| PR 테스트(CI) | | `pull-request-test.yml` | |
| 코드 리뷰 | | `code-review.yml` | `issue-code-reviewer` |
| 사용자 검토 ② | PR 에 `/fix 요청 내용` 댓글 또는 머지 | `pr-change-request.yml` | `issue-change-request-fixer` |
| 매주 프롬프트 개선 | 개선안 PR 확인 후 머지 | `weekly-prompt-improvement.yml` | `feedback-prompt-improver` |
| 모듈 관계도 설명 만들기 | 필요할 때 직접 실행 | `module-map-build.yml` | `module-map-writer` |

순서, 조건, 반복은 워크플로(`.github/workflows/`)가 정하고 Claude 가 할 일은 스킬(`.claude/skills/<이름>/SKILL.md`)에만 적습니다.

### 알아 둘 것

- 이슈 설명 문서와 해결 방안 문서는 따로 만들지만 한 번에 이어서 만듭니다. 둘 다 나오면 이슈에 링크와 짧은 요약을 댓글 하나로 답니다. 테스트가 준비되면 그 댓글의 상태가 바뀌고, 해결 방안 문서에 테스트 코드와 버튼이 생깁니다.
- 해결 방법을 바꾸고 싶으면 해결 방안 문서의 **이슈 분석 다시**에 적습니다. 분석과 해결 방안이 모두 그 요청을 읽습니다.
- PR 은 최신 커밋이 `issue-tests` 체크를 통과해야 머지할 수 있습니다. PR 에 직접 커밋을 더했으면 `/test` 댓글로 다시 돌립니다. 자동으로 돌지 않습니다.
- Claude 작업마다 든 비용과 시간은 Actions 실행의 Summary 에 있습니다.
- 저장소 구성원이 쓴 이슈와 댓글로만 실행합니다. 처음부터 다시 만들려면 Actions → **Issue Opened** → Run workflow 에 이슈 번호를 넣습니다.
- **승인한 테스트는 구현하는 동안 바뀌지 않습니다.** 승인할 때의 해시와 다르면 멈춥니다. 테스트를 바꾸려면 문서에서 다시 작성을 요청합니다.
- 구현은 최대 3회 시도하고, 모두 실패하면 PR 을 만들지 않고 이유를 이슈에 남깁니다. 자동으로 머지하지 않습니다.
- 자동 테스트는 `openmetadata-service`(JUnit)와 `openmetadata-ui`(Jest)만 됩니다. DB 나 브라우저가 있어야 하는 테스트와 `ingestion` 이슈는 해결 방안까지만 만듭니다.
- PR 은 이 저장소 안에서만 만들고 OpenMetadata 저장소에는 반영하지 않습니다. 다음 이슈는 다시 OpenMetadata `main` 의 최신 코드에서 시작합니다.
- 어느 단계에서 멈췄는지는 이슈나 PR 댓글로 알립니다. 자세한 기록은 Actions 실행의 Artifacts 에 있습니다.

### 이슈마다 만드는 것

| 위치 | 내용 |
|---|---|
| `issue/<번호>/before-fix` 브랜치 | 분석한 시점의 코드. PR 의 기준 |
| `issue/<번호>/fix` 브랜치 | 위 코드에 테스트와 구현을 더한 것 |
| `issue-docs` 브랜치의 `docs/issues/` | GitHub Pages 로 보는 이슈 설명 문서 |
| `issue-docs` 브랜치의 `docs/solutions/` | GitHub Pages 로 보는 해결 방안, 테스트 코드, 검토 버튼 |
| `issue-docs` 브랜치의 `state/<번호>/` | 단계 사이에 넘기는 분석, 계획, 테스트 목록과 해시, 승인 기록 |

## 매주 프롬프트 개선

매주 월요일 09:00(한국 시간)에 최근 8주의 이슈 설명 문서와 해결 방안 문서에 남은 "도움 안 됨", "분석 오류", "내용 오류" 의견을 모읍니다. **서로 다른 이슈 2건 이상**에서 되풀이된 문제만 골라, 원인이 되는 스킬 문장을 직접 고치는 PR 을 만듭니다. 고치는 스킬은 `issue-analyzer`, `issue-doc-writer`, `issue-solution-planner`, `issue-test-writer` 네 개이고, 머지하면 다음 이슈부터 적용됩니다. 되풀이된 것이 없으면 PR 을 만들지 않습니다.

- 보안 규칙, 입력과 출력 파일, 문서 순서가 적힌 줄은 바꾸지 못하게 스크립트가 막습니다.
- 기간, 최소 이슈 수, 한 번에 고칠 곳의 수는 `.github/doc-feedback/config.json` 의 `feedback_*` 값으로 바꿉니다.
- 공개 저장소는 60일 동안 활동이 없으면 GitHub 가 예약 실행을 끕니다. Actions → **Weekly Prompt Improvement** → Enable workflow 로 다시 켭니다.

## 설치 (관리자 1회)

1. **Actions 시크릿**: `CLAUDE_CODE_OAUTH_TOKEN`(`claude setup-token` 으로 발급), `CODEBASE_MAP_SINK_URL`, `CODEBASE_MAP_TOKEN`(Hello-Job 과 같은 값)
2. **Pages**: `issue-docs` 브랜치를 만들고 Settings → Pages 를 `issue-docs` / `docs` 로 설정
3. **PR 만들기 허용**: Settings → Actions → General → **Allow GitHub Actions to create and approve pull requests** 켜기
4. **머지 규칙**: `gh api -X POST repos/kub938/kb-benchmark/rulesets --input .github/rulesets/issue-pull-request.json` 을 한 번 실행. 이슈 PR 은 `issue-tests` 를 통과해야 머지된다. 확인은 Settings → Rules → Rulesets
5. **버튼용 GitHub 토큰**: Settings → Developer settings → Fine-grained tokens 에서 `kb-benchmark` 저장소 하나만 고르고 **Contents: Read and write** 권한으로 발급. 만료되면 버튼이 동작하지 않으므로 만료일을 적어 둔다
6. **Apps Script** (Hello-Job 과 같은 구글 시트)
   1. `.github/doc-feedback/apps-script/Code.gs` 내용으로 바꾼다
   2. 프로젝트 설정 → 스크립트 속성에 `GITHUB_DISPATCH_TOKEN`(5번 토큰)과 `APPROVAL_PASSWORD`(12자 이상)를 더한다
   3. 편집기에서 `authorizeExternalRequest` 를 한 번 실행해 외부 요청 권한을 허용한다
   4. 배포 관리 → 수정 → **새 버전**으로 배포한다. 주소는 그대로다

승인 비밀번호를 아는 사람은 누구나 구현을 시작할 수 있습니다. 비밀번호는 문서, 이슈, 시트에 적지 않습니다.

## 문서 투표와 의견

이슈 설명 문서는 오른쪽 아래에서, 해결 방안 문서는 맨 아래 **문서 의견**에서 도움이 됐는지 고르고 의견을 남길 수 있습니다. 저장한 뒤에도 바꿀 수 있고 마지막 내용만 남습니다. 열람, 투표, 예측 파일, 검토 요청은 구글 시트에 `KB-이슈번호` 로 쌓입니다(`view`, `vote`, `manifest`, `user_review` 탭). 해결 방안 문서의 열람과 투표는 `KBS-이슈번호` 로 따로 쌓입니다.

의견은 다음 이슈부터 쓰는 프롬프트를 고치는 데만 씁니다. 지금 이슈의 해결 방안이나 테스트를 바꾸려면 해결 방안 문서의 **사용자 검토**에서 요청합니다.

## 모듈 관계도

이슈를 분석할 때 원인과 이어진 파일을 찾는 지도입니다. 설명과 [움직이는 화면](https://kub938.github.io/kb-benchmark/module-map/)은 [`docs/module-map/`](docs/module-map)에 있습니다.
모듈은 코드가 든 **폴더 하나**이고, OpenMetadata 팀이 정한 기능 영역으로 묶습니다(`.github/kb/areas.json`).

| `module-map/` 안의 파일 | 내용 |
|---|---|
| [`AREAS.md`](module-map/AREAS.md), `areas/<영역>.md` | 영역 목록과 영역별 모듈 설명. 원인 모듈을 고를 때 읽는다 |
| `modules/<폴더>.md` | 모듈 안의 파일마다 설명과 이어진 파일 전체 |
| `graph.json` | 모든 파일의 관계(참조, 호출, 스키마, API, 짝 구현) |
| `notes.json` | 설명 원본. 쓸 때의 코드 해시와 함께 저장해 나중에 바뀌었는지 안다 |

1. 현재 코드로 관계를 다시 계산하고 쌓인 설명을 붙인다
2. Claude 가 영역과 원인 모듈을 고르고, 스크립트가 바로 이어진 파일만 후보로 펼친다
3. Claude 가 후보를 보고 분석하며, 설명이 없는 파일은 설명을 쓴다
4. 실제로 읽은 파일의 설명을 `main` 의 `module-map/` 에 커밋한다. 로컬에서 `main` 에 올리기 전에 `git pull` 이 필요할 수 있다

Java 호출은 무료 도구 [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) 로 찾고, 나머지 관계는 `.github/kb/module_map.py` 가 찾습니다.

## 출처

`issue/*`, `case/*` 브랜치의 코드는 [OpenMetadata](https://github.com/open-metadata/OpenMetadata)에서 가져와 일부 파일을 뺀 것입니다. 라이선스는 각 브랜치의 `LICENSE`, `NOTICE` 를 따릅니다.
