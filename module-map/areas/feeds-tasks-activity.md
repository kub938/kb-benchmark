# 영역: feeds-tasks-activity

Feeds, threads, tasks, announcements, activity, conversations, suggestions, websockets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 9개 (폴더 전체 175개): ActivityAuditDAOs.java, ActivityStreamRepository.java, AnnouncementRepository.java, ConversationFilter.java, ConversationRepository.java, FeedDAOs.java, TaskBucketSql.java, TaskFormSchemaRepository.java, TaskRepository.java
- 이어진 모듈: schema:type, service:security/policyevaluator, service:util, service:security

## service:resources/activity
ActivityResource 가 활동 스트림 API 를 제공한다. 엔티티별·사용자별 활동 이벤트, 내 피드와 팔로우 피드, 활동 수, 반응(addReaction)을 다룬다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityResource.java); 새 이름: authorizeTargetView, authorizeEntityLinkView, listReplies, addReply; 없어진 이름: getTeamIds, getEffectiveDomains, getEffectiveDomainsByFqn
- 이어진 모듈: schema:type, service:security/policyevaluator, service:jdbi3, service:security

## service:resources/feeds
피드 관련 REST API. AnnouncementResource 와 ConversationResource 가 공지와 대화·답글·반응을, TaskFormSchemaResource 가 태스크 폼 스키마를 다루고 MessageParser 가 엔티티 링크를 해석한다.
- 파일 5개
- 이어진 모듈: service:jdbi3, schema:type, service:, service:governance/workflows/elements/nodes/automatedTask/impl

## service:resources/tasks
작업(Task)을 관리하는 REST API. TaskResource 가 목록, 개수, 내게 할당·소유·생성한 작업, 데이터 접근 요청, 버전을 조회하고 생성, 수정, 해결을 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskResource.java); 새 이름: authorizeViewOnAboutEntity, updateTaskInBulk
- 이어진 모듈: service:jdbi3, schema:type, service:security, service:security/policyevaluator

## service:socket
웹소켓과 정적 파일 서빙. WebSocketManager 가 사용자별 실시간 메시지를 보내고 Jetty12WebSocketHandler 가 연결을 처리하며 SocketAddressFilter 가 세션을 검증하고 OpenMetadataAssetServlet 이 UI 자산을 응답한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(FeedServlet.java, HeaderRequestWrapper.java, OpenMetadataAssetServlet.java, WebSocketManager.java); 새 이름: writeSilentCallbackHtml
- 이어진 모듈: service:, service:security/session, service:security, service:exception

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
- 이어진 모듈: service:jdbi3, schema:type, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 90개): ActivityStreamPartitionManager.java
- 이어진 모듈: service:, service:jdbi3/locator
