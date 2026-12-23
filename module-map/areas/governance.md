# 영역: governance

Governance workflows, approvals, intake forms, rules.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:governance/workflows
(설명 없음)
- 파일 13개
- 이어진 모듈: service:jdbi3, service:governance/workflows/elements/nodes/automatedTask/impl, service:governance/workflows/elements/nodes/userTask/impl, service:governance/workflows/elements/nodes/automatedTask

## service:governance/workflows/elements
(설명 없음)
- 파일 6개
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows, service:governance/workflows/elements/triggers

## service:governance/workflows/elements/nodes/automatedTask
(설명 없음)
- 파일 10개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements, service:governance/workflows, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline
(설명 없음)
- 파일 5개
- 이어진 모듈: schema:metadataIngestion, service:governance/workflows, schema:entity/services/ingestionPipelines, service:governance/workflows/flowable/builders

## service:governance/workflows/elements/nodes/automatedTask/impl
(설명 없음)
- 파일 9개
- 이어진 모듈: service:governance/workflows, schema:type, service:governance/workflows/elements/nodes/automatedTask, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/runApp
(설명 없음)
- 파일 3개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:, service:exception

## service:governance/workflows/elements/nodes/automatedTask/sink
(설명 없음)
- 파일 5개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/nodes/automatedTask/sink/providers, openmetadata-spec/src/main/java/org/openmetadata/schema, service:

## service:governance/workflows/elements/nodes/automatedTask/sink/providers
(설명 없음)
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask/sink, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:governance/workflows/elements/nodes/automatedTask/sinkConfig

## service:governance/workflows/elements/nodes/endEvent
(설명 없음)
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements, service:governance/workflows/flowable, service:governance/workflows/flowable/builders, schema:governance/workflows

## service:governance/workflows/elements/nodes/gateway
(설명 없음)
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements, service:governance/workflows/flowable/builders, schema:governance/workflows, schema:governance/workflows/elements/nodes/gateway

## service:governance/workflows/elements/nodes/startEvent
(설명 없음)
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements, service:governance/workflows/flowable/builders, schema:governance/workflows, schema:governance/workflows/elements/nodes/startEvent

## service:governance/workflows/elements/nodes/userTask
(설명 없음)
- 파일 3개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements/nodes/userTask/impl, schema:type, service:governance/workflows

## service:governance/workflows/elements/nodes/userTask/helper
(설명 없음)
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements/nodes/userTask, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:governance/workflows/elements/nodes/userTask/impl
(설명 없음)
- 파일 8개
- 이어진 모듈: service:governance/workflows, schema:type, service:governance/workflows/elements/nodes/userTask, service:jdbi3

## service:governance/workflows/elements/triggers
(설명 없음)
- 파일 3개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:governance/workflows/elements, service:governance/workflows/elements/triggers/impl

## service:governance/workflows/elements/triggers/impl
(설명 없음)
- 파일 2개
- 이어진 모듈: service:governance/workflows/elements/triggers, schema:type, service:governance/workflows, service:search

## service:governance/workflows/flowable
(설명 없음)
- 파일 3개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements, schema:governance/workflows, service:governance/workflows/elements/nodes/endEvent

## service:governance/workflows/flowable/builders
(설명 없음)
- 파일 14개
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, service:governance/workflows/elements/nodes/userTask, service:governance/workflows/elements/triggers, service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

## service:governance/workflows/flowable/sql
(설명 없음)
- 파일 3개
- 이어진 모듈: service:governance/workflows

## service:governance/workflows/util
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type, common/src/main/java/org/openmetadata/common/utils, service:governance/workflows/elements/nodes/automatedTask/impl

## service:jdbi3
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 142개): WorkflowDefinitionRepository.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- 이어진 모듈: service:governance/workflows, service:resources/governance, schema:governance/workflows, service:

## service:resources/governance
(설명 없음)
- 파일 6개
- 이어진 모듈: service:jdbi3, service:resources, service:security/policyevaluator, service:

## service:rules
(설명 없음)
- 파일 4개
- 이어진 모듈: schema:type, service:jdbi3, common/src/main/java/org/openmetadata/common/utils, service:

## service:util
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 85개): IntakeFormUtil.java, IntakeFormValidator.java
- 이어진 모듈: service:jdbi3, common/src/main/java/org/openmetadata/common/utils, schema:governance, service:
