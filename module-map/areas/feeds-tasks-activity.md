# 영역: feeds-tasks-activity

Feeds, threads, tasks, announcements, activity, conversations, suggestions, websockets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 7개 (폴더 전체 142개): ActivityStreamRepository.java, AnnouncementRepository.java, FeedFilter.java, FeedRepository.java, TaskBucketSql.java, TaskFormSchemaRepository.java, TaskRepository.java
- 이어진 모듈: schema:type, service:util, service:resources/feeds, service:tasks

## service:resources/activity
ActivityResource 가 활동 스트림 API 를 제공한다. 엔티티별·사용자별 활동 이벤트, 내 피드와 팔로우 피드, 활동 수, 반응(addReaction)을 다룬다.
- 파일 1개
- 이어진 모듈: schema:type, service:security, common/src/main/java/org/openmetadata/common/utils, service:

## service:resources/feeds
피드와 태스크 REST API. FeedResource 가 스레드·게시글·태스크 해결을 처리하고 AnnouncementResource, TaskFormSchemaResource 를 두며 MessageParser 가 엔티티 링크를 파싱한다.
- 파일 8개
- 이어진 모듈: service:jdbi3, schema:type, service:util, service:

## service:resources/tasks
작업(Task)을 관리하는 REST API. TaskResource 가 목록, 개수, 내게 할당·소유·생성한 작업, 데이터 접근 요청, 버전을 조회하고 생성, 수정, 해결을 처리한다.
- 파일 1개
- 이어진 모듈: schema:type, service:jdbi3, service:security/policyevaluator, schema:api/tasks

## service:socket
웹소켓과 정적 파일 서빙. WebSocketManager 가 사용자별 실시간 메시지를 보내고 Jetty12WebSocketHandler 가 연결을 처리하며 SocketAddressFilter 가 세션을 검증하고 OpenMetadataAssetServlet 이 UI 자산을 응답한다.
- 파일 6개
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
작업(Task) 처리 보조 모듈. TaskWorkflowHandler 가 워크플로 전이와 해결을 적용하고 TaskFieldValidator 와 TaskFormSchemaValidator 가 검증하며 SuggestionHandler 가 제안을 엔티티에 반영하고 TaskIdGenerator 가 ID 를 만든다.
- 파일 8개
- 이어진 모듈: service:jdbi3, schema:type, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 1개 (폴더 전체 85개): ActivityStreamPartitionManager.java
- 이어진 모듈: service:, service:jdbi3/locator
