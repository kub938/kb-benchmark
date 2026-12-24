# 영역: domains

Domains and data products.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 3개 (폴더 전체 142개): DataProductRepository.java, DomainHierarchyHashes.java, DomainRepository.java
- 이어진 모듈: schema:type, service:search, service:util, service:resources/domains

## service:resources/domains
도메인과 데이터 제품 REST API. DomainResource 와 DataProductResource 가 목록·조회·생성·수정과 자산 일괄 추가·제거(bulkAddAssets)를 처리한다.
- 파일 4개
- 이어진 모듈: schema:type, service:jdbi3, service:util, schema:api/domains
