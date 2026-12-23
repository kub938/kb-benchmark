# openmetadata-service/src/main/java/org/openmetadata/service/apps/bundles/insights/workflows/costAnalysis/processors

비용 분석 처리기. DatabaseServiceTablesProcessor 가 테이블을 읽고 RawCostAnalysis 와 AggregatedCostAnalysis 처리기·집계기가 리포트 데이터를 만든다.

## AggregatedCostAnalysisReportDataAggregator.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java
- 이 파일이 씀 (5): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:exception/ SearchIndexException.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:analytics/reportDataType/ aggregatedCostAnalysisReportData.json; schema:system/ eventPublisherJob.json, indexingError.json

## AggregatedCostAnalysisReportDataProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java
- 이 파일이 씀 (7): service:/ Entity.java; service:apps/bundles/insights/utils/ TimestampUtils.java; service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:exception/ SearchIndexException.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:analytics/reportDataType/ aggregatedCostAnalysisReportData.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ lifeCycle.json

## DatabaseServiceTablesProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java
- 이 파일이 씀 (11): service:/ Entity.java; service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:exception/ SearchIndexException.java; service:jdbi3/ CollectionDAO.java, EntityProfileRepository.java, EntityTimeSeriesDAO.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (5): schema:entity/data/ table.json; schema:system/ eventPublisherJob.json, indexingError.json; schema:type/ entityProfile.json, lifeCycle.json

## RawCostAnalysisReportDataProcessor.java
- 이 파일을 씀 (1): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java
- 이 파일이 씀 (5): service:apps/bundles/insights/workflows/costAnalysis/ CostAnalysisWorkflow.java; service:exception/ SearchIndexException.java; service:workflows/interfaces/ Processor.java; service:workflows/searchIndex/ ReindexingUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:analytics/reportDataType/ rawCostAnalysisReportData.json; schema:system/ eventPublisherJob.json, indexingError.json
