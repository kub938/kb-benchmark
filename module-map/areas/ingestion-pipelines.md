# 영역: ingestion-pipelines

Ingestion pipelines, pipeline service clients, test connections, automations, ingestion logs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:clients/llm
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:search, schema:configuration

## service:clients/pipeline
(설명 없음)
- 파일 3개
- 이어진 모듈: service:resources/apps, service:resources/system, openmetadata-spec/src/main/java/org/openmetadata/sdk, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:clients/pipeline/airflow
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:exception, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:clients/pipeline/config
(설명 없음)
- 파일 2개
- 이어진 모듈: service:clients/pipeline/config/types, schema:metadataIngestion, service:clients/pipeline/k8s, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:clients/pipeline/config/types
(설명 없음)
- 파일 11개
- 이어진 모듈: service:clients/pipeline/config, schema:metadataIngestion, schema:entity/services/ingestionPipelines, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:clients/pipeline/k8s
(설명 없음)
- 파일 7개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, schema:entity/services/ingestionPipelines, common/src/main/java/org/openmetadata/common/utils, service:clients/pipeline/config

## service:clients/pipeline/noop
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:entity/services/ingestionPipelines, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception, openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline

## service:jdbi3
(설명 없음)
- 이 영역의 파일 7개 (폴더 전체 142개): IngestionPipelineRepository.java, IngestionPipelineStatusParser.java, TestConnectionDefinitionRepository.java, WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- 이어진 모듈: service:governance/workflows, schema:type, service:util, service:

## service:logstorage
(설명 없음)
- 파일 3개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/service/logstorage, service:jdbi3, service:monitoring, openmetadata-spec/src/main/java/org/openmetadata/sdk

## service:logstorage/stream
(설명 없음)
- 파일 9개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:resources/services/ingestionpipelines, openmetadata-spec/src/main/java/org/openmetadata/sdk, common/src/main/java/org/openmetadata/common/utils

## service:monitoring
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 17개): IngestionProgressTracker.java, ServiceProgressStreamer.java
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, service:resources/services/ingestionpipelines, common/src/main/java/org/openmetadata/common/utils

## service:resources/automations
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, service:security, openmetadata-spec/src/main/java/org/openmetadata/schema, schema:entity/automations

## service:resources/services/connections
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:resources, service:limits

## service:resources/services/ingestionpipelines
(설명 없음)
- 파일 5개
- 이어진 모듈: schema:entity/services/ingestionPipelines, service:jdbi3, service:util, service:monitoring

## service:util
(설명 없음)
- 이 영역의 파일 5개 (폴더 전체 85개): IngestionPipelineBuilder.java, OpenMetadataConnectionBuilder.java, OrphanIngestionPipelineCleanup.java, PipelineStatusUtils.java, QueryRunnerMessage.java
- 이어진 모듈: service:jdbi3, schema:entity/services/ingestionPipelines, service:, service:secrets

## openmetadata-spec/src/main/java/org/openmetadata/sdk
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, service:resources/apps, service:clients/pipeline, service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

## openmetadata-spec/src/main/java/org/openmetadata/sdk/exception
(설명 없음)
- 파일 14개
- 이어진 모듈: service:exception, service:search/elasticsearch, service:search/opensearch, service:jdbi3
