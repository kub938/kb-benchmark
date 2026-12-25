## 문제

`POST /api/v1/rdf/insights/recompute-centrality` 와 `POST /api/v1/rdf/insights/recompute-communities` 는 계산한 결과를 Fuseki 에 쓰지 못해도 200 과 계산 결과(`Result`)를 돌려준다. 쓰기가 거절되거나 시간 초과가 나도 호출한 쪽은 알 수 없고, 저장소에는 이전 값이 남는다. 점검 때문에 쓰기가 막힌 경우에도 다른 RDF 쓰기 API 와 달리 503 + `Retry-After` 가 나오지 않는다.

## 문제 원인

원인은 두 곳이고 서로 독립이다(같은 패턴이 두 클래스에 복제돼 있다).

1. **저장 실패를 삼킴** — `persistScores` / `persistCommunities` 가 `repository.executeSparqlUpdate(...)` 의 예외를 `catch (Exception e)` 로 잡아 `LOG.error` 만 하고 다시 던지지 않는다 (`CentralityComputation.java:166-170`, `CommunityComputation.java:226-230`). 두 메서드는 `void` 라서 호출자(`computeAndPersist`)가 실패를 알 방법도 없고, 곧바로 `new Result(...)` 를 만들어 반환한다 (`CentralityComputation.java:63-64`, `CommunityComputation.java:62-68`). 이 `Result` 는 점수 개수·커뮤니티 개수일 뿐 저장 성공 여부를 담지 않는다.
2. **그 결과 503 매핑도 못 탐** — 하위 저장소는 점검/저하 디스크 때문에 쓰기를 막으면 `RdfStorageMaintenanceException` 을 풀어서 던진다 (`JenaFusekiStorage.java:1126-1136`, `executeSparqlUpdate` 의 `rethrowIfHeldBack` 호출 `:1927`). 이 예외는 `RdfStorageMaintenanceExceptionMapper` 가 503 + `Retry-After` 로 바꾼다 (`exception/RdfStorageMaintenanceExceptionMapper.java:28-34`). 그러나 1번의 `catch (Exception e)` 가 이 예외까지 삼켜 매퍼에 닿지 않는다.

참고: 같은 `catch` 패턴이 읽기 쪽(`extractGraph`, `CentralityComputation.java:91-97`, `CommunityComputation.java:101-108`)에도 있다. 읽기 실패는 빈 그래프로 취급돼 "엔티티 없음 → 건너뜀" 으로 처리된다. 이슈 범위는 쓰기(저장)이지만 같은 성격이라 함께 볼 만하다(추정).

## 결과

관리자가 인사이트를 갱신했다고 믿지만 `om:insights/centrality/...`, `om:insights/communities/...` 그래프에는 이전 값이 그대로 남는다. `/insights/important`, `/insights/communities` 조회는 오래된 데이터를 반환하며, 자동화·스케줄러가 응답 코드로 재시도할 근거도 없다.

## 모듈 관계

- RdfResource.recomputeCentrality → RdfInsightsService.recomputeCentrality: 호출, 예외를 잡지 않고 `Response.ok(...)` 로 감쌈 (`RdfResource.java:443-453`)
- RdfResource.recomputeCommunities → RdfInsightsService.recomputeCommunities: 호출, 동일하게 `Response.ok(...)` (`RdfResource.java:468-480`)
- RdfInsightsService.recomputeCentrality → CentralityComputation.computeAndPersist: 호출 (`RdfInsightsService.java:33-35`)
- RdfInsightsService.recomputeCommunities → CommunityComputation.computeAndPersist: 호출 (`RdfInsightsService.java:37-39`)
- CentralityComputation.persistScores → RdfRepository.executeSparqlUpdate: 호출, 예외 삼킴 [이슈 지점]
- CommunityComputation.persistCommunities → RdfRepository.executeSparqlUpdate: 호출, 예외 삼킴 [이슈 지점]
- RdfRepository.executeSparqlUpdate → RdfStorageInterface.executeSparqlUpdate(JenaFusekiStorage): 위임 (`RdfRepository.java:3996-4002`)
- JenaFusekiStorage.executeSparqlUpdate → RdfStorageMaintenanceException: 점검/저디스크면 풀어서 던짐, 그 외는 `RuntimeException("Failed to execute SPARQL update")` (`JenaFusekiStorage.java:1919-1934`)
- RdfStorageMaintenanceException → RdfStorageMaintenanceExceptionMapper: JAX-RS 가 503 + `Retry-After` 로 변환 (`:28-34`)

## 동작 흐름

1. 관리자가 `POST /insights/recompute-centrality?entityType=table` 호출 → `authorizer.authorizeAdmin` 통과.
2. `RdfInsightsService.recomputeCentrality` → `CentralityComputation.computeAndPersist("table")`.
3. `extractGraph` 가 Fuseki 에서 SELECT 로 그래프를 읽는다 (읽기는 정상).
4. `PageRank.compute` 로 점수를 계산한다.
5. `persistScores` 가 `WITH <graph> DELETE ... ; INSERT DATA ...` 업데이트를 만들어 `repository.executeSparqlUpdate` 로 보낸다.
6. Fuseki 가 쓰기를 거절/시간 초과/점검 중 → `JenaFusekiStorage` 가 예외 발생(점검이면 `RdfStorageMaintenanceException`, 아니면 `RuntimeException`).
7. `persistScores` 의 `catch (Exception e)` 가 예외를 잡고 `LOG.error("Failed to persist centrality scores ...")` 만 남긴다. [증상 발생]
8. `computeAndPersist` 가 `new Result(safeType, scores.size(), iterations, converged)` 를 반환 → 리소스가 `Response.ok(result)` 로 200 응답. [증상 발생]
9. communities API 도 `persistCommunities` 에서 같은 방식으로 `LOG.error("Failed to persist communities ...")` 후 200.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights/CentralityComputation.java
- 종류: 서비스(계산 드라이버)
- 역할: Fuseki 에서 그래프를 읽어 PageRank 를 돌리고 점수를 `om:insights/centrality/{type}` 그래프에 다시 쓴다.
- 입력: `entityType`
- 동작: extract → compute → persist. persist 는 SPARQL UPDATE 한 건을 전송한다.
- 출력: `Result(entityType, nodesScored, iterations, converged)` — 저장 성공 여부는 없음.
- 이슈 관계: **고칠 곳**. 저장 예외를 삼킨다.

```
166    try {
167      repository.executeSparqlUpdate(update.toString());
168    } catch (Exception e) {
169      LOG.error("Failed to persist centrality scores for {}", classLocalName, e);
170    }
```
(166-170 전체가 문제: 예외를 로그만 남기고 버림. `computeAndPersist` 는 `:63` 에서 `persistScores` 호출 후 `:64` 에서 곧바로 성공 `Result` 반환.)

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights/CommunityComputation.java
- 종류: 서비스(계산 드라이버)
- 역할: Louvain 커뮤니티를 계산해 `om:insights/communities/{graphType}/{type}` 그래프에 저장한다.
- 입력: `entityType`, `graphType`
- 동작: extract → compute → persist. 구조가 Centrality 와 동일.
- 출력: `Result(entityType, graphType, communities, membersTotal, modularity)`.
- 이슈 관계: **고칠 곳**.

```
226    try {
227      repository.executeSparqlUpdate(update.toString());
228    } catch (Exception e) {
229      LOG.error("Failed to persist communities for {} / {}", classLocalName, graphType, e);
230    }
```

### openmetadata-service/src/main/java/org/openmetadata/service/resources/rdf/RdfResource.java
- 종류: REST 리소스
- 역할: 인사이트 재계산 엔드포인트 제공.
- 입력: `entityType`(, `graphType`)
- 동작: 관리자 인가 후 서비스 호출 결과를 그대로 `Response.ok` 로 감싼다. 어디서도 예외 변환이 없고, 의존하는 것은 전역 ExceptionMapper 뿐이다.
- 출력: 200 + Result.
- 이슈 관계: 직접 원인은 아니나 OpenAPI 응답 설명에 500/503(저장 실패) 이 없다. 503 은 "RDF service not enabled" 로만 적혀 있다 (`:441`, `:466`).

```
451    authorizer.authorizeAdmin(securityContext);
452    return Response.ok(insightsService().recomputeCentrality(entityType)).build();
```

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights/RdfInsightsService.java
- 종류: 서비스 파사드
- 역할: 리소스와 Computation 클래스 사이의 얇은 위임 계층.
- 이슈 관계: 변경 불필요할 가능성이 높음(위임만 함, `:33-39`).

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/RdfRepository.java
- 종류: 저장소 파사드
- 역할: `executeSparqlUpdate` 가 비활성 시 `IllegalStateException("RDF not enabled")`, 아니면 storage 에 위임 (`:3996-4002`).
- 이슈 관계: 전제. 예외를 그대로 전달하므로 호출자가 잡지 않으면 위로 전파된다.

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/storage/JenaFusekiStorage.java
- 종류: 저장소 구현
- 역할: `executeSparqlUpdate` 가 서킷브레이커 확인 → 쓰기 실행 → 실패 시 변환.
- 이슈 관계: 전제. 점검/저디스크는 `RdfStorageMaintenanceException` 으로 풀어 던지고(`:1927`), 그 외는 `RuntimeException` 으로 감싸 던진다(`:1932`).

```
1926    } catch (Exception e) {
1927      rethrowIfHeldBack(e);
1928      LOG.error("Failed to execute SPARQL update on Fuseki", e);
...
1932      throw new RuntimeException("Failed to execute SPARQL update", e);
```

### openmetadata-service/src/main/java/org/openmetadata/service/exception/RdfStorageMaintenanceExceptionMapper.java
- 종류: ExceptionMapper
- 역할: `RdfStorageMaintenanceException` → 503 + `Retry-After`(최소 1초).
- 이슈 관계: 기대 동작(503)을 이미 구현. Computation 이 예외를 전파하기만 하면 자동으로 적용된다.

### openmetadata-service/src/test/java/org/openmetadata/service/rdf/insights/CentralityComputationTest.java, CommunityComputationTest.java
- 종류: 테스트
- 이슈 관계: `executeSparqlUpdate` 를 mock 으로 검증하는 기존 테스트(`CentralityComputationTest.java:125-200`). 저장 실패 시 예외 전파 테스트 추가 대상.

## 추가로 확인할 점

- 일반 쓰기 실패(`RuntimeException("Failed to execute SPARQL update")`)를 어떤 HTTP 코드로 내릴지: 이 예외는 전역 `CatalogGenericExceptionMapper` 로 가는 것으로 보이며(후보 목록 근거) 500 이 될 것으로 추정되나 매퍼 본문은 읽지 않았다.
- `RdfStorageCircuitOpenException` 이 어떤 상태 코드로 매핑되는지(매퍼 검색에서 `exception/`, `resources/` 아래에는 `RdfStorageMaintenanceExceptionMapper` 만 확인됨).
- `extractGraph` 의 읽기 실패 삼킴을 이번 수정 범위에 넣을지.
- 삭제(DELETE)와 삽입(INSERT DATA)을 한 요청으로 보내므로 실패 시 부분 적용이 되는지는 Fuseki 동작에 따름(미확인).

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights/CentralityComputation.java — PageRank 결과 저장, 예외 삼킴 지점
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights/CommunityComputation.java — Louvain 결과 저장, 예외 삼킴 지점
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights/RdfInsightsService.java — 리소스와 계산 클래스 연결
- openmetadata-service/src/main/java/org/openmetadata/service/resources/rdf/RdfResource.java — 두 POST 엔드포인트와 OpenAPI 응답 정의
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/RdfRepository.java — `executeSparqlUpdate` 위임
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/storage/JenaFusekiStorage.java — 쓰기 실패 변환, 점검 예외 재던짐
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/storage/RdfStorageMaintenanceException.java — 503 대상 예외
- openmetadata-service/src/main/java/org/openmetadata/service/exception/RdfStorageMaintenanceExceptionMapper.java — 503 + Retry-After 매핑
- openmetadata-service/src/test/java/org/openmetadata/service/rdf/insights/CentralityComputationTest.java — 기존 테스트
- openmetadata-service/src/test/java/org/openmetadata/service/rdf/insights/CommunityComputationTest.java — 기존 테스트
