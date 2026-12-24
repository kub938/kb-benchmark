# openmetadata-service/src/main/java/org/openmetadata/service/dataInsight

Data Insight 차트용 검색 집계기. 미사용 자산, 일간 활성 사용자, 가장 많이 본 엔티티, 페이지 조회수 등을 시간 버킷으로 집계한다.

## AggregatedUnusedAssetsCountAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchAggregatedUnusedAssetsCountAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchAggregatedUnusedAssetsCountAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ aggregatedUnusedAssetsCount.json

## AggregatedUnusedAssetsSizeAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchAggregatedUnusedAssetsSizeAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchAggregatedUnusedAssetsSizeAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ aggregatedUnusedAssetsSize.json

## AggregatedUsedvsUnusedAssetsCountAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchAggregatedUsedvsUnusedAssetsCountAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchAggregatedUsedvsUnusedAssetsCountAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ aggregatedUsedVsUnusedAssetsCount.json

## AggregatedUsedvsUnusedAssetsSizeAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchAggregatedUsedvsUnusedAssetsSizeAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchAggregatedUsedvsUnusedAssetsSizeAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ aggregatedUsedVsUnusedAssetsSize.json

## DailyActiveUsersAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDailyActiveUsersAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDailyActiveUsersAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ dailyActiveUsers.json

## DataInsightAggregatorInterface.java
- 이 파일을 씀 (11): service:dataInsight/ AggregatedUnusedAssetsCountAggregator.java, AggregatedUnusedAssetsSizeAggregator.java, AggregatedUsedvsUnusedAssetsCountAggregator.java, AggregatedUsedvsUnusedAssetsSizeAggregator.java, DailyActiveUsersAggregator.java, MostActiveUsersAggregator.java, MostViewedEntitiesAggregator.java, PageViewsByEntitiesAggregator.java, UnusedAssetsAggregator.java; service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java; service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 쓰는 스키마 (1): schema:dataInsight/ dataInsightChartResult.json

## MostActiveUsersAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchMostActiveUsersAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchMostActiveUsersAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ mostActiveUsers.json

## MostViewedEntitiesAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchMostViewedEntitiesAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchMostViewedEntitiesAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ mostViewedEntities.json

## PageViewsByEntitiesAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchPageViewsByEntitiesAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchPageViewsByEntitiesAggregator.java
- 이 파일이 씀 (1): service:dataInsight/ DataInsightAggregatorInterface.java
- 쓰는 스키마 (1): schema:dataInsight/type/ pageViewsByEntities.json

## UnusedAssetsAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchUnusedAssetsAggregator.java; service:search/opensearch/dataInsightAggregator/ OpenSearchUnusedAssetsAggregator.java
- 이 파일이 씀 (2): service:dataInsight/ DataInsightAggregatorInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:analytics/reportDataType/ rawCostAnalysisReportData.json; schema:dataInsight/ dataInsightChartResult.json; schema:dataInsight/type/ unusedAssets.json; schema:type/ entityReference.json
