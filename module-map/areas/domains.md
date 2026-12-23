# 영역: domains

Domains and data products.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 3개 (폴더 전체 175개): DataProductRepository.java, DomainHierarchyHashes.java, DomainRepository.java
- 이어진 모듈: schema:type, service:search, service:util, service:resources/domains

## service:resources/domains
도메인과 데이터 제품 REST API. DomainResource 와 DataProductResource 가 목록·조회·생성·수정과 자산 일괄 추가·제거(bulkAddAssets)를 처리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataProductResource.java, DomainResource.java); 이름은 그대로
- 이어진 모듈: schema:type, service:jdbi3, service:util, schema:api/domains
