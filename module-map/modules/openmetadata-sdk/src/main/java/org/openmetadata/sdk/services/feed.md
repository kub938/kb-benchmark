# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/feed

SDK의 피드 클라이언트. FeedService 는 스레드와 태스크 목록 조회, resolveTask 를 맡고, AnnouncementService 와 TaskFormSchemaService 는 공지와 태스크 폼 스키마를 다룬다.

## AnnouncementService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/feed/ createAnnouncement.json; schema:entity/feed/ announcement.json

## FeedService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:api/feed/ resolveTask.json; schema:entity/feed/ thread.json

## TaskFormSchemaService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (1): schema:entity/feed/ taskFormSchema.json
