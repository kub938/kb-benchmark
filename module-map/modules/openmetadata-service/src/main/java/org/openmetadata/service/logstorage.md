# openmetadata-service/src/main/java/org/openmetadata/service/logstorage

파이프라인 실행 로그를 저장하고 읽는 LogStorageInterface 구현 모듈. S3LogStorage 는 S3 에, DefaultLogStorage 는 PipelineServiceClient 에 위임하며 LogStorageFactory 가 설정으로 고른다.

## DefaultLogStorage.java
- 이 파일을 씀 (2): service:jdbi3/ IngestionPipelineRepository.java; service:logstorage/ LogStorageFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:exception/ UnhandledServerException.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json

## LogStorageFactory.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (5): service:logstorage/ DefaultLogStorage.java, S3LogStorage.java; service:monitoring/ StreamableLogsMetrics.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (1): schema:configuration/ logStorageConfiguration.json

## S3LogStorage.java
- 이 파일을 씀 (1): service:logstorage/ LogStorageFactory.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:monitoring/ StreamableLogsMetrics.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (2): schema:configuration/ logStorageConfiguration.json; schema:security/credentials/ awsCredentials.json
