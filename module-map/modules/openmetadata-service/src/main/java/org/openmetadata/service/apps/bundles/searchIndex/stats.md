# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/searchIndex/stats

검색 인덱싱 작업의 읽기, 처리, 싱크, 벡터 단계별 성공과 실패 건수를 센다. EntityStatsTracker, StageStatsTracker, JobStatsManager 가 작업 통계를 모은다.

## EntityStatsTracker.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/stats/ JobStatsManager.java
- 이 파일이 씀 (3): service:apps/bundles/searchIndex/stats/ StatsResult.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java

## JobStatsManager.java
- 이 파일이 씀 (3): service:apps/bundles/searchIndex/stats/ EntityStatsTracker.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java

## StageCounter.java
- 이 파일을 씀 (1): service:apps/bundles/searchIndex/stats/ StageStatsTracker.java
- 이 파일이 씀 (1): service:apps/bundles/searchIndex/stats/ StatsResult.java

## StageStatsTracker.java
- 이 파일을 씀 (3): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:apps/bundles/searchIndex/distributed/ PartitionWorker.java
- 이 파일이 씀 (5): service:apps/bundles/searchIndex/ ReindexingMetrics.java; service:apps/bundles/searchIndex/stats/ StageCounter.java, StatsResult.java; service:jdbi3/ CollectionDAO.java, SearchReindexDAOs.java

## StatsResult.java
- 이 파일을 씀 (5): service:apps/bundles/searchIndex/ ElasticSearchBulkSink.java, OpenSearchBulkSink.java; service:apps/bundles/searchIndex/stats/ EntityStatsTracker.java, StageCounter.java, StageStatsTracker.java
