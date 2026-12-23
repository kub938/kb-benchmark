# 영역: feeds-tasks-activity

Feeds, threads, tasks, announcements, activity, conversations, suggestions, websockets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 9개 (폴더 전체 187개): ActivityAuditDAOs.java, ActivityStreamRepository.java, AnnouncementRepository.java, ConversationFilter.java, ConversationRepository.java, FeedDAOs.java, TaskBucketSql.java, TaskFormSchemaRepository.java, TaskRepository.java
- 이어진 모듈: schema:type, service:security/policyevaluator, service:util, service:security

## service:resources/activity
ActivityResource 가 활동 스트림 API 를 제공한다. 엔티티별·사용자별 활동 이벤트, 내 피드와 팔로우 피드, 활동 수, 반응(addReaction)을 다룬다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityResource.java); 새 이름: viewableOnly, authorizeTargetView, authorizeEntityLinkView, listReplies, addReply, getMentionsFeed; 없어진 이름: getTeamIds, getEffectiveDomains, getEffectiveDomainsByFqn
- 이어진 모듈: service:security, service:security/policyevaluator, schema:type, service:jdbi3

## service:resources/feeds
피드 관련 REST API. AnnouncementResource 와 ConversationResource 가 공지와 대화·답글·반응을, TaskFormSchemaResource 가 태스크 폼 스키마를 다루고 MessageParser 가 엔티티 링크를 해석한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AnnouncementResource.java, ConversationResource.java); 새 이름: authorizeSystemAnnouncementWrite
- 이어진 모듈: service:jdbi3, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask/impl

## service:resources/tasks
작업(Task)을 관리하는 REST API. TaskResource 가 목록, 개수, 내게 할당·소유·생성한 작업, 데이터 접근 요청, 버전을 조회하고 생성, 수정, 해결을 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskResource.java); 새 이름: applyTaskSearch, requireCreatableThroughApi, authorizeViewOnAboutEntity, rejectServerOpenedTaskEdit, requireEditableThroughApi, requireClosable, isServerOpenedType, updateTaskInBulk
- 이어진 모듈: service:jdbi3, schema:type, service:security, service:security/policyevaluator

## service:socket
WebSocket 알림 전달. WebSocketManager, Jetty12WebSocketHandler, 다중 서버 중계(DbWebSocketRelay, RedisWebSocketRelay), SocketAddressFilter 인증과 OpenMetadataAssetServlet 정적 화면 제공을 맡는다.
- 파일 11개
- 이어진 모듈: service:, service:security/session, service:security, service:cache

## service:socket/messages
웹소켓으로 전송하는 차트 데이터 스트림 메시지 모델 ChartDataStreamMessage.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:dataInsight/custom

## service:sse
Server-Sent Events 연결을 관리하는 SseConnectionRegistry. 기능별로 열린 연결을 등록하고 하트비트로 유지하며 끊긴 연결을 정리한다.
- 파일 1개
- 이어진 모듈: service:logstorage/stream, service:resources/services/ingestionpipelines

## service:tasks
Task 엔티티의 워크플로 처리. TaskWorkflowHandler, TaskFieldValidator, TaskFormSchemaValidator, SuggestionHandler(제안 적용), TaskIdGenerator, 담당자 정리 로직을 맡는다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(SuggestionHandler.java, TaskFormExecutionResolver.java, TaskWorkflowHandler.java, TaskWorkflowLifecycleResolver.java); 새 이름: isWorkflowStillRunning, routedResolution, writesItsOwnEntityStage, isEntityEventWorkflow
- 이어진 모듈: service:jdbi3, schema:type, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 1개 (폴더 전체 92개): ActivityStreamPartitionManager.java
- 이어진 모듈: service:, service:jdbi3/locator
