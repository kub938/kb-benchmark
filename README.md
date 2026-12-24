# kb-benchmark

이슈 설명 HTML을 자동으로 만들 때 **Knowledge Base(KB)가 토큰, 시간, 정확도를 개선하는지** 비교하는 실험입니다.
먼저 KB 없는 상태를 기준점으로 재고, 이후 KB를 붙여 비교합니다. 예전 예비 측정의 파일은 git 기록에만 남아 있습니다.

## 구성
| 위치 | 내용 |
|---|---|
| `.github/workflows/issue-explainer.yml` | 이슈가 등록되면 실행되는 운영 워크플로 |
| `.github/workflows/explain.yml` | 이슈를 분석해 문서를 만드는 공통 단계. 운영과 테스트가 함께 씀 |
| `.github/workflows/test.yml` | 테스트 실행과 채점 |
| `test/` | 테스트 이슈 본문, 정답, 채점 스크립트 |
| `case/c1` ~ `case/c10` 브랜치 | 테스트에서 분석하는 코드. OpenMetadata에서 실제로 해결된 버그 이슈의 수정 직전 상태. 기존 KB 문서를 지웠고 원본 히스토리는 없음. c10 은 이슈에 원인 단서가 없어 테스트에서 뺌 |
| `.github/kb/` | 정적 분석 KB 생성 스크립트와 사용법. 지금은 테스트의 `kb` 조건에서만 쓴다. 모듈 관계도(`module_map.py`, `MODULE_PROMPT.md`, `areas.json`)도 여기에 있다 |
| [`module-map/`](module-map/AREAS.md) | 모듈 관계도 데이터. 실제 이슈를 분석할 때 읽고, 끝나면 새로 쓴 설명을 이어서 저장한다. `map-base` 와 같은 상태에서 시작했다 |
| [`docs/module-map/`](docs/module-map) | 관계도 설명과 [움직이는 화면](https://kub938.github.io/kb-benchmark/module-map/) |
| `map-base`, `map-test-rN` 브랜치 | 테스트가 읽고 쓰는 모듈 관계도. `map-base` 는 처음 상태, `map-test-rN` 은 N회차에서 이슈마다 채운 상태 |
| `.claude/skills/issue-explainer/` | 이슈 분석 스킬 (Sonnet 5.5). 분석 결과와 고칠 파일 예측을 만든다 |
| `.claude/skills/issue-doc-writer/` | 문서 작성 스킬과 HTML 템플릿 (Sonnet 5.6). 코드를 보지 않고 분석 결과만으로 HTML 과 댓글을 만든다 |
| `.github/doc-feedback/` | 투표·의견 패널, 시트 전송, 설정 |

## 이슈 설명 자동 생성 (Issue Explainer)
이슈 등록 → 이슈와 해결에 필요한 모듈 관계 분석 → 설명 HTML 생성 순서로 진행한다. 저장소 구성원이 쓴 이슈만 자동 실행한다.

1. [OpenMetadata](https://github.com/open-metadata/OpenMetadata) `main` 의 최신 코드를 받는다
2. 이슈 내용과 스킬을 준비하고, 모듈 관계도(`module-map/`)를 받은 코드에 맞게 갱신한다
3. Claude Sonnet 5.5 가 관계도에서 원인 모듈을 고르고, 펼친 후보 파일을 보며 코드를 분석한다. 이어서 Claude Sonnet 5.6 이 분석 결과로 설명 HTML을 만든다
4. HTML에 투표·의견 패널을 넣고 예측 파일 목록을 구글 시트로 보낸다
5. HTML을 GitHub Pages에 올리고 이슈에 링크와 요약을 댓글로 단다
6. 분석하며 새로 쓴 파일 설명을 `main` 의 `module-map/` 에 커밋한다. 로컬에서 `main` 에 올리기 전에 `git pull` 이 필요할 수 있다

- 실행 기록 보기: Actions → Issue Explainer → 실행 하나 → 아래쪽 Artifacts 의 `issue-번호` 를 내려받는다 (90일 보관)

  | 파일 | 내용 |
  |---|---|
  | `pick.json` | 관계도에서 고른 모듈 |
  | `candidates.md` | 관계도로 만들어 Claude 에게 준 후보 파일 목록 |
  | `pick-transcript.json`, `transcript.json` | 모듈 고르기와 분석에서 Claude 가 연 파일과 검색 |
  | `analysis.md`, `manifest.json` | 분석 결과와 고칠 파일 예측 |
  | `notes.json`, `merge.json` | 새로 쓴 설명과 관계도에 저장한 결과 |
- 다시 만들기: Actions → Issue Explainer → Run workflow 에 이슈 번호 입력
- HTML 오른쪽 아래에서 도움이 됐는지 고르고 의견을 남길 수 있다. 저장한 뒤에도 바꿀 수 있고 마지막 내용만 남는다
- 열람, 투표, 의견, 예측 파일 목록은 Hello-Job 과 같은 구글 시트에 `KB-이슈번호` 로 쌓인다 (`view`, `vote`, `manifest` 탭. 의견은 `vote` 의 `reason` 열)

설치 (관리자 1회)
1. Actions 시크릿 등록: `CLAUDE_CODE_OAUTH_TOKEN` (`claude setup-token` 으로 발급), `CODEBASE_MAP_SINK_URL`, `CODEBASE_MAP_TOKEN` (Hello-Job 과 같은 값)
2. 구글 시트의 Apps Script 를 `.github/doc-feedback/apps-script/Code.gs` 로 바꾸고 배포 관리 → 수정 → 새 버전으로 배포. 하지 않으면 투표 수정이 저장되지 않는다
3. `issue-docs` 브랜치를 만들고 Settings → Pages 를 `issue-docs` / `docs` 로 설정

## 테스트
이미 해결된 이슈 9건(c1~c9)을 이 저장소에 실제 이슈로 등록하고, 수정 직전 코드로 분석해 실제로 나온 문서를 평가한다. 조건마다 이슈별 3회 실행한다.

| 조건 | 뜻 |
|---|---|
| `nokb` | KB 없음, 첫 측정. 셸 도구를 빼기 전이라 참고용 |
| `nokb2` | KB 없음. `kb` 와 비교하는 기준점 |
| `sonnet` | KB 없음. Sonnet 5.5 가 분석하고 Sonnet 5.6 이 문서를 쓰는 지금 구성. `nokb2` 와는 Claude Code 버전과 문서 작성 분리가 다르다 |
| `opus` | `sonnet` 과 같고 분석만 Opus 5.6 이 한다. 모델의 효과는 `sonnet` 과 비교한다 |
| `kb` | 분석 전에 `case/cN` 코드로 만든 정적 분석 KB(`.kb/`)를 준다 |
| `map` | 모듈 관계도를 이슈마다 이어서 채우며 쓴다. 코드 날짜순으로 하나씩 돌린다 |
| `mapfix` | `sonnet` 에 처음 만든 관계도를 더한다. 이슈에서 얻은 설명은 쌓지 않는다. 관계도의 효과는 `sonnet` 과 비교한다 |
| `map2` | `mapfix` 와 같은 관계도에, 관련 파일을 제한 없이 따라가도록 고친 지시문(#30)을 쓴다. 지시문은 모든 조건이 함께 쓰므로 #30 이전에 잰 조건과는 지시문도 다르다 |
| `opus2` | 새 지시문(#30)으로 Opus 5.6 이 분석한다. 관계도는 없다 |
| `opusmap` | `opus2` 에 `map-base` 관계도를 더한다. 관계도의 효과는 `opus2` 와 비교한다 |
| `map3` | `map2` 와 같은 관계도와 모델에, 수정 계획을 적고 영향을 확인하는 지시문(#34)을 쓴다. `map2`, `opus2`, `opusmap` 은 #34 이전 지시문의 결과라 지금 다시 돌리면 섞인다 |
| `maprel` | `mapfix` 에, 분석이 끝난 뒤 분석 내용과 비슷한 파일 30개(`.github/kb/related.py`)를 주고 함께 고칠 파일을 더 찾는 단계를 넣는다. 추가하기 전 점수도 함께 기록한다 |

비슷한 파일 30개를 확인하는 방법만 바꿔 볼 때는 Actions → Review Test 를 쓴다. `maprel` 이 저장한 분석과 30개 목록을 그대로 두고 확인 단계만 다시 돌린다. 지금은 30개를 하나씩 열어 가능성을 적게 하고(`.github/kb/REVIEW_PROMPT.md`), 빠진 파일은 스크립트가 찾아 한 번 더 시킨다. 결과는 실행 기록 `review-cN` 으로만 남는다.

`map2`, `opus2`, `opusmap`(#30)과 `map3`(#34)의 지시문은 점수가 오르지 않아 되돌렸다. 이 조건들을 지금 다시 돌리면 되돌린 지시문으로 실행돼 예전 결과와 섞인다.

`nokb2` 와 `kb` 는 KB 와 그 사용법 한 줄만 다르다. 두 조건을 재는 도중에는 스킬, 워크플로, `.github/kb/` 를 바꾸지 않는다.

1. Actions → Test → Run workflow. 조건을 고른다. 케이스를 비우면 전체, 회차 기본값은 `1,2,3`
2. 회차마다 문서가 만들어져 이슈에 댓글로 달린다. 문서를 읽고 오른쪽 아래에서 투표한다. 시트에는 `NOKB2R1-이슈번호`(nokb2 1회차)처럼 회차별로 쌓인다
3. 채점 결과는 `issue-docs` 브랜치의 `docs/test/<조건>/` 에 기록된다. `results.csv` 는 실행별, `summary.csv` 는 케이스별 평균, `docs/test/compare.csv` 는 조건 비교

| 측정값 | 뜻 |
|---|---|
| 정답 적중률 (주 지표) | 실제로 수정된 파일 중 예측한 비율 |
| 핵심 적중률, 부수 적중률 (보조 지표) | 정답 파일을 수정 커밋에서 바뀐 코드 줄 수로 나눠 따로 계산. 10줄 이상이면 핵심, 미만이면 부수 |
| 예측 적중률 | 예측한 파일 중 실제로 수정된 비율 |
| 상위3 적중, 모듈 적중률 | 예측 앞 3개 중 맞은 수, 폴더 단위 적중률 |
| 토큰, 비용, 시간, 도구 호출 수 | 실행 기록에서 계산. 토큰은 캐시를 포함한 합계. 원인 모듈 고르기, 분석, 문서 작성 단계를 모두 더한 값이고, 문서 작성 단계만의 값은 `문서 …` 열에 따로 둔다 |
| KB 사용 횟수, KB 생성 시간 | KB 문서를 읽거나 검색한 수와 만드는 데 걸린 시간 |
| 원인 일치 | 문서의 원인과 실제 수정을 비교해 Claude가 판정 |

- 정답은 실제 수정 커밋에서 바뀐 기존 소스 파일이다. 테스트, 번역, 생성 코드, 새로 추가된 파일은 뺀다
- 바뀐 코드 줄 수(`test/truth_lines.json`)는 추가와 삭제를 합한 값이고 빈 줄, 주석, import, 괄호만 있는 줄은 뺀다
- 정답과 이전 회차 결과는 Claude에게 보이지 않는다
- 테스트 이슈에는 `test:cN` 라벨을 붙인다. 이 라벨이 있으면 운영 워크플로는 실행되지 않는다. 라벨은 이슈를 만들 때 함께 붙인다
- 모델과 Claude Code 버전은 `explain.yml` 에 고정돼 있다. 바꾸면 처음부터 다시 잰다
- 예측은 최대 15개라 정답이 20개인 c3 의 정답 적중률은 75% 를 넘을 수 없다

## `case/*` 브랜치에서 지운 것
`CLAUDE.md` `AGENTS.md` `GEMINI.md` `ARCHITECTURE.md` `DEVELOPER.md` (모든 폴더), `.claude/` `.agents/` `.gitar/` `.github/` `.cursor/` `skills/` `docs/` `openspec/`, 루트의 README 외 `.md`

하위 폴더의 개별 문서(예: `CACHE_USAGE.md`, UI의 `DEVELOPER_HANDBOOK.md`, UI `specs/`)는 남아 있습니다.

## 출처
`case/*` 브랜치의 코드는 [OpenMetadata](https://github.com/open-metadata/OpenMetadata)에서 가져와 일부 파일을 삭제한 것입니다. 라이선스는 각 브랜치의 `LICENSE`, `NOTICE` 를 따릅니다.

## 모듈 관계도

모듈은 코드가 든 **폴더 하나**다. 모듈은 OpenMetadata 팀이 정한 기능 영역으로 묶어 보여 준다(`.github/kb/areas.json`, 출처 커밋은 파일 안에 있음).

| `module-map/` 안의 파일 | 내용 |
|---|---|
| `AREAS.md`, `areas/<영역>.md` | 영역 목록과 영역별 모듈 설명. 원인 모듈을 고를 때 읽는다 |
| `modules/<폴더>.md` | 모듈 안의 파일마다 설명과 이어진 파일 전체 |
| `graph.json` | 모든 파일의 관계(참조, 호출, 스키마, API, 짝 구현). 따라가면 모든 depth 에 닿는다 |
| `notes.json` | 설명 원본. 쓸 때의 코드 해시와 함께 저장해 나중에 바뀌었는지 안다 |

이슈 하나를 처리하는 순서:
1. 현재 코드로 관계를 다시 계산하고 쌓인 설명을 붙인다
2. Claude 가 영역과 원인 모듈(1depth)을 고른다
3. 고른 모듈에 직접 이어진 파일(2depth)만 후보로 펼친다
4. Claude 가 후보를 보고 분석한다. 설명이 없는 파일은 설명을 쓴다
5. 실제로 읽은 파일의 설명만 저장한다. 다음 이슈가 이어서 쓴다

설명을 다시 쓰는 때: 모듈의 파일 구성이 달라지면 항상, 내용만 바뀌면 이슈에서 그 영역을 볼 때 Claude 가 영향이 있다고 판단한 경우.

- 모듈 설명 만들기: Actions 의 **Module Map**. 다시 실행하면 빠진 모듈만 쓴다
- `map` 조건: 회차마다 **Test** 를 따로 실행한다(회차 칸에 하나만). 처음부터 돌리면 `map-base` 상태에서 시작하고, 중간에 멈추면 남은 케이스만 넣어 이어서 돌린다
- Java 호출은 무료 도구 [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) 로 찾는다. 나머지 관계는 `module_map.py` 가 찾는다
