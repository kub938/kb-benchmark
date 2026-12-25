# openmetadata-service/src/main/java/org/openmetadata/service/clients/pipeline/noop

수집 파이프라인 서비스를 쓰지 않을 때 쓰는 NoopClient. 배포, 실행, 삭제 등 클라이언트 메서드를 아무 동작 없이 구현한다.

## NoopClient.java
- 설명: PipelineServiceClient 를 상속한 아무 동작 없는 구현. deploy/run/delete/toggle/kill 은 PipelineServiceClientException 을 던지고 getServiceStatusInternal, runAutomationsWorkflow, runApplicationFlow, validateAppRegistration 은 null 을 반환한다. MeteredPipelineServiceClient 가 이 null 을 받으면 NPE 가 난다.
- 이 파일을 씀 (1): service:jdbi3/ IngestionPipelineRepository.java
- 이 파일이 씀 (3): openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ PipelineServiceClientException.java; openmetadata-spec/src/main/java/org/openmetadata/service/clients/pipeline/ PipelineServiceClient.java
- 쓰는 스키마 (6): schema:configuration/ pipelineServiceClientConfiguration.json; schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:entity/automations/ workflow.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json
