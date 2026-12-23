# 영역: queries-usage-metrics

Queries, usage, metrics.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 142개): MetricRepository.java, QueryCostRepository.java, QueryRepository.java, UsageRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, service:

## service:resources/metrics
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/query
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:type, service:security/policyevaluator

## service:resources/usage
(설명 없음)
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3
