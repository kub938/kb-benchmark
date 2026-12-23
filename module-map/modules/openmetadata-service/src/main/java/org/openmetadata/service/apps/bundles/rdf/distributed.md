# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/rdf/distributed

RDF 분산 인덱싱. 코디네이터와 실행기가 파티션을 만들고 워커가 처리하며 완료 추적기, 폴링 알림기, 통계 집계기가 진행을 맞춘다.

## DistributedRdfIndexCoordinator.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java, RdfDistributedJobParticipant.java, RdfPartitionWorker.java
- 이 파일이 씀 (14): service:/ Entity.java; service:apps/bundles/rdf/distributed/ RdfIndexJob.java, RdfIndexPartition.java, RdfPartitionCalculator.java; service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java, PartitionStatus.java, ServerIdentityResolver.java; service:jdbi3/ CollectionDAO.java, EntityRepository.java, ListFilter.java; service:util/ FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:system/ eventPublisherJob.json; schema:type/ include.json

## DistributedRdfIndexExecutor.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/rdf/distributed/ RdfDistributedJobParticipant.java
- 이 파일이 씀 (12): service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexingRunContext.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java, RdfEntityCompletionTracker.java, RdfIndexJob.java, RdfIndexPartition.java, RdfPartitionCalculator.java, RdfPartitionWorker.java; service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java, ServerIdentityResolver.java; service:jdbi3/ CollectionDAO.java; service:rdf/ RdfRepository.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## RdfDistributedJobParticipant.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (7): service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java, DistributedRdfIndexExecutor.java, RdfIndexJob.java; service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java, ServerIdentityResolver.java; service:jdbi3/ CollectionDAO.java; service:rdf/ RdfRepository.java

## RdfDistributedJobStatsAggregator.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/ RdfIndexApp.java
- 이 파일이 씀 (1): service:apps/bundles/rdf/distributed/ RdfIndexJob.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## RdfEntityCompletionTracker.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java
- 이 파일이 씀 (2): service:apps/bundles/rdf/distributed/ RdfIndexPartition.java; service:apps/bundles/searchIndex/distributed/ PartitionStatus.java

## RdfIndexJob.java
- 이 파일을 씀 (5): service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java, DistributedRdfIndexExecutor.java, RdfDistributedJobParticipant.java, RdfDistributedJobStatsAggregator.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/distributed/ IndexJobStatus.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json

## RdfIndexPartition.java
- 이 파일을 씀 (5): service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java, DistributedRdfIndexExecutor.java, RdfEntityCompletionTracker.java, RdfPartitionCalculator.java, RdfPartitionWorker.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/distributed/ PartitionStatus.java

## RdfPartitionCalculator.java
- 이 파일을 씀 (2): service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java, DistributedRdfIndexExecutor.java
- 이 파일이 씀 (4): service:/ Entity.java; service:apps/bundles/rdf/distributed/ RdfIndexPartition.java; service:apps/bundles/searchIndex/ EntityPriority.java; service:apps/bundles/searchIndex/distributed/ PartitionStatus.java

## RdfPartitionWorker.java
- 이 파일을 씀 (1): service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/rdf/ RdfBatchProcessor.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexCoordinator.java, RdfIndexPartition.java; service:exception/ SearchIndexException.java; service:jdbi3/ ListFilter.java, EntityRepository.java; service:rdf/ RdfIndexingFields.java; service:workflows/searchIndex/ PaginatedEntitiesSource.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (2): schema:system/ entityError.json; schema:type/ include.json

## RdfPollingJobNotifier.java
- 이 파일이 씀 (1): service:jdbi3/ CollectionDAO.java
