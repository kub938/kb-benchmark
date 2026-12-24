# 모듈 관계도

OpenMetadata 코드의 모듈과 파일이 서로 어떻게 이어지는지 그린 지도입니다.

**[움직이는 관계도 열기](https://kub938.github.io/kb-benchmark/module-map/)** · 점을 누르면 영역, 모듈, 파일 순서로 들어가고, 이어진 파일을 여러 단계까지 따라갈 수 있습니다. 아래 그림을 눌러도 열립니다.

<a href="https://kub938.github.io/kb-benchmark/module-map/"><picture><source media="(prefers-color-scheme: dark)" srcset="img/all-dark.png"><img src="img/all-light.png" alt="기능 영역 95개와 영역 사이의 연결" width="100%"></picture></a>

| 기능 영역 | 모듈 (코드 폴더) | 코드 파일 | 파일 사이의 연결 |
|---:|---:|---:|---:|
| 95 | 1,546 | 5,114 | 40,659 |

첫 테스트 이슈인 c3의 코드(2026년 8월) 기준입니다.

## 안으로 들어가면

**영역을 누르면** 그 안의 모듈이 보입니다. 빈 점은 연결이 많은 바깥 영역입니다. (예: `search`)

<a href="https://kub938.github.io/kb-benchmark/module-map/"><picture><source media="(prefers-color-scheme: dark)" srcset="img/area-dark.png"><img src="img/area-light.png" alt="search 영역의 모듈과 연결" width="100%"></picture></a>

**파일을 누르면** 바로 이어진 파일이 퍼집니다. (예: `RBACConditionEvaluator.java`, 1단계 18개)

<a href="https://kub938.github.io/kb-benchmark/module-map/"><picture><source media="(prefers-color-scheme: dark)" srcset="img/file-dark.png"><img src="img/file-light.png" alt="RBACConditionEvaluator.java 와 바로 이어진 파일 18개" width="100%"></picture></a>

**2단계까지 보면** 1,184개로 늘어납니다. 그래서 이슈를 분석할 때는 고른 모듈에 바로 이어진 파일만 후보로 줍니다. 3단계는 3,057개입니다.

<a href="https://kub938.github.io/kb-benchmark/module-map/"><picture><source media="(prefers-color-scheme: dark)" srcset="img/two-dark.png"><img src="img/two-light.png" alt="RBACConditionEvaluator.java 에서 2단계까지 이어진 파일" width="100%"></picture></a>

## 만든 방법

1. **코드 파일을 모두 읽습니다.** 테스트와 자동 생성 코드는 뺍니다. 파일이 든 폴더 하나가 모듈 하나입니다.
2. **파일끼리의 연결을 찾습니다.** 스크립트가 계산하고 Claude는 쓰지 않습니다. 개수를 제한하지 않습니다.

   | 연결 | 개수 | 뜻 |
   |---|---:|---|
   | 참조 | 28,836 | import, 클래스 이름 |
   | 스키마 | 10,929 | 같은 데이터 정의를 씀 |
   | 호출 | 636 | 이름 없이 부르는 Java 호출 |
   | API | 204 | 화면의 요청과 서버 주소 |
   | 짝 구현 | 54 | Elasticsearch와 OpenSearch |

   호출은 이슈를 처리할 때 그 코드로 계산해 더합니다. 그래서 저장된 `graph.json`에는 없고, 위 숫자와 그림에는 들어 있습니다.
3. **공식 기능 영역으로 묶습니다.** OpenMetadata 팀이 저장소에 둔 대응표를 따릅니다. 95개 중 55개가 공식 영역이고 파일의 71%가 들어갑니다. 나머지는 폴더 이름을 그대로 썼습니다.
4. **Claude가 모듈마다 설명을 씁니다.** 이슈는 보여 주지 않고 파일·함수 이름과 주석을 줬습니다. 9개 이슈의 코드를 합쳐 2,622개입니다.
5. **검사하고 저장합니다.** 설명을 쓸 때의 코드 상태도 남겨, 나중에 바뀌었는지 알 수 있습니다.

## 폴더

| 위치 | 내용 |
|---|---|
| [`module-map/AREAS.md`](../../module-map/AREAS.md) | 영역 목록 |
| [`module-map/areas/`](../../module-map/areas) | 영역별 모듈 설명 (예: [search](../../module-map/areas/search.md)) |
| [`module-map/modules/`](../../module-map/modules) | 모듈별 파일과 이어진 파일 |
| `module-map/graph.json` | 연결 전체 |
| `module-map/notes.json` | 설명 원본과 코드 상태 |
| `docs/module-map/` | 움직이는 관계도의 HTML과 데이터 |

## 얼마나 믿을 수 있는지

| 확인한 것 | 결과 |
|---|---|
| 화면 import를 dependency-cruiser와 대조 (c9 코드) | 26,727개 중 놓친 것 0개 |
| Java 호출을 codebase-memory-mcp와 대조 (c9 코드) | 13,460개 중 981개를 놓쳐, 타입으로 확인된 905개를 더함 |
| 모듈 설명 20개를 코드 앞부분과 대조 | 틀린 것 0개 |
| 설명에 나온 이름 약 2,900개가 그 폴더의 코드에 있는지 | 없는 이름 9개 |

- 이벤트 이름이나 설정 문자열로 이어지는 연결은 찾지 못합니다.
- 모듈 설명은 대부분 이름과 주석을 보고 쓴 것이라 세부 동작까지 담고 있지는 않습니다.
- 이 문서의 숫자와 그림, 움직이는 화면은 처음 상태(`map-base` 브랜치) 기준이며 자동으로 바뀌지 않습니다. `main`의 `module-map/`은 실제 이슈를 분석할 때마다 갱신됩니다. 테스트에서 쌓이는 설명은 `map-test-r1` 같은 회차별 브랜치에 저장됩니다.
