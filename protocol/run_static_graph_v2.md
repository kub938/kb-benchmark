이슈 설명 HTML을 만드는 작업입니다. CASE 값은 호출할 때 받은 값(c1~c10)입니다.

- 코드: cases/CASE/ (수정 전 스냅샷, git 히스토리 없음)
- 이슈 본문: issues/CASE.md
- 스킬: protocol/issue-explainer/SKILL.md, 템플릿: protocol/issue-explainer/assets/template.html
- KB(정적 그래프): kb/CASE/neighbors.py . 코드의 import/참조 관계를 뽑아 둔 것으로, 파일을 넣으면 연결된 파일을 추려서 보여준다.
- 저장소: open-metadata/OpenMetadata , 코드 링크 커밋: snapshot

규칙
- 위 경로와 결과 폴더 data/<조건>/CASE/ 밖의 파일은 읽거나 검색하지 않는다. 특히 다른 케이스 폴더, data/ 의 정답과 이전 결과는 금지.
- 웹, git, gh, 메모리, 다른 에이전트를 쓰지 않는다. 코드를 고치지 않는다.
- 검색 명령은 반드시 cases/CASE/ 를 대상으로 한다.

- 3, 4, 5, 6단계는 각각 별도 도구 호출로 실행한다. HTML 내용은 4단계(t1 기록)가 끝난 뒤에만 작성하기 시작한다.

순서
1. `mkdir -p data/<조건>/CASE; date +%s > data/<조건>/CASE/t0` 를 먼저 실행한다.
2. 이슈와 스킬을 읽고, 스킬의 1~3단계(연관 모듈 찾기, 동작 이해)를 한다.
2-1. 고칠 곳 후보가 정해지면 `python3 kb/CASE/neighbors.py <후보 파일 경로> ...` 를 실행한다 (저장소 루트 기준 경로, 한 번에 1~10개, 필요하면 여러 번).
   - 결과의 "후보 전체와 연결이 강한 파일 상위 20개" 하나하나에 대해, 이 이슈를 고칠 때 함께 바뀌어야 하는지 판단한다. 필요하면 코드를 읽는다.
   - 판단을 data/<조건>/CASE/review.json 에 쓴다: [{"file": "경로", "decision": "넣음|뺌", "reason": "한 문장"}, ...] (상위 20개 모두)
   - "넣음"으로 판단한 파일은 files 에 넣는다. graph.json 은 직접 읽지 않는다.
   - 그래프에는 API 호출, JSON/SQL 설정, 문자열로 이어지는 관계가 없으니 이런 연결은 직접 확인한다.
3. 탐색이 끝나면 data/<조건>/CASE/manifest.json 을 쓴다.
   { "cause": "원인 추정 2~4문장", "files": ["저장소 루트 기준 경로", ...] }
   - files 는 이 이슈를 해결하려면 수정해야 할 가능성이 높은 기존 소스 파일을 관련도 높은 순서로, 최대 20개. 테스트 파일은 뺀다.
   - "읽어볼 만한 파일"이 아니라 "고칠 곳"을 쓴다.
4. `date +%s > data/<조건>/CASE/t1` 을 실행한다.
   (review.json 은 3단계 전에 쓴다)
5. 스킬의 4단계대로 템플릿을 채워 data/<조건>/CASE/explain.html 을 쓴다. 5~6단계(docs 저장, 커밋, 댓글)는 하지 않는다.
6. `date +%s > data/<조건>/CASE/t2` 를 실행하고 "완료"라고만 답한다.
