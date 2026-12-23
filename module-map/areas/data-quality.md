# 영역: data-quality

Test cases, suites, definitions, results, incidents, profiles.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 10개 (폴더 전체 201개): DataQualityDimensionRepository.java, EntityProfileRepository.java, TestCaseDefinitionConformance.java, TestCaseDimensionResultRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestCaseThresholdValidator.java, TestDefinitionRepository.java, TestSuiteRepository.java
- 이어진 모듈: schema:type, schema:tests, service:search, service:util

## service:resources/dqtests
데이터 품질 REST 리소스. TestCaseResource, TestSuiteResource, TestDefinitionResource, TestCaseResultResource, TestCaseResolutionStatusResource 와 DataQualityDimensionResource 와 Mapper 를 담는다.
- 파일 14개
- 이어진 모듈: schema:tests, service:jdbi3, service:security/policyevaluator, schema:type

## service:resources/entityProfiles
엔티티 프로파일 데이터 REST API. EntityProfileResource 가 ID 나 이름으로 프로파일 데이터를 추가·조회·삭제하고 전체 목록을 반환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityProfileResource.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, schema:type, service:resources

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 2개 (폴더 전체 93개): OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java
- 이어진 모듈: service:jdbi3, schema:tests, schema:type, service:

## service:util/incidentSeverityClassifier
인시던트 심각도 분류기. IncidentSeverityClassifierInterface가 구현체를 만들고 LogisticRegressionIncidentSeverityClassifier가 softmax로 심각도를 예측한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IncidentSeverityClassifierInterface.java, LogisticRegressionIncidentSeverityClassifier.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:
