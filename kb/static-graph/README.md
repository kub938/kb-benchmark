# 정적 그래프 KB
코드의 import/참조 관계를 스크립트로 뽑아, AI가 고른 파일과 **연결된 파일을 추려서** 보여준다. LLM 토큰이 들지 않고 매번 새로 만들 수 있다.

1. `python3 build_graph.py <코드 폴더> graph.json`
2. `python3 neighbors.py <후보 파일> ...`

한계: API 호출(프론트-백엔드), JSON/SQL/설정 파일, 문자열로 이어지는 관계는 나오지 않는다.
