# openmetadata-service/src/main/java/org/openmetadata/service/util/relationshipcleanup

관계 정리(orphan 제거) 검증. RelationshipValidator 구현체가 관계의 고아 여부를 판단하고 BatchEntityExistenceResolver가 엔티티 존재를 일괄 조회한다.

## BatchEntityExistenceResolver.java
- 이 파일을 씀 (1): service:util/ EntityRelationshipCleanup.java
- 이 파일이 씀 (8): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, EntityDAO.java, EntityRepository.java, EntityTimeSeriesRepository.java, FeedRepository.java; service:util/relationshipcleanup/ RelationshipValidator.java

## DefaultRelationshipValidator.java
- 이 파일을 씀 (2): service:util/ EntityRelationshipCleanup.java; service:util/relationshipcleanup/ LineageRelationshipValidator.java
- 이 파일이 씀 (2): service:jdbi3/ CollectionDAO.java; service:util/relationshipcleanup/ RelationshipValidator.java

## LineageRelationshipValidator.java
- 이 파일을 씀 (1): service:util/ EntityRelationshipCleanup.java
- 이 파일이 씀 (4): service:jdbi3/ CollectionDAO.java; service:util/relationshipcleanup/ DefaultRelationshipValidator.java, RelationshipValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ entityLineage.json, entityReference.json

## RelationshipValidator.java
- 이 파일을 씀 (4): service:util/ EntityRelationshipCleanup.java; service:util/relationshipcleanup/ BatchEntityExistenceResolver.java, DefaultRelationshipValidator.java, LineageRelationshipValidator.java
- 이 파일이 씀 (1): service:jdbi3/ CollectionDAO.java
