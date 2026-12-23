# openmetadata-service/src/main/java/org/openmetadata/service/logstorage

파이프라인 로그 저장소. LogStorageFactory 가 구현을 고르고, DefaultLogStorage 는 파이프라인 서비스 클라이언트로, S3LogStorage 는 S3 에 로그를 저장하고 S3LogWindowReader 가 구간을 읽는다.

## DefaultLogStorage.java
- 이 파일을 씀 (2): service:jdbi3/ IngestionPipelineRepository.java; service:logstorage/ LogStorageFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:exception/ UnhandledServerException.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json

## LogStorageFactory.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (5): service:logstorage/ DefaultLogStorage.java, S3LogStorage.java; service:monitoring/ StreamableLogsMetrics.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (1): schema:configuration/ logStorageConfiguration.json

## S3LogStorage.java
- 이 파일을 씀 (2): service:logstorage/ LogStorageFactory.java, S3LogWindowReader.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:logstorage/ S3LogWindowReader.java; service:monitoring/ StreamableLogsMetrics.java; openmetadata-spec/src/main/java/org/openmetadata/service/logstorage/ LogStorageInterface.java
- 쓰는 스키마 (2): schema:configuration/ logStorageConfiguration.json; schema:security/credentials/ awsCredentials.json

## S3LogWindowReader.java
- 이 파일을 씀 (1): service:logstorage/ S3LogStorage.java
- 이 파일이 씀 (1): service:logstorage/ S3LogStorage.java
