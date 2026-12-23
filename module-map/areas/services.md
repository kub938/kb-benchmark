# 영역: services

Service entities and their connection schemas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 17개 (폴더 전체 142개): APIServiceRepository.java, DashboardServiceRepository.java, DatabaseServiceRepository.java, DriveServiceRepository.java, LLMServiceRepository.java, McpServiceRepository.java, MessagingServiceRepository.java, MetadataServiceRepository.java, MlModelServiceRepository.java, PipelineServiceRepository.java, SearchServiceRepository.java, SecurityServiceRepository.java, ServiceEntityRepository.java, ServiceHealthProvider.java, ServicesOverviewRepository.java, ServicesOverviewRequest.java, StorageServiceRepository.java
- 이어진 모듈: schema:entity/services, schema:type, service:, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/services
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:type, service:secrets, service:security

## service:resources/services/apiservices
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3

## service:resources/services/connections
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, service:limits

## service:resources/services/dashboard
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/database
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/drive
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/ingestionpipelines
(설명 없음)
- 파일 5개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, service:util, service:monitoring

## service:resources/services/llm
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/mcp
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/messaging
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/metadata
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:, service:jdbi3

## service:resources/services/mlmodel
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/pipeline
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/searchIndexes
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3

## service:resources/services/security
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, schema:entity/services, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/services/storage
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils
