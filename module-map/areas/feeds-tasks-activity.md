# 영역: feeds-tasks-activity

Feeds, threads, tasks, announcements, activity, conversations, suggestions, websockets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 7개 (폴더 전체 142개): ActivityStreamRepository.java, AnnouncementRepository.java, FeedFilter.java, FeedRepository.java, TaskBucketSql.java, TaskFormSchemaRepository.java, TaskRepository.java
- 이어진 모듈: schema:type, service:util, service:resources/feeds, service:tasks

## service:resources/activity
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:type, service:security, common/src/main/java/org/openmetadata/common/utils, service:

## service:resources/feeds
(설명 없음)
- 파일 8개
- 이어진 모듈: service:jdbi3, schema:type, service:util, service:

## service:resources/tasks
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:type, service:jdbi3, service:security/policyevaluator, schema:api/tasks

## service:socket
(설명 없음)
- 파일 6개
- 이어진 모듈: service:, service:security/session, service:security, service:exception

## service:socket/messages
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:dataInsight/custom

## service:sse
(설명 없음)
- 파일 1개
- 이어진 모듈: service:logstorage/stream, service:resources/services/ingestionpipelines

## service:tasks
(설명 없음)
- 파일 8개
- 이어진 모듈: service:jdbi3, schema:type, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 85개): ActivityStreamPartitionManager.java
- 이어진 모듈: service:, service:jdbi3/locator
