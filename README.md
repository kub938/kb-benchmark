# kb-benchmark

이슈 설명 HTML을 자동으로 만들 때 **Knowledge Base(KB)가 토큰, 시간, 정확도를 개선하는지** 비교하는 실험입니다.
대상 코드는 OpenMetadata(Java + React + Python)이고, 실제로 해결된 버그 이슈 10건을 사용합니다.

## 구성
| 위치 | 내용 |
|---|---|
| `case/c1` ~ `case/c10` 브랜치 | 각 이슈의 수정 직전 코드. 기존 KB 문서를 지웠고 원본 히스토리는 없음 |
| `issues/` | 이슈 본문. 원문을 증상만 남겨 다시 쓴 것 (원인, 파일명 제거) |
| `protocol/` | 분석 규칙(`run.md`)과 이슈 설명 스킬 |
| `data/cases.json` | 케이스별 이슈 번호, 수정 직전 커밋, 정답 커밋 |
| `data/truth.json` | 정답 파일 목록 |
| `data/baseline/` | KB 없음 결과 (HTML, 예측 파일, 시각, 토큰) |
| `scripts/` | 스냅샷 정리, 정답 생성, 채점 |

`main` 에는 정답이 있으므로 분석할 때는 `case/*` 브랜치만 체크아웃합니다.

## KB 도입 전 결과 (10건, 각 1회)
| 토큰 | 도구 호출 | 시간 | 재현율 | 정밀도 | 상위 3개 적중 | 모듈 재현율 |
|---|---|---|---|---|---|---|
| 21.5만 | 21.7회 | 112초 | 50.6% | 52.4% | 21/30 | 57.8% |

다시 계산: `python3 scripts/score.py data/baseline`

## 지운 것
`CLAUDE.md` `AGENTS.md` `GEMINI.md` `ARCHITECTURE.md` `DEVELOPER.md` (모든 폴더), `.claude/` `.agents/` `.gitar/` `.github/` `.cursor/` `skills/` `docs/` `openspec/`, 루트의 README 외 `.md`

하위 폴더의 개별 문서(예: `CACHE_USAGE.md`, UI의 `DEVELOPER_HANDBOOK.md`, UI `specs/`)는 남아 있습니다. 측정할 때의 코드와 똑같이 보존한 것입니다.

## 정답 기준
실제 수정 커밋에서 바뀐 기존 소스 파일. 테스트, 목, 번역, 생성 코드, 샘플 데이터, 새로 추가된 파일, 주석만 바뀐 파일은 제외합니다. 언어별로 중복되는 인덱스 매핑은 `en` 만 셉니다.

## 알려진 한계
- 케이스마다 1회 측정이라 우연한 차이를 구분할 수 없음
- 토큰은 합계만 있음 (입력, 출력, 캐시 구분 없음). GitHub Actions 가 아니라 서브에이전트로 실행
- c1 은 HTML 작성이 탐색 시간에 섞여 전체 시간만 유효. c1, c4 는 "단계별 별도 호출" 규칙을 넣기 전에 실행
- c10(#30304)은 이슈 본문에 원인 단서가 없어 KB 평가에 맞지 않음. 전체 10건과 c10 을 뺀 9건을 함께 보고
- 원인 일치 여부는 정답을 아는 상태에서 Claude 가 판정

## 출처
`case/*` 브랜치의 코드는 [OpenMetadata](https://github.com/open-metadata/OpenMetadata)에서 가져와 일부 파일을 삭제한 것입니다. 라이선스는 각 브랜치의 `LICENSE`, `NOTICE` 를 따릅니다.
