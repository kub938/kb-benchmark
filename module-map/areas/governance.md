# 영역: governance

Governance workflows, approvals, intake forms, rules.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:governance/workflows
거버넌스 워크플로(Flowable) 실행 기반. WorkflowHandler 가 엔진과 배포를 관리하고 워크플로 인스턴스와 단계 상태, 실패 기록 리스너, 표현식 검증을 둔다.
- 파일 14개
- 이어진 모듈: service:jdbi3, service:governance/workflows/elements/nodes/automatedTask/impl, service:governance/workflows/elements/nodes/userTask/impl, service:governance/workflows/elements

## service:governance/workflows/elements
워크플로 요소의 공통 구조. NodeFactory 와 NodeFactoryRegistry 가 노드를, TriggerFactory 가 트리거를 만들고 Edge 가 노드를 잇는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Edge.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, schema:governance/workflows/elements/nodes/automatedTask, service:governance/workflows, service:governance/workflows/elements/triggers

## service:governance/workflows/elements/nodes/automatedTask
자동 실행 워크플로 노드. 엔티티 속성과 인증, 용어 상태 설정, 롤백, 변경 내용 확인, 완전성 계산, 인식기 피드백 적용, SinkTask 의 서비스 태스크를 만든다.
- 파일 10개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements, service:governance/workflows, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline
수집 파이프라인을 만들고 실행하는 워크플로 노드. CreateIngestionPipelineImpl 이 파이프라인을 생성하고 배포하며 RunIngestionPipelineImpl 이 실행과 완료를 기다린다.
- 파일 5개
- 이어진 모듈: schema:metadataIngestion, service:governance/workflows, service:governance/workflows/flowable/builders, schema:entity/services/ingestionPipelines

## service:governance/workflows/elements/nodes/automatedTask/impl
자동 실행 노드의 Flowable 구현체. SetEntityAttributeImpl, RollbackEntityImpl, DataCompletenessImpl, CheckEntityAttributesImpl 등이 execute 에서 실제 작업을 한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CheckEntityAttributesImpl.java, RollbackEntityImpl.java); 새 이름: enrichTransientCounts, createContext, relatedEntityLink, updatedBy, earlierVersions, parsedVersion, isApprovedBaseline, recordsApprovalTransition, setsApprovedStatus, wasUpdatedByReviewer, matchesUser, isTeam 외 10개; 없어진 이름: getPreviousApprovedVersion, getRollbackStatus, restoreToPreviousVersion
- 이어진 모듈: service:governance/workflows, schema:type, service:governance/workflows/elements/nodes/automatedTask, service:

## service:governance/workflows/elements/nodes/automatedTask/runApp
워크플로에서 앱을 실행하는 노드. RunAppImpl 이 앱 실행 여부를 확인하고 실행한 뒤 완료를 기다리며 RunAppTask 와 RunAppDelegate 가 이를 잇는다.
- 파일 3개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:governance/workflows/elements/nodes/automatedTask/sink
워크플로 싱크 노드의 프레임워크. SinkTaskDelegate 가 단건과 배치로 실행하고 SinkProvider 와 SinkProviderRegistry 가 대상 시스템 구현체를 등록하고 결과를 SinkResult 로 돌려준다.
- 파일 5개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/nodes/automatedTask/sink/providers, openmetadata-spec/src/main/java/org/openmetadata/schema, service:

## service:governance/workflows/elements/nodes/automatedTask/sink/providers
WebhookSinkProvider 가 엔티티 데이터를 HTTP 웹훅으로 보낸다. 재시도, 인증, 쿼리 파라미터 처리를 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WebhookSinkProvider.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask/sink, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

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
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateTask.java); 새 이름: resolvePriorWorkflowDefinitionId
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows/elements/nodes/userTask/impl, schema:type, service:jdbi3

## service:governance/workflows/elements/nodes/userTask/helper
승인 태스크 노드가 쓰는 WorkflowVariableResolver. Flowable DelegateTask 의 변수와 표현식을 문자열, 불리언, 숫자, 엔티티 참조 등 타입별로 꺼낸다.
- 파일 1개
- 이어진 모듈: service:governance/workflows/elements/nodes/userTask, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:governance/workflows/elements/nodes/userTask/impl
승인 노드의 Flowable 리스너와 델리게이트 구현. 담당자와 검토자를 정하는 SetApprovalAssigneesImpl, 완료 검증, 자동 승인, 타이머 만료 처리가 있다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateRecognizerFeedbackApprovalTaskImpl.java); 없어진 이름: notify, getAssignees, getEntityReferenceFromLinkString, createRecognizerFeedbackApprovalTask
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements/nodes/userTask, service:jdbi3, schema:type

## service:governance/workflows/elements/triggers
워크플로 트리거 구현. EventBasedEntityTrigger 는 엔티티 이벤트로, PeriodicBatchEntityTrigger 는 타이머로 시작하고 NoOpTrigger 는 아무것도 하지 않는다.
- 파일 3개
- 이어진 모듈: service:governance/workflows/flowable/builders, service:governance/workflows, service:governance/workflows/elements, service:governance/workflows/elements/triggers/impl

## service:governance/workflows/elements/triggers/impl
트리거 델리게이트 구현. FetchEntitiesImpl 이 배치 대상 엔티티를 가져오고 FilterEntityImpl 이 필터와 변경 필드 조건으로 시작 여부를 판단한다.
- 파일 2개
- 이어진 모듈: service:governance/workflows/elements/triggers, schema:type, service:governance/workflows, service:search

## service:governance/workflows/flowable
Flowable 워크플로 공통 기반. BaseDelegate 가 예외 처리를 감싸고 MainWorkflow 가 워크플로 그래프의 입력과 도달 가능성을 검증하며 TriggerWorkflow 가 있다.
- 파일 3개
- 이어진 모듈: service:governance/workflows, service:governance/workflows/elements, schema:governance/workflows, service:governance/workflows/elements/nodes/endEvent

## service:governance/workflows/flowable/builders
Flowable BPMN 요소 빌더. ServiceTask, UserTask, CallActivity, 게이트웨이, 시작과 종료 이벤트, 시그널, 리스너, 필드 확장을 만드는 build 를 제공한다.
- 파일 14개
- 이어진 모듈: service:governance/workflows/elements/nodes/automatedTask, service:governance/workflows/elements/nodes/userTask, service:governance/workflows/elements/triggers, service:governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipeline

## service:governance/workflows/flowable/sql
Flowable 실행 잠금을 푸는 SQL 매퍼. UnlockExecutionSql 과 UnlockJobSql 이 멈춘 실행과 작업의 잠금을 해제한다.
- 파일 3개
- 이어진 모듈: service:governance/workflows

## service:governance/workflows/util
워크플로 보조 유틸. ChangePreviewUtils 가 태스크 payload 의 proposedChanges 변경 미리보기를 만들고 병합하며 FieldChangeValueExtractor 가 필드 값과 FQN 을 뽑는다.
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type, common/src/main/java/org/openmetadata/common/utils, service:governance/workflows/elements/nodes/automatedTask/impl

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 6개 (폴더 전체 175개): GovernanceDAOs.java, WorkflowDefinitionRepository.java, WorkflowDocStoreDAOs.java, WorkflowInstanceRepository.java, WorkflowInstanceStateRepository.java, WorkflowRepository.java
- 이어진 모듈: service:governance/workflows, schema:governance/workflows, service:resources/governance, service:util

## service:resources/governance
거버넌스 REST API. IntakeFormResource 가 입력 양식을, WorkflowDefinitionResource 가 워크플로 정의와 재배포를, WorkflowInstanceResource 가 실행 인스턴스를 다룬다.
- 파일 6개
- 이어진 모듈: service:jdbi3, service:resources, service:security/policyevaluator, service:

## service:rules
엔티티 규칙(RuleEngine)을 JsonLogic 으로 평가하는 모듈. LogicOps 가 사용자 정의 연산을 더하고 RuleEngine 이 생성·수정 시 시맨틱 규칙을 검사해 RuleValidationException 을 던진다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RuleEngine.java); 새 이름: isRuleEnabled
- 이어진 모듈: schema:type, service:jdbi3, common/src/main/java/org/openmetadata/common/utils, service:

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 2개 (폴더 전체 90개): IntakeFormUtil.java, IntakeFormValidator.java
- 이어진 모듈: service:jdbi3, common/src/main/java/org/openmetadata/common/utils, schema:governance, service:
