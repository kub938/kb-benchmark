# openmetadata-service/src/main/java/org/openmetadata/service/dataInsight

Data Insight 차트 집계. MostViewedEntitiesAggregator, DailyActiveUsersAggregator, UnusedAssetsAggregator 등이 조회수와 사용량을 집계하고 DataInsightReportAccess 가 읽기를 제한한다.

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

## DataInsightChartQuery.java
- 이 파일을 씀 (4): service:search/ ReadOperation.java, SearchGateway.java; service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java; service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (2): service:jdbi3/ DataInsightSystemChartRepository.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:dataInsight/custom/ dataInsightCustomChart.json, lineChart.json, summaryCard.json

## DataInsightReportAccess.java
- 이 파일을 씀 (1): service:search/ SearchRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ SearchException.java
- 쓰는 스키마 (2): schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json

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
