# openmetadata-service/src/main/java/org/openmetadata/service/logstorage/stream

(설명 없음)

## IngestionLogStreamFactory.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ IngestionPipelineRepository.java; service:logstorage/stream/ IngestionLogStreamManager.java, IngestionLogTailer.java, LogStreamSettings.java, LogTailSource.java, PipelineServiceLogTailSource.java, StorageLogTailSource.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## IngestionLogStreamManager.java
- 이 파일을 씀 (2): service:logstorage/stream/ IngestionLogStreamFactory.java; service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (4): service:logstorage/stream/ IngestionLogTailer.java, LogStreamSettings.java, LogStreamSubscriber.java; service:sse/ SseConnectionRegistry.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ logStreamEvent.json

## IngestionLogTailer.java
- 이 파일을 씀 (2): service:logstorage/stream/ IngestionLogStreamFactory.java, IngestionLogStreamManager.java
- 이 파일이 씀 (4): service:logstorage/stream/ LogSourceUnavailableException.java, LogStreamSettings.java, LogStreamSubscriber.java, LogTailSource.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ logStreamEvent.json

## LogSourceUnavailableException.java
- 이 파일을 씀 (2): service:logstorage/stream/ IngestionLogTailer.java, PipelineServiceLogTailSource.java

## LogStreamSettings.java
- 이 파일을 씀 (3): service:logstorage/stream/ IngestionLogStreamFactory.java, IngestionLogStreamManager.java, IngestionLogTailer.java

## LogStreamSubscriber.java
- 이 파일을 씀 (2): service:logstorage/stream/ IngestionLogStreamManager.java, IngestionLogTailer.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ logStreamEvent.json

## LogTailSource.java
- 이 파일을 씀 (4): service:logstorage/stream/ IngestionLogStreamFactory.java, IngestionLogTailer.java, PipelineServiceLogTailSource.java, StorageLogTailSource.java

## PipelineServiceLogTailSource.java
- 이 파일을 씀 (1): service:logstorage/stream/ IngestionLogStreamFactory.java
- 이 파일이 씀 (3): service:logstorage/stream/ LogSourceUnavailableException.java, LogTailSource.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ PipelineServiceClientInterface.java

## StorageLogTailSource.java
- 이 파일을 씀 (1): service:logstorage/stream/ IngestionLogStreamFactory.java
- 이 파일이 씀 (1): service:logstorage/stream/ LogTailSource.java
