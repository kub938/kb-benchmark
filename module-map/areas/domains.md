# 영역: domains

Domains and data products.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 6개 (폴더 전체 211개): DataProductRepository.java, DomainFilterExclusions.java, DomainHierarchyHashes.java, DomainNavFilter.java, DomainRepository.java, DomainStyleReader.java
- 이어진 모듈: schema:type, service:search, service:util, service:

## service:resources/domains
도메인과 데이터 제품 REST API. DomainResource 와 DataProductResource 가 목록·조회·생성·수정, 스타일 목록(listStyles), 자산 일괄 추가·제거(bulkAddAssets)와 그 결과 응답(buildBulkAssetsResponse)을 처리한다.
- 파일 4개
- 이어진 모듈: schema:type, service:jdbi3, service:security, service:util
