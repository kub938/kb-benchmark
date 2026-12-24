# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/tasks

SDK의 TaskService. 태스크를 만들고 resolve, close 하며 상태, 담당자, 도메인별과 assigned, created, owned, visible 범위로 목록을 조회한다.

## TaskService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ ListParams.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (5): schema:api/tasks/ createTask.json, createTaskComment.json, resolveTask.json, taskCount.json; schema:entity/tasks/ task.json
