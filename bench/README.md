# GitHub Actions 측정 환경

실제 GitHub 이슈를 등록하면 워크플로(`.github/workflows/bench.yml`)가 Claude를 실행하고 결과를 `runs/` 에 커밋합니다.
Hello-Job의 Claude Issue Explainer와 같은 흐름입니다.

## 고정한 것
| 항목 | 값 | 위치 |
|---|---|---|
| 모델 | `claude-opus-5-5` | `bench/config.json` |
| Claude Code | 2.1.345 | `claude-code-action` 커밋 `bbf0250c` (v1 태그 대신 커밋 고정) |
| 실행 서버 | `ubuntu-24.04` | 워크플로 |
| 지시문 | `bench/protocol/<조건>.md` | 예비 측정의 `protocol/run*.md` 와 같은 내용, 경로만 바꿈 |
| 스킬 | `protocol/issue-explainer/` | |
| KB | `kb/static-graph/` | 실행마다 `case/cN` 코드로 새로 만듦. 같은 코드면 같은 파일(sha256 기록) |
| 도구 | 읽기, 쓰기, 검색, `date`, (KB 조건) `neighbors.py` | `bench/config.json`. 목록 밖 도구는 묻지 않고 거부 |
| 측정 버전 | `actions-v1` | 위 항목을 바꾸면 버전을 올리고 처음부터 다시 잰다 |

## 독립 시행
- 회차마다 새 서버에서 `case/cN` 브랜치를 새로 체크아웃합니다.
- Claude에게는 이슈 **제목과 본문만** 줍니다. 댓글(이전 회차 결과)은 주지 않습니다.
- 정답(`data/truth.json`)과 이전 결과는 Claude 실행이 끝난 뒤에 내려받습니다.

## 실행 방법
1. 레포 Settings → Secrets → Actions 에 `CLAUDE_CODE_OAUTH_TOKEN` 등록
2. Actions 탭 → **Setup Labels** 를 한 번 실행 (`bench`, `case:c1` ~ `case:c10` 라벨 생성)
3. 이슈를 등록하고 `case:cN` 라벨과 `bench` 라벨을 붙임
   - 이슈 본문에 원본 이슈 링크, `#번호`, `@멘션`을 넣지 않는다 (원본 레포에 알림이 감)
4. `bench/config.json` 의 조건을 회차마다 번갈아 실행합니다. 기본: `nokb r1 → static-graph-v1 r1 → nokb r2 → ... → static-graph-v1 r3`
5. 회차마다 결과가 `runs/actions-v1/<조건>/<케이스>/<실행ID>-r<회차>/` 에 커밋되고 이슈에 요약 댓글이 달립니다.

다시 돌리거나 일부만 돌릴 때는 Actions → KB Benchmark → Run workflow 에서 이슈 번호, 조건, 회차 수를 넣습니다.

## 결과 파일
| 파일 | 내용 |
|---|---|
| `manifest.json` | 원인 추정과 고칠 파일 목록 |
| `explain.html` | 이슈 설명 문서 |
| `usage.json` | 토큰(입력+캐시 생성+캐시 읽기+출력, 모든 모델 합계), 도구 호출 수, 전체/탐색/HTML 시간, 실제 쓰인 모델과 Claude Code 버전 |
| `score.json` | 정답 비교 (정답 적중률, 예측 적중률, 상위3 적중, 모듈 재현율, 놓친 파일) |
| `warnings.json` | 모델·버전 불일치, 시각 기록 누락 등 |
| `transcript.json` | 실행 전체 기록 |
| `prompt.md`, `issue.md`, `meta.json` | 실제로 준 지시문과 이슈, 실행 조건 |

`runs/actions-v1/runs.csv`(실행별), `comparison.csv`(KB 없음 대비 차이 중앙값, 개선/악화/동일 건수, 전체와 c10 제외)는 매 실행 뒤 자동으로 갱신됩니다.

## 예비 측정과 다른 점
- 토큰에 캐시 읽기·생성이 나뉘어 들어갑니다. 예비 측정의 토큰과 직접 비교하지 않습니다.
- 셸 명령은 `date`, `neighbors.py` 만 허용합니다. 검색은 Grep/Glob 도구로 합니다.
