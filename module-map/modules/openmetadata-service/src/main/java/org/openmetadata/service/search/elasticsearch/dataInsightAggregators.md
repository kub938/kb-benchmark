# openmetadata-service/src/main/java/org/openmetadata/service/search/elasticsearch/dataInsightAggregators

Elasticsearch 용 데이터 인사이트 차트 집계기. 일일 활성 사용자, 많이 본 엔티티, 미사용 자산, 요약 카드, 선 차트를 계산하고 ElasticSearchDynamicChartAggregatorFactory 가 고른다.

## ElasticSearchAggregatedUnusedAssetsCountAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUnusedAssetsCountAggregator.java

## ElasticSearchAggregatedUnusedAssetsSizeAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUnusedAssetsSizeAggregator.java

## ElasticSearchAggregatedUsedvsUnusedAssetsCountAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUsedvsUnusedAssetsCountAggregator.java

## ElasticSearchAggregatedUsedvsUnusedAssetsSizeAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ AggregatedUsedvsUnusedAssetsSizeAggregator.java

## ElasticSearchDailyActiveUsersAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ DailyActiveUsersAggregator.java

## ElasticSearchDynamicChartAggregatorFactory.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (3): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorInterface.java, ElasticSearchLineChartAggregator.java, ElasticSearchSummaryCardAggregator.java
- 쓰는 스키마 (3): schema:dataInsight/custom/ dataInsightCustomChart.json, lineChart.json, summaryCard.json

## ElasticSearchDynamicChartAggregatorInterface.java
- 이 파일을 씀 (4): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java; service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorFactory.java, ElasticSearchLineChartAggregator.java, ElasticSearchSummaryCardAggregator.java
- 이 파일이 씀 (3): service:jdbi3/ DataInsightSystemChartRepository.java; service:search/ DataInsightMetricFilter.java; service:util/ DataInsightFormulaEvaluator.java
- 쓰는 스키마 (5): schema:dataInsight/custom/ chartFunctions.json, dataInsightCustomChart.json, dataInsightCustomChartResult.json, dataInsightCustomChartResultList.json, formulaHolder.json

## ElasticSearchLineChartAggregator.java
- 이 파일을 씀 (2): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java; service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorFactory.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:jdbi3/ DataInsightSystemChartRepository.java; service:search/ DataInsightMetricFilter.java; service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResult.json, dataInsightCustomChartResultList.json, formulaHolder.json, lineChart.json

## ElasticSearchMostActiveUsersAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ MostActiveUsersAggregator.java

## ElasticSearchMostViewedEntitiesAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ MostViewedEntitiesAggregator.java

## ElasticSearchPageViewsByEntitiesAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (1): service:dataInsight/ PageViewsByEntitiesAggregator.java

## ElasticSearchSummaryCardAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorFactory.java
- 이 파일이 씀 (3): service:jdbi3/ DataInsightSystemChartRepository.java; service:search/elasticsearch/dataInsightAggregators/ ElasticSearchDynamicChartAggregatorInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:dataInsight/custom/ dataInsightCustomChart.json, dataInsightCustomChartResult.json, dataInsightCustomChartResultList.json, formulaHolder.json, summaryCard.json

## ElasticSearchUnusedAssetsAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (2): service:dataInsight/ UnusedAssetsAggregator.java; service:search/elasticsearch/ EsUtils.java

## QueryCostRecordsAggregator.java
- 이 파일을 씀 (1): service:search/elasticsearch/ ElasticSearchDataInsightAggregatorManager.java
- 이 파일이 씀 (2): service:/ Entity.java; service:search/elasticsearch/ EsUtils.java
- 쓰는 스키마 (1): schema:entity/data/ queryCostSearchResult.json
