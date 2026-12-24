# 영역: columns

Column-level operations across assets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 3개 (폴더 전체 224개): ColumnRepository.java, ColumnSortOrder.java, ColumnUtil.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:security, schema:entity/data, service:security/policyevaluator

## service:resources/columns
ColumnResource 가 컬럼 단위 API 를 제공한다. FQN 으로 컬럼 조회와 수정, 컬럼 검색과 그리드, 일괄 수정 미리보기, 고유 컬럼 CSV 내보내기·가져오기를 맡는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnResource.java); 없어진 이름: searchColumns, getColumnGrid, bulkUpdateColumnsPreview, exportUniqueColumns, importUniqueColumns, importUniqueColumnsAsync, bulkUpdateColumnsAsync
- 이어진 모듈: schema:type, ui:rest, service:jdbi3, service:resources
