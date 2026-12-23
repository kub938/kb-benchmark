# openmetadata-service/src/main/java/org/openmetadata/service/search/opensearch/dataInsightAggregator

OpenSearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 OpenSearchDynamicChartAggregatorFactory 가 고른다.

## OpenSearchAggregatedUnusedAssetsCountAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUnusedAssetsCountAggregator.java

## OpenSearchAggregatedUnusedAssetsSizeAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUnusedAssetsSizeAggregator.java

## OpenSearchAggregatedUsedvsUnusedAssetsCountAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUsedvsUnusedAssetsCountAggregator.java

## OpenSearchAggregatedUsedvsUnusedAssetsSizeAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUsedvsUnusedAssetsSizeAggregator.java

## OpenSearchDailyActiveUsersAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ DailyActiveUsersAggregator.java

## OpenSearchDynamicChartAggregatorFactory.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (3): service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorInterface.java, OpenSearchLineChartAggregator.java, OpenSearchSummaryCardAggregator.java
- 쓰는 스키마 (3): schema:dataInsight/custom/ dataInsightCustomChart.json, lineChart.json, summaryCard.json

## OpenSearchDynamicChartAggregatorInterface.java
- 이 파일을 씀 (4): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorFactory.java, OpenSearchLineChartAggregator.java, OpenSearchSummaryCardAggregator.java
- 이 파일이 씀 (3): service:jdbi3/ DataInsightSystemChartRepository.java; service:search/ DataInsightMetricFilter.java; service:util/ DataInsightFormulaEvaluator.java
- 쓰는 스키마 (5): schema:dataInsight/custom/ chartFunctions.json, dataInsightCustomChart.json, dataInsightCustomChartResult.json, dataInsightCustomChartResultList.json, formulaHolder.json

## OpenSearchLineChartAggregator.java
- 이 파일을 씀 (2): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ DataInsightSystemChartRepository.java; service:search/ DataInsightMetricFilter.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResult.json, dataInsightCustomChartResultList.json, formulaHolder.json, lineChart.json

## OpenSearchMostActiveUsersAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ MostActiveUsersAggregator.java

## OpenSearchMostViewedEntitiesAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ MostViewedEntitiesAggregator.java

## OpenSearchPageViewsByEntitiesAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ PageViewsByEntitiesAggregator.java

## OpenSearchSummaryCardAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorFactory.java
- 이 파일이 씀 (3): service:jdbi3/ DataInsightSystemChartRepository.java; service:search/opensearch/dataInsightAggregator/ OpenSearchDynamicChartAggregatorInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResult.json, dataInsightCustomChartResultList.json, formulaHolder.json, summaryCard.json

## OpenSearchUnusedAssetsAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (2): service:dataInsight/ UnusedAssetsAggregator.java; service:search/opensearch/ OsUtils.java

## QueryCostRecordsAggregator.java
- 이 파일을 씀 (1): service:search/opensearch/ OpenSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/opensearch/ OsUtils.java
- 쓰는 스키마 (1): schema:entity/data/ queryCostSearchResult.json
