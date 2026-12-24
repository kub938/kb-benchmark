# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/searchIndex/stats

검색 재색인의 단계별 통계. StageStatsTracker 가 reader, process, sink, vector 단계의 성공과 실패 건수를 집계하고 StageCounter 가 개수를 센다.

## StageCounter.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/stats/ StageStatsTracker.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/stats/ StatsResult.java

## StageStatsTracker.java
- 이 파일을 씀 (6): service:apps/bundles/searchIndex/ BulkSink.java, ElasticSearchBulkSink.java, EmbeddingEnricher.java, MissedChunks.java, OpenSearchBulkSink.java; service:apps/bundles/searchIndex/distributed/ PartitionWorker.java
- 이 파일이 씀 (5): service:apps/bundles/searchIndex/ ReindexingMetrics.java; service:apps/bundles/searchIndex/stats/ StageCounter.java, StatsResult.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java

## StatsResult.java
- 이 파일을 씀 (5): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, EmbeddingEnricher.java, OpenSearchBulkSink.java; service:apps/bundles/searchIndex/stats/ StageCounter.java, StageStatsTracker.java
