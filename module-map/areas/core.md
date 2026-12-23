# 영역: core

The entity framework and server wiring every entity goes through: a change here can break any IT, so it runs the full suite.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## common/src/main/java/org/openmetadata/annotations
생성되는 Java 클래스에 Deprecated, MaskedField, ExposedField, PasswordField 어노테이션을 붙이는 jsonschema2pojo 어노테이터와 Jackson introspector 모음.
- 파일 10개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, common/src/main/java/org/openmetadata/annotations/utils, service:secrets, service:secrets/masker

## common/src/main/java/org/openmetadata/annotations/utils
클래스 필드에 특정 어노테이션이 있는지 검사하는 AnnotationChecker. checkIfAnyClassFieldsHasAnnotation 과 isExposedFieldPresent 를 제공한다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/annotations

## common/src/main/java/org/openmetadata/common/utils
공통 유틸리티 CommonUtil. 클래스패스 리소스 색인(getResources, getClasspathResourceIndex)과 날짜 오프셋 계산, 날짜 범위 확인을 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:util, service:search/elasticsearch, service:search/opensearch

## service:
(설명 없음)
- 이 영역의 파일 9개 (폴더 전체 10개): Entity.java, FunctionList.java, JsonPatchMessageBodyReader.java, JsonPatchProvider.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, OpenMetadataApplicationConfigHolder.java, ResourceRegistry.java, TypeRegistry.java
- 이어진 모듈: service:jdbi3, service:search/indexes, service:util, service:resources/ai

## service:exception
(설명 없음)
- 파일 32개
- 이어진 모듈: service:jdbi3, service:util, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, service:security/auth

## service:initialization
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:lock

## service:jdbi3
(설명 없음)
- 이 영역의 파일 26개 (폴더 전체 142개): AssetRepository.java, BoundedListFilter.java, BulkExecutor.java, CollectionDAO.java, DaoListFilter.java, DeadlockRetry.java, DeletionLock.java, DeletionLockDAO.java, DeletionLockMapper.java, EntityCacheRepair.java, EntityDAO.java, EntityProfileRepository.java, EntityRelationshipRepository.java, EntityRepository.java, EntityTimeSeriesDAO.java, EntityTimeSeriesRepository.java, Filter.java, HikariCPDataSourceFactory.java, ListFilter.java, ReadBundle.java, ReadBundleContext.java, ReadPlan.java, ReadPlanBuilder.java, ReadPlanner.java, ReadPrefetchKey.java, Repository.java
- 이어진 모듈: schema:type, service:util, schema:entity/data, service:

## service:jdbi3/locator
(설명 없음)
- 파일 8개
- 이어진 모듈: service:jdbi3, service:jobs, service:migration/utils, service:util

## service:lock
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:exception, service:initialization

## service:mapper
(설명 없음)
- 파일 3개
- 이어진 모듈: service:resources/ai, service:resources/dqtests, service:resources/databases, service:resources/drives

## service:resources
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 5개): Collection.java, CollectionRegistry.java, EntityResource.java, EntityTimeSeriesResource.java
- 이어진 모듈: service:resources/ai, service:util, service:resources/dqtests, schema:type

## service:resources/filters
(설명 없음)
- 파일 2개
- 이어진 모듈: service:util, service:, service:monitoring, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:util
(설명 없음)
- 이 영역의 파일 11개 (폴더 전체 85개): DIContainer.java, EntityETag.java, EntityFieldUtils.java, EntityHierarchyList.java, EntityRelationshipCleanup.java, EntityRelationshipCleanupUtil.java, EntityUtil.java, EntityWithType.java, FullyQualifiedName.java, JsonPatchUtils.java, RestUtil.java
- 이어진 모듈: service:jdbi3, schema:type, service:resources/dqtests, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## service:util/jdbi
(설명 없음)
- 파일 14개
- 이어진 모듈: service:jdbi3, service:util, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/relationshipcleanup
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, service:util, schema:type, service:

## openmetadata-spec/src/main/java/org/openmetadata/schema
(설명 없음)
- 파일 16개
- 이어진 모듈: service:jdbi3, schema:type, service:security/policyevaluator, service:util

## openmetadata-spec/src/main/java/org/openmetadata/schema/entity/ai
(설명 없음)
- 파일 1개
- 이어진 모듈: service:resources/ai

## openmetadata-spec/src/main/java/org/openmetadata/schema/exception
(설명 없음)
- 파일 1개
- 이어진 모듈: service:formatter/entity, service:util, openmetadata-service/src/main/java/org/openmetadata/csv, service:audit

## openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows/elements, schema:governance/workflows/elements/triggers, service:migration/utils/v190

## openmetadata-spec/src/main/java/org/openmetadata/schema/utils
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, service:secrets/converter, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:util

## openmetadata-spec/src/main/java/org/openmetadata/sdk
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, service:resources/apps, service:clients/pipeline, service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

## openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
(설명 없음)
- 파일 14개
- 이어진 모듈: service:exception, service:search/elasticsearch, service:search/opensearch, service:jdbi3

## openmetadata-spec/src/main/java/org/openmetadata/search
(설명 없음)
- 파일 2개
- 이어진 모듈: service:search, service:apps/bundles/searchIndex, service:search/elasticsearch, service:search/opensearch

## openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, schema:entity/services/ingestionPipelines, common/src/main/java/org/openmetadata/common/utils, service:clients/pipeline

## openmetadata-spec/src/main/java/org/openmetadata/service/logstorage
(설명 없음)
- 파일 1개
- 이어진 모듈: service:logstorage, service:jdbi3, service:resources/services/ingestionpipelines
