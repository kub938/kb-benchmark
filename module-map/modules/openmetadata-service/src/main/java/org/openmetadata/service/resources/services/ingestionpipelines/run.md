# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/ingestionpipelines/run

엔티티 단위 파이프라인 실행. EntityPipelineRunner 가 엔티티를 소유한 파이프라인을 찾아 테이블 필터나 테스트 케이스 이름으로 소스 설정을 좁혀 실행한다.

## EntityPipelineRunner.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java
- 이 파일이 씀 (18): service:/ Entity.java; service:jdbi3/ IngestionPipelineRepository.java; service:limits/ Limits.java; service:resources/feeds/ MessageParser.java; service:resources/services/ingestionpipelines/ IngestionPipelineSecrets.java, IngestionPipelineTriggers.java; service:resources/services/ingestionpipelines/run/ MetadataScoper.java, RunnablePipelineResolver.java, SourceConfigScoper.java, TableFilterScoper.java, TablePipelineResolver.java, TestCasePipelineResolver.java, TestCaseScoper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/sdk/ RunOptions.java
- 쓰는 스키마 (5): schema:api/services/ingestionPipelines/ runIngestionPipelineForEntity.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json, pipelineServiceClientResponse.json; schema:type/ include.json

## MetadataScoper.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java
- 이 파일이 씀 (4): service:resources/services/ingestionpipelines/run/ SourceConfigScoper.java, TableFilterScoper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:metadataIngestion/ databaseServiceMetadataPipeline.json

## RunnablePipelineResolver.java
- 이 파일을 씀 (3): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java, TablePipelineResolver.java, TestCasePipelineResolver.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ entityReference.json, include.json

## SourceConfigScoper.java
- 이 파일을 씀 (4): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java, MetadataScoper.java, TableFilterScoper.java, TestCaseScoper.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## TableFilterScoper.java
- 이 파일을 씀 (2): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java, MetadataScoper.java
- 이 파일이 씀 (3): service:resources/services/ingestionpipelines/run/ SourceConfigScoper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ filterPattern.json

## TablePipelineResolver.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java
- 이 파일이 씀 (3): service:/ Entity.java; service:resources/services/ingestionpipelines/run/ RunnablePipelineResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:entity/services/ databaseService.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json

## TestCasePipelineResolver.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java
- 이 파일이 씀 (3): service:/ Entity.java; service:resources/services/ingestionpipelines/run/ RunnablePipelineResolver.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json, testSuite.json; schema:type/ include.json

## TestCaseScoper.java
- 이 파일을 씀 (1): service:resources/services/ingestionpipelines/run/ EntityPipelineRunner.java
- 이 파일이 씀 (2): service:resources/services/ingestionpipelines/run/ SourceConfigScoper.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
