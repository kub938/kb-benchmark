# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/rdf

RDF 인덱싱 앱. RdfIndexApp 이 엔티티와 관계를 RDF 저장소에 색인하고 RdfBatchProcessor 가 배치와 리니지 관계를 처리한다.

## RdfBatchProcessor.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfIndexApp.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java, RdfPartitionWorker.java
- 이 파일이 씀 (7): service:/ Entity.java; service:apps/bundles/rdf/ RdfIndexingRunContext.java; service:jdbi3/ CollectionDAO.java; service:rdf/ RdfExcludedEntities.java, RdfRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ glossaryTerm.json; schema:type/ entityLineage.json, entityRelationship.json, termRelation.json

## RdfIndexApp.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/ AbstractNativeApplication.java; service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexingRunContext.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java, RdfDistributedJobStatsAggregator.java, RdfIndexJob.java; service:apps/scheduler/ AppScheduler.java, OmAppJobListener.java; service:exception/ AppException.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, EntityRepository.java, ListFilter.java; service:rdf/ RdfExcludedEntities.java, RdfIndexingFields.java, RdfRepository.java; service:search/ SearchRepository.java; service:socket/ WebSocketManager.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:entity/applications/ app.json, appRunRecord.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ include.json

## RdfIndexingRunContext.java
- 이 파일을 씀 (3): service:apps/bundles/rdf/ RdfBatchProcessor.java, RdfIndexApp.java; service:apps/bundles/rdf/distributed/ DistributedRdfIndexExecutor.java
- 이 파일이 씀 (1): service:rdf/ RdfWriteMode.java
- 쓰는 스키마 (1): schema:system/ eventPublisherJob.json
