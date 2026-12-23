# 영역: queries-usage-metrics

Queries, usage, metrics.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 7개 (폴더 전체 201개): MetricGroupRepository.java, MetricObservabilityBuilder.java, MetricRepository.java, QueryCostRepository.java, QueryDomainInheritance.java, QueryRepository.java, UsageRepository.java
- 이어진 모듈: schema:type, schema:entity/data, service:util, service:

## service:resources/metrics
메트릭 REST API. MetricResource 가 메트릭 CRUD와 계층, 자산 목록을, MetricGroupResource 가 메트릭 그룹과 구성원 추가를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricResource.java); 이름은 그대로
- 이어진 모듈: schema:type, schema:api/data, service:jdbi3, schema:entity/data

## service:resources/query
쿼리 REST API. QueryResource 가 저장된 쿼리의 목록·조회·생성·수정·팔로워를 처리하고 QueryCostResource 가 쿼리 비용 기록과 집계를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(QueryCostResource.java, QueryResource.java); 새 이름: dropUnviewableGroups, queryIdOf, prepareCreateOrUpdateAuthorization, authorizeCreateOrUpdate, patchInternal, patchMayChangeQueryTargets, authorizePatchedQueryTargets, changedQueryTargets, onlyInFirst, sameAsset, authorizeQueryTargets
- 이어진 모듈: schema:type, service:jdbi3, service:security/policyevaluator, schema:entity/data

## service:resources/usage
엔티티 사용량(Usage)을 기록하고 조회하는 REST API. UsageResource 가 ID 나 이름 기준으로 사용 통계를 저장하며 교착 상태 재시도와 백분위 계산을 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UsageResource.java); 이름은 그대로
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3
