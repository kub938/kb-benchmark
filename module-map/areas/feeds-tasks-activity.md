# 영역: feeds-tasks-activity

Feeds, threads, tasks, announcements, activity, conversations, suggestions, websockets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 10개 (폴더 전체 211개): ActivityAuditDAOs.java, ActivityStreamRepository.java, AnnouncementRepository.java, ConversationFilter.java, ConversationRepository.java, FeedDAOs.java, TaskBucketSql.java, TaskFormSchemaRepository.java, TaskListOrder.java, TaskRepository.java
- 이어진 모듈: schema:type, service:util, service:security/policyevaluator, service:security

## service:resources/activity
ActivityResource 가 활동 스트림 API 를 제공한다. 엔티티별·사용자별 활동 이벤트, 내 피드와 팔로우 피드, 활동 수, 반응(addReaction)을 다룬다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityResource.java); 새 이름: viewableOnly, authorizeTargetView, authorizeEntityLinkView, feedSubject, listReplies, addReply, getMentionsFeed; 없어진 이름: getTeamIds, getEffectiveDomains, getEffectiveDomainsByFqn
- 이어진 모듈: service:security, service:security/policyevaluator, schema:type, service:jdbi3

## service:resources/feeds
공지(Announcement), 대화(Conversation), 제안, 태스크 폼 스키마를 다루는 피드 REST API. AnnouncementVisibility 가 공지 조회 가능 여부를 가르고 MessageParser 가 EntityLink 를 파싱한다.
- 파일 6개
- 이어진 모듈: service:jdbi3, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask/impl

## service:resources/tasks
태스크(Task) REST API. TaskResource 가 태스크 목록, 검색, 내 태스크, 데이터 접근 요청, 승인과 해결을 처리하고 TaskAboutVisibility 가 태스크 대상 엔티티의 조회 권한을 따져 걸러낸다.
- 파일 2개
- 이어진 모듈: service:jdbi3, service:security, schema:type, service:security/policyevaluator

## service:socket
웹소켓 푸시 피드. WebSocketManager 가 사용자별 소켓을 관리하고 SocketAddressFilter 가 핸드셰이크 토큰을 검증하며 Redis, DB, Noop WebSocketRelay 가 서버 간 전달을 맡는다. OpenMetadataAssetServlet 은 UI 정적 파일을 서빙한다.
- 파일 16개
- 이어진 모듈: service:, service:security/session, service:exception, service:security

## service:socket/messages
웹소켓으로 전송하는 차트 데이터 스트림 메시지 모델 ChartDataStreamMessage.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:dataInsight/custom

## service:sse
Server-Sent Events 연결을 관리하는 SseConnectionRegistry. 기능별로 열린 연결을 등록하고 하트비트로 유지하며 끊긴 연결을 정리한다.
- 파일 1개
- 이어진 모듈: service:logstorage/stream, service:resources/services/ingestionpipelines

## service:tasks
태스크 워크플로 지원. TaskWorkflowHandler 가 태스크 해결과 승인을 처리하고 TaskFieldValidator, TaskFormSchemaValidator 가 필드와 폼 스키마를 검증하며 TaskReviewVotes 가 다중 승인 투표를 집계한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskAssigneeCleanup.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:type, service:governance/workflows, service:util

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 102개): ActivityStreamPartitionManager.java
- 이어진 모듈: service:, service:jdbi3/locator
