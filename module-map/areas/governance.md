# 영역: governance

Governance workflows, approvals, intake forms, rules.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:governance
엔티티 상태 수명주기 정책. EntityLifecycle 이 단계와 허용되는 전이를 정의하고 EntityStatusAdapter 가 생성된 enum 을 전송용 코드로 변환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, service:governance/approval, service:governance/workflows/elements/nodes/automatedTask/impl, service:resources/context

## service:governance/approval
변경 요청 승인 거버넌스. ApprovalGate 가 승인 대상 편집을 가로채고 ChangeRequestService 가 변경 요청을 관리하며 ApprovalDecisionService, ChangeApplyService 가 결정 기록과 반영을 맡는다.
- 파일 22개
- 이어진 모듈: schema:governance/changeRequest, service:jdbi3, schema:type, service:

## service:governance/workflows
거버넌스 워크플로 실행 엔진. WorkflowHandler 가 Flowable 엔진을 초기화하고 WorkflowInstanceListener, WorkflowFailureListener 가 인스턴스 상태를 기록하며 WorkflowInstanceTerminator 가 종료한다.
- 파일 26개
- 이어진 모듈: service:jdbi3, service:governance/workflows/elements/nodes/automatedTask/impl, service:governance/workflows/elements/nodes/userTask/impl, service:governance/workflows/elements/nodes/automatedTask

## service:governance/workflows/elements
워크플로 요소의 공통 구조. NodeFactory 와 NodeFactoryRegistry 가 노드를, TriggerFactory 가 트리거를 만들고 Edge 가 노드를 잇는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(Edge.java, NodeFactory.java, TriggerFactory.java); 새 이름: excludedEntityTypes, runsOncePerBatch, isBatchSink
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows, service:governance/workflows/elements/triggers

## service:governance/workflows/elements/nodes/automatedTask
워크플로 자동 작업 노드 정의. SetEntityAttributeTask, CheckEntityAttributesTask, RollbackEntityTask, SinkTask 등이 Flowable 서비스 태스크와 예외 경계 이벤트를 워크플로에 추가한다.
- 파일 11개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements, service:governance/workflows, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline
수집 파이프라인을 만들고 실행하는 워크플로 노드. CreateIngestionPipelineImpl 이 파이프라인을 생성하고 배포하며 RunIngestionPipelineImpl 이 실행과 완료를 기다린다.
- 파일 5개
- 이어진 모듈: schema:metadataIngestion, service:governance/workflows, service:governance/workflows/flowable/builders, schema:entity/services/ingestionPipelines

## service:governance/workflows/elements/nodes/automatedTask/impl
워크플로 자동 작업 노드 구현. SetEntityAttributeImpl, CheckEntityAttributesImpl, RollbackEntityImpl 등이 엔티티를 수정·검사하고 BatchEntities, BatchParallelism 이 배치를 병렬 처리한다.
- 파일 12개
- 이어진 모듈: service:governance/workflows, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask

## service:governance/workflows/elements/nodes/automatedTask/runApp
워크플로에서 앱을 실행하는 노드. RunAppImpl 이 앱 실행 여부를 확인하고 실행한 뒤 완료를 기다리며 RunAppTask 와 RunAppDelegate 가 이를 잇는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RunAppImpl.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/sink
워크플로 싱크 노드의 외부 전송. SinkTaskDelegate 가 SinkProvider 로 엔티티를 쓰고 SinkProviderRegistry 가 제공자를 관리하며 SinkResultSummary 가 결과를 요약하고 SubBatchPrefetcher 가 미리 읽는다.
- 파일 8개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/nodes/automatedTask/sink/providers, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/sink/providers
WebhookSinkProvider 가 엔티티 데이터를 HTTP 웹훅으로 보낸다. 재시도, 인증, 쿼리 파라미터 처리를 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WebhookSinkProvider.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask/sink, service:util/http, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/endEvent
워크플로 종료 노드 EndEvent. addToWorkflow 가 BPMN 종료 이벤트를 모델에 추가한다.
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements, service:governance/workflows/flowable/builders, service:governance/workflows/flowable, schema:governance/workflows

## service:governance/workflows/elements/nodes/gateway
워크플로 병렬 분기 노드 ParallelGateway. addToWorkflow 가 BPMN 병렬 게이트웨이를 모델에 추가한다.
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements, service:governance/workflows/flowable/builders, schema:governance/workflows, schema:governance/workflows/elements/nodes/gateway

## service:governance/workflows/elements/nodes/startEvent
워크플로 시작 노드 StartEvent. addToWorkflow 가 BPMN 시작 이벤트를 모델에 추가한다.
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements, service:governance/workflows/flowable/builders, schema:governance/workflows, schema:governance/workflows/elements/nodes/startEvent

## service:governance/workflows/elements/nodes/userTask
사용자 승인 워크플로 노드. UserApprovalTask 가 담당자 설정과 만료 타이머를 붙이고 CreateTask 리스너가 Task 엔티티를 만든다. 인식기 피드백 승인 태스크도 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CreateTask.java, UserApprovalTask.java); 새 이름: resolvePriorWorkflowDefinitionId, partialDecisions, stepTaskVariable, reenteredStepTask, approvalPayload, withLifecycleMove, readLifecycleMove, linkChangeRequest, reviewsChangeRequest, pendingChange, triggeringUser, lastEditor 외 5개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements/nodes/userTask/impl, schema:type, service:governance/workflows

## service:governance/workflows/elements/nodes/userTask/helper
승인 태스크 노드가 쓰는 WorkflowVariableResolver. Flowable DelegateTask 의 변수와 표현식을 문자열, 불리언, 숫자, 엔티티 참조 등 타입별로 꺼낸다.
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements/nodes/userTask, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:governance/workflows/elements/nodes/userTask/impl
워크플로 사용자 승인 태스크 구현. SetApprovalAssigneesImpl 이 승인 담당자를 정하고 ExpireOnTimerImpl 이 만료를, ResolveHeldChangeImpl 이 보류된 변경 요청 처리를 맡는다.
- 파일 9개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/nodes/userTask, service:jdbi3, service:governance/approval

## service:governance/workflows/elements/triggers
워크플로 시작 트리거. EventBasedEntityTrigger 가 엔티티 이벤트로, PeriodicBatchEntityTrigger 가 주기적 배치로 시작하며 WorkflowTriggerFilters 가 필드와 엔티티 필터를 판정한다.
- 파일 4개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:governance/workflows/elements, service:governance/workflows/elements/triggers/impl

## service:governance/workflows/elements/triggers/impl
트리거 구현. FetchEntitiesImpl 이 배치 대상 엔티티를 가져오고 FilterEntityImpl 이 변경 필드와 제외 조건을 검사하며 TriggerEntityFilter 가 JsonLogic 필터를 해석한다.
- 파일 3개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/triggers, service:search, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/flowable
Flowable 워크플로 공통 기반. BaseDelegate 가 예외 처리를 감싸고 MainWorkflow 가 워크플로 그래프의 입력과 도달 가능성을 검증하며 TriggerWorkflow 가 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MainWorkflow.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements, schema:governance/workflows, service:governance/approval

## service:governance/workflows/flowable/builders
Flowable BPMN 요소 빌더. ServiceTask, UserTask, CallActivity, 게이트웨이, 시작과 종료 이벤트, 시그널, 리스너, 필드 확장을 만드는 build 를 제공한다.
- 파일 14개
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, service:governance/workflows/elements/nodes/userTask, service:governance/workflows/elements/triggers, service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

## service:governance/workflows/flowable/sql
Flowable 실행 잠금을 푸는 SQL 매퍼. UnlockExecutionSql 과 UnlockJobSql 이 멈춘 실행과 작업의 잠금을 해제한다.
- 파일 3개
- 이어진 모듈: service:governance/workflows

## service:governance/workflows/metadata
메타데이터 완성도 태스크. MetadataCollectionService 가 자산과 수명주기 단계마다 하나의 Metadata Completion 태스크를 두고 비어 있는 필수 필드를 나열하며 단계가 바뀌면 정리한다.
- 파일 1개
- 이어진 모듈: schema:type, service:util, service:exception, service:governance/workflows/elements/nodes/automatedTask/impl

## service:governance/workflows/util
워크플로 보조 유틸. ChangePreviewUtils 가 태스크 payload 의 proposedChanges 변경 미리보기를 만들고 병합하며 FieldChangeValueExtractor 가 필드 값과 FQN 을 뽑는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChangePreviewUtils.java); 새 이름: withChangeRequestLink
- 이어진 모듈: service:governance/approval, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type, common/src/main/java/org/openmetadata/common/utils

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 6개 (폴더 전체 187개): GovernanceDAOs.java, WorkflowDefinitionRepository.java, WorkflowDocStoreDAOs.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- 이어진 모듈: service:governance/workflows, service:governance/approval, schema:governance/workflows, service:jdbi3/locator

## service:resources/governance
거버넌스 REST API. ChangeRequestResource 변경 요청, IntakeFormResource 인테이크 양식, WorkflowDefinitionResource 워크플로 정의, 워크플로 인스턴스와 상태 조회를 제공한다.
- 파일 7개
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, service:resources, schema:api/governance

## service:rules
엔티티 규칙(RuleEngine)을 JsonLogic 으로 평가하는 모듈. LogicOps 가 사용자 정의 연산을 더하고 RuleEngine 이 생성·수정 시 시맨틱 규칙을 검사해 RuleValidationException 을 던진다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LogicOps.java, RuleEngine.java); 새 이름: isPropertySet, isRuleEnabled
- 이어진 모듈: schema:type, service:jdbi3, common/src/main/java/org/openmetadata/common/utils, service:

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 2개 (폴더 전체 92개): IntakeFormUtil.java, IntakeFormValidator.java
- 이어진 모듈: service:jdbi3, common/src/main/java/org/openmetadata/common/utils, schema:governance, service:
