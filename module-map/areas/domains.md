# 영역: domains

Domains and data products.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 5개 (폴더 전체 187개): DataProductRepository.java, DomainFilterExclusions.java, DomainHierarchyHashes.java, DomainNavFilter.java, DomainRepository.java
- 이어진 모듈: schema:type, service:search, service:util, common/src/main/java/org/openmetadata/common/utils

## service:resources/domains
도메인과 데이터 제품 REST API. DomainResource 와 DataProductResource 가 목록·조회·생성·수정과 자산 일괄 추가·제거(bulkAddAssets)를 처리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataProductResource.java, DomainResource.java); 새 이름: buildBulkAssetsResponse
- 이어진 모듈: schema:type, service:jdbi3, service:security, service:util
