# 영역: governance

Governance workflows, approvals, intake forms, rules.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:governance
엔티티 상태 수명주기 정책. EntityLifecycle 이 단계와 허용되는 전이를 정의하고 EntityStatusAdapter 가 생성된 enum 을 전송용 코드로 변환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, service:governance/approval, service:governance/workflows, service:governance/workflows/elements/nodes/automatedTask/impl

## service:governance/approval
변경 요청 승인 거버넌스. ApprovalGate 가 승인 대상 편집을 가로채고 ChangeRequestService 가 변경 요청을 관리하며 ApprovalDecisionService, ChangeApplyService 가 결정 기록과 반영을 맡는다.
- 파일 22개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 10개 바뀜(ApprovalDecisionService.java, ApprovalGate.java, ChangeApplyService.java, ChangeRequestRun.java, ChangeRequestService.java, ChangeRequestTasks.java 외 4개); 새 이름: withdrawAutomaticApproval, admitRelations, rulesForActor, previewOps, importChangeDescription, asRecorded, recordedValue, withoutDerivedTags, dropDerivedTags, Edited, edited, stage 외 55개
- 이어진 모듈: schema:governance/changeRequest, service:jdbi3, service:governance/workflows, schema:type

## service:governance/workflows
거버넌스 워크플로(Flowable) 실행 코어. WorkflowHandler 가 엔진을 관리하고, WorkflowEventConsumer 가 변경 이벤트로 실행을 시작하며, 승인 단계와 인스턴스 기록과 종료를 맡는다.
- 파일 40개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, service:governance/workflows/elements/nodes/automatedTask/impl, schema:type, service:governance/workflows/elements/nodes/userTask/impl

## service:governance/workflows/elements
워크플로 정의를 Flowable 요소로 만드는 계층. NodeFactory 와 NodeFactoryRegistry 가 노드를 생성하고 TriggerFactory 가 트리거를 만들며 Edge 가 연결 조건을 추가한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TriggerFactory.java); 새 이름: getMainWorkflowDefinitionNameFromTriggerProcess
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, service:governance/workflows, schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows/elements/triggers

## service:governance/workflows/elements/nodes/automatedTask
워크플로 자동 작업 노드 정의. SetEntityAttributeTask, CheckEntityAttributesTask, RollbackEntityTask, SinkTask 등이 Flowable 서비스 태스크와 예외 경계 이벤트를 워크플로에 추가한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CollectMetadataTask.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements, service:governance/workflows, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline
수집 파이프라인을 만들고 실행하는 워크플로 노드. CreateIngestionPipelineImpl 이 파이프라인을 생성하고 배포하며 RunIngestionPipelineImpl 이 실행과 완료를 기다린다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CreateAndRunIngestionPipelineTask.java, CreateIngestionPipelineImpl.java); 새 이름: requireSafeNodeReference, getDriveServiceMetadataPipeline
- 이어진 모듈: schema:metadataIngestion, service:governance/workflows, service:governance/workflows/flowable/builders, schema:entity/services/ingestionPipelines

## service:governance/workflows/elements/nodes/automatedTask/impl
워크플로 자동 작업 노드 구현. SetEntityAttributeImpl, CheckEntityAttributesImpl, RollbackEntityImpl 등이 엔티티를 수정·검사하고 BatchEntities, BatchParallelism 이 배치를 병렬 처리한다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(ApplyRecognizerFeedbackImpl.java, CheckChangeDescriptionTaskImpl.java, CheckEntityAttributesImpl.java, CollectMetadataImpl.java, RejectRecognizerFeedbackImpl.java, RollbackEntityImpl.java 외 3개); 새 이름: TriggeringEvent, from, inheritedRunAuthor, meetsRules, Step, revise, rejectionOf, reviewedRange, legacyReviewedRange, isPriorApprovalTask, applyRejection, rejectReviewedChanges 외 3개; 없어진 이름: isApprovedBaseline, recordsApprovalTransition, setsApprovedStatus, wasUpdatedByReviewer, matchesUser, isTeam, belongsToReviewerTeam
- 이어진 모듈: service:governance/workflows, schema:type, service:, service:jdbi3

## service:governance/workflows/elements/nodes/automatedTask/runApp
워크플로에서 앱을 실행하는 노드. RunAppImpl 이 앱 실행 여부를 확인하고 실행한 뒤 완료를 기다리며 RunAppTask 와 RunAppDelegate 가 이를 잇는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RunAppImpl.java); 새 이름: readLatestAppRun, pauseBeforeNextPoll, readLatestPipelineState, isPipelineRunFinished; 없어진 이름: waitForCompletion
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
워크플로의 사용자 승인 노드. UserApprovalTask 와 CreateTask 가 승인 Task 엔티티와 담당자를 만들고, AutomationProposals 가 자동 제안 용어의 승인 요청을 구성한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateTask.java); 새 이름: recordTaskOnStage, persistNewTask, approvalStillOpen, isCancelledApproval, supersedeQuietly, findPriorOpenApprovals, oldestPayload, supersedePriorEventApprovals, eventVariable, isEarlierEvent, priorOpenApprovals, decidesSameMove 외 19개; 없어진 이름: resolveProcessBusinessKey, supersedePriorApprovalTask, findPriorOpenApprovalPayload
- 이어진 모듈: service:governance/workflows/flowable/builders, schema:type, service:governance/workflows/elements/nodes/userTask/impl, service:governance/workflows

## service:governance/workflows/elements/nodes/userTask/helper
승인 태스크 노드가 쓰는 WorkflowVariableResolver. Flowable DelegateTask 의 변수와 표현식을 문자열, 불리언, 숫자, 엔티티 참조 등 타입별로 꺼낸다.
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements/nodes/userTask, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:governance/workflows/elements/nodes/userTask/impl
승인 사용자 태스크 구현. AssigneeRule, ApprovalAssigneeRules, SetApprovalAssigneesImpl 이 승인자를 정하고, ApprovalOutcomeRecorder 가 투표 결과를 기록한다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AutoApproveServiceTaskImpl.java, SetApprovalAssigneesImpl.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/nodes/userTask, schema:type, service:jdbi3

## service:governance/workflows/elements/triggers
워크플로 시작 트리거. EventBasedEntityTrigger 가 엔티티 이벤트로, PeriodicBatchEntityTrigger 가 주기적 배치로 시작하며 WorkflowTriggerFilters 가 필드와 엔티티 필터를 판정한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:governance/workflows/elements, service:governance/workflows/elements/triggers/impl

## service:governance/workflows/elements/triggers/impl
트리거 구현. FetchEntitiesImpl 이 배치 대상 엔티티를 가져오고 FilterEntityImpl 이 변경 필드와 제외 조건을 검사하며 TriggerEntityFilter 가 JsonLogic 필터를 해석한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(FetchEntitiesImpl.java, FilterEntityImpl.java, TriggerEntityFilter.java); 새 이름: startedWhileSuspended, mainWorkflowName, leavesDecided, startsNoRun, listsBotThatMadeTheChange, TriggeringEvent, from, isPropertyRemoval, textEntries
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

## service:governance/workflows/inheritance
상위 엔터티의 변경이 상속 필드를 통해 하위 엔터티에 미치는 영향 처리. InheritedFields, ParentChange, InheritedChangeFanOut 이 하위 워크플로를 시작한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:governance/workflows, schema:type, service:, service:jdbi3

## service:governance/workflows/metadata
메타데이터 완성도 태스크. MetadataCollectionService 가 자산과 수명주기 단계마다 하나의 Metadata Completion 태스크를 두고 비어 있는 필수 필드를 나열하며 단계가 바뀌면 정리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetadataCollectionService.java); 새 이름: requestRevision, resubmit, closeRevisionsOutside, closeTasksOutside, closeTasksOfDeletedAsset, isRevisionOutside, isForOtherStage, payloadOf, revisionTaskId, isAskedFor, openTasksOf, isAbout 외 4개
- 이어진 모듈: schema:type, service:governance/workflows/elements/nodes/automatedTask/impl, service:util, service:exception

## service:governance/workflows/util
승인 주기의 변경 내역 유틸리티. ApprovalCycleHistory, ApprovalCycleDiff 가 검토 범위의 버전 변경을 계산하고, ChangePreviewUtils 가 proposedChanges 미리보기를 만든다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChangePreviewUtils.java); 이름은 그대로
- 이어진 모듈: schema:type, service:governance/approval, service:governance/workflows, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 6개 (폴더 전체 224개): GovernanceDAOs.java, WorkflowDefinitionRepository.java, WorkflowDocStoreDAOs.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- 이어진 모듈: service:governance/workflows, service:governance/approval, service:util, schema:governance/workflows

## service:resources/governance
거버넌스 REST API. ChangeRequestResource 변경 요청, IntakeFormResource 인테이크 양식, WorkflowDefinitionResource 워크플로 정의, 워크플로 인스턴스와 상태 조회를 제공한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ChangeRequestResource.java, WorkflowDefinitionMapper.java, WorkflowDefinitionResource.java, WorkflowInstanceResource.java); 새 이름: authorizedRequest, visibleRequest, parseStatusGroup
- 이어진 모듈: service:jdbi3, service:security/policyevaluator, service:resources, service:

## service:rules
엔티티 규칙(RuleEngine)을 JsonLogic 으로 평가하는 모듈. LogicOps 가 사용자 정의 연산을 더하고 RuleEngine 이 생성·수정 시 시맨틱 규칙을 검사해 RuleValidationException 을 던진다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:jdbi3, service:, common/src/main/java/org/openmetadata/common/utils

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 ODCSConverter, ODPSConverter 같은 데이터 계약 형식 변환기와 엔티티 관계 정리, 파티션 관리, CSV 메시지 모델이 있다.
- 이 영역의 파일 2개 (폴더 전체 104개): IntakeFormUtil.java, IntakeFormValidator.java
- 이어진 모듈: service:jdbi3, common/src/main/java/org/openmetadata/common/utils, schema:governance, service:
