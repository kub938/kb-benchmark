# openmetadata-service/src/main/java/org/openmetadata/service/resources/columns

ColumnResource 가 컬럼 단위 API 를 제공한다. FQN 으로 컬럼 조회와 수정, 컬럼 검색과 그리드, 일괄 수정 미리보기, 고유 컬럼 CSV 내보내기·가져오기를 맡는다.

## ColumnResource.java
- 이 파일이 씀 (13): service:/ Entity.java; service:csv/ CsvAsyncJobManager.java; service:jdbi3/ ColumnRepository.java; service:resources/ Collection.java; service:search/ ColumnAggregator.java; service:security/ Authorizer.java, ImpersonationContext.java; service:util/ AsyncService.java, CSVImportResponse.java, EntityUtil.java, RestUtil.java, WebsocketNotificationHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java
- 쓰는 스키마 (10): schema:api/data/ bulkColumnUpdatePreview.json, bulkColumnUpdateRequest.json, columnGridResponse.json, groupedColumnsResponse.json, updateColumn.json; schema:entity/data/ table.json; schema:type/ bulkOperationResult.json, changeSummaryMap.json, csvImportResult.json, include.json
- API (3): ui:rest/ columnAPI.ts, dataModelsAPI.ts, tableAPI.ts
