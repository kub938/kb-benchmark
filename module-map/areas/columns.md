# 영역: columns

Column-level operations across assets.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 2개 (폴더 전체 142개): ColumnRepository.java, ColumnUtil.java
- 이어진 모듈: schema:type, schema:api/data, schema:entity/data, service:security/policyevaluator

## service:resources/columns
ColumnResource 가 컬럼 단위 API 를 제공한다. FQN 으로 컬럼 조회와 수정, 컬럼 검색과 그리드, 일괄 수정 미리보기, 고유 컬럼 CSV 내보내기·가져오기를 맡는다.
- 파일 1개
- 이어진 모듈: schema:api/data, service:util, schema:type, ui:rest
