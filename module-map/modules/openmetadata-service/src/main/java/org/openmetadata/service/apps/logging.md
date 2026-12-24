# openmetadata-service/src/main/java/org/openmetadata/service/apps/logging

내부 앱 실행 로그를 실행별 파일로 남기는 Logback appender. AppRunLogAppender 가 로그를 잡아 RunLogBuffer 에 쌓고 파일에 쓰며 오래된 로그를 지운다.

## AppRunLogAppender.java
- 이 파일을 씀 (1): service:apps/scheduler/ OmAppJobListener.java
- 이 파일이 씀 (1): service:apps/logging/ RunLogBuffer.java

## RunLogBuffer.java
- 이 파일을 씀 (1): service:apps/logging/ AppRunLogAppender.java
