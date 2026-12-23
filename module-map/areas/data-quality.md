# 영역: data-quality

Test cases, suites, definitions, results, incidents, profiles.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 7개 (폴더 전체 142개): EntityProfileRepository.java, TestCaseDimensionResultRepository.java, TestCaseRepository.java, TestCaseResolutionStatusRepository.java, TestCaseResultRepository.java, TestDefinitionRepository.java, TestSuiteRepository.java
- 이어진 모듈: schema:type, schema:tests, service:util, service:resources/dqtests

## service:resources/dqtests
(설명 없음)
- 파일 11개
- 이어진 모듈: schema:tests, service:jdbi3, service:security/policyevaluator, service:security

## service:resources/entityProfiles
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, schema:type, service:resources

## service:util
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 85개): OrphanTestCaseCleanup.java, OrphanTestCaseRelationshipCleanup.java
- 이어진 모듈: service:jdbi3, schema:tests, schema:type, service:

## service:util/incidentSeverityClassifier
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:
