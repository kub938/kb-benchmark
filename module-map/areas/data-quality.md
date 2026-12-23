# 영역: data-quality

Test cases, suites, definitions, results, incidents, profiles.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 10개 (폴더 전체 187개): DataQualityDimensionRepository.java, EntityProfileRepository.java, TestCaseDefinitionConformance.java, TestCaseDimensionResultRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestCaseThresholdValidator.java, TestDefinitionRepository.java, TestSuiteRepository.java
- 이어진 모듈: schema:type, schema:tests, service:search, service:util

## service:resources/dqtests
데이터 품질 REST API. TestCaseResource, TestSuiteResource, TestDefinitionResource, TestCaseResultResource, 인시던트 상태, 품질 차원 리소스와 요청 매퍼를 둔다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(TestCaseResolutionStatusMapper.java, TestCaseResolutionStatusResource.java, TestCaseResource.java, TestCaseResultMapper.java, TestCaseResultResource.java, TestSuiteResource.java); 새 이름: withResolvedAssignee, assignedDetails, resolveAssignee, assigneeType, assigneeFqn, parseIncidentSeverities, requireIncidentSeverity, isSeverity, cursorForPage, authorizeExport, TestCaseExportQuery, toExportArgs 외 3개; 없어진 이름: resolveFilterEntityId, resolveOwnerFilterId
- 이어진 모듈: service:jdbi3, schema:tests, schema:type, service:security

## service:resources/entityProfiles
엔티티 프로파일 데이터 REST API. EntityProfileResource 가 ID 나 이름으로 프로파일 데이터를 추가·조회·삭제하고 전체 목록을 반환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityProfileResource.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, schema:type, service:resources

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 2개 (폴더 전체 92개): OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java
- 이어진 모듈: service:jdbi3, schema:tests, schema:type, service:

## service:util/incidentSeverityClassifier
인시던트 심각도 분류기. IncidentSeverityClassifierInterface가 구현체를 만들고 LogisticRegressionIncidentSeverityClassifier가 softmax로 심각도를 예측한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IncidentSeverityClassifierInterface.java, LogisticRegressionIncidentSeverityClassifier.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:
