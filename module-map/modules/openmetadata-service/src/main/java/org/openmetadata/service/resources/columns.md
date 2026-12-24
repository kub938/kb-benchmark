# openmetadata-service/src/main/java/org/openmetadata/service/resources/columns

ColumnResource 가 컬럼 단위 API 를 제공한다. FQN 으로 컬럼 조회와 수정, 컬럼 검색과 그리드, 일괄 수정 미리보기, 고유 컬럼 CSV 내보내기·가져오기를 맡는다.

## ColumnResource.java
- 이 파일이 씀 (5): service:jdbi3/ ColumnRepository.java; service:resources/ Collection.java; service:security/ Authorizer.java; service:util/ RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ FieldInterface.java
- 쓰는 스키마 (4): schema:api/data/ updateColumn.json; schema:entity/data/ table.json; schema:type/ changeSummaryMap.json, include.json
- API (2): ui:rest/ dataModelsAPI.ts, tableAPI.ts
