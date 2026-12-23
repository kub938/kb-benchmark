# 영역: queries-usage-metrics

Queries, usage, metrics.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 4개 (폴더 전체 142개): MetricRepository.java, QueryCostRepository.java, QueryRepository.java, UsageRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, service:

## service:resources/metrics
지표(Metric) REST API. MetricResource 가 지표의 목록·조회·생성·일괄 갱신과 CSV 내보내기·가져오기를 처리하고 MetricMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/query
쿼리 REST API. QueryResource 가 저장된 쿼리의 목록·조회·생성·수정·팔로워를 처리하고 QueryCostResource 가 쿼리 비용 기록과 집계를 제공한다.
- 파일 4개
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, schema:entity/data, schema:type

## service:resources/usage
엔티티 사용량(Usage)을 기록하고 조회하는 REST API. UsageResource 가 ID 나 이름 기준으로 사용 통계를 저장하며 교착 상태 재시도와 백분위 계산을 한다.
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3
