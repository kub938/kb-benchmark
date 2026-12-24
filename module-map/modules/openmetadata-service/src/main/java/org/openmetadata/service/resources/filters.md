# openmetadata-service/src/main/java/org/openmetadata/service/resources/filters

JAX-RS ETag 필터. ETagRequestFilter 가 If-Match 헤더를 ThreadLocal 에 저장하고 ETagResponseFilter 가 응답에 ETag 를 붙이며 변경 없으면 304 로 응답한다.

## ETagRequestFilter.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:util/ PerRequestContextCleaner.java
- 이 파일이 씀 (1): service:util/ RequestEntityCache.java

## ETagResponseFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (3): service:monitoring/ RequestLatencyContext.java; service:util/ EntityETag.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
