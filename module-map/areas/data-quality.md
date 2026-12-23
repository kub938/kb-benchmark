# 영역: data-quality

Test cases, suites, definitions, results, incidents, profiles.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 7개 (폴더 전체 142개): EntityProfileRepository.java, TestCaseDimensionResultRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java
- 이어진 모듈: schema:type, schema:tests, service:util, service:resources/dqtests

## service:resources/dqtests
데이터 품질 테스트 REST API. TestCaseResource, TestSuiteResource, TestDefinitionResource 와 테스트 결과, 사건 해결 상태(TestCaseResolutionStatusResource)를 다룬다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TestCaseResource.java, TestCaseResultResource.java); 이름은 그대로
- 이어진 모듈: schema:tests, service:jdbi3, service:security/policyevaluator, service:security

## service:resources/entityProfiles
엔티티 프로파일 데이터 REST API. EntityProfileResource 가 ID 나 이름으로 프로파일 데이터를 추가·조회·삭제하고 전체 목록을 반환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, schema:type, service:resources

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 2개 (폴더 전체 85개): OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java
- 이어진 모듈: service:jdbi3, schema:tests, schema:type, service:

## service:util/incidentSeverityClassifier
인시던트 심각도 분류기. IncidentSeverityClassifierInterface가 구현체를 만들고 LogisticRegressionIncidentSeverityClassifier가 softmax로 심각도를 예측한다.
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:
