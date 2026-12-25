# openmetadata-service/src/main/java/org/openmetadata/service/openlineage

OpenLineage 이벤트 수집. OpenLineageMapper 가 이벤트를 계보 간선으로 바꾸고, OpenLineageColumnMapper 가 컬럼 lineage 를 저장된 컬럼 이름에 연결하며, OpenLineageEntityResolver 가 데이터셋을 테이블·토픽에 연결하고 EntityCreator 가 없는 테이블을 만든다.

## OpenLineageColumnMapper.java
- 설명: 스키마 facet 필드를 Column 으로 바꾸는 정적 유틸(toColumns, toColumn, 데이터 타입 별칭 매핑)이다. toStoredName 은 ::, >, 따옴표, 제어문자를 예약어로 바꾸고 대소문자는 건드리지 않는다. fqnsByFieldPath 는 저장 컬럼 이름의 점 경로를 키로 FQN 맵을 만들어 OpenLineageMapper 가 쓴다. OpenLineageEntityCreator 가 새 테이블 컬럼을 만들 때 toColumns 를 부른다.
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityCreator.java, OpenLineageMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:api/lineage/openlineage/ openLineageFacets.json; schema:entity/data/ table.json

## OpenLineageDatasetNameNormalizer.java
- 이 파일을 씀 (1): service:openlineage/ OpenLineageEntityResolver.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:api/lineage/openlineage/ openLineageFacets.json

## OpenLineageEntityCreator.java
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityResolver.java; service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java, LimitsException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:openlineage/ OpenLineageColumnMapper.java, OpenLineageResolution.java; service:resources/databases/ DatabaseMapper.java, DatabaseSchemaMapper.java, DatabaseUtil.java, TableMapper.java; service:security/ AuthorizationException.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (12): schema:api/data/ createDatabase.json, createDatabaseSchema.json, createTable.json; schema:api/lineage/openlineage/ openLineageFacets.json, openLineageResponse.json; schema:entity/data/ database.json, databaseSchema.json, table.json; schema:entity/services/ databaseService.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## OpenLineageEntityResolver.java
- 이 파일을 씀 (2): service:openlineage/ OpenLineageMapper.java; service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:openlineage/ OpenLineageDatasetNameNormalizer.java, OpenLineageEntityCreator.java, OpenLineageNamespaceMapping.java, OpenLineageResolution.java, OpenLineageTopicResolver.java; service:util/ LikeEscape.java
- 쓰는 스키마 (7): schema:api/lineage/openlineage/ openLineageDataset.json, openLineageFacets.json, openLineageResponse.json; schema:entity/data/ container.json, table.json; schema:type/ entityReference.json, include.json

## OpenLineageEventPlan.java
- 이 파일을 씀 (3): service:openlineage/ OpenLineageMapper.java, OpenLineageResponses.java; service:resources/lineage/ OpenLineageResource.java
- 쓰는 스키마 (2): schema:api/lineage/ addLineage.json; schema:api/lineage/openlineage/ openLineageResponse.json

## OpenLineageMapper.java
- 설명: OpenLineage 실행 이벤트를 AddLineage edge 목록으로 바꾼다. extractColumnLineage 가 columnLineage facet 의 필드를 DatasetColumns.columnFqn 으로 저장 컬럼 FQN 에 연결하는데, 대소문자 구분 조회라 못 찾으면 datasetFqn.field 로 대체한다. OpenLineageEntityResolver.storedColumns 와 OpenLineageColumnMapper 를 쓰고, 결과의 columnsLineage 는 LineageRepository.validateLineageDetails 가 걸러낸다.
- 이 파일을 씀 (1): service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:openlineage/ OpenLineageColumnMapper.java, OpenLineageEntityResolver.java, OpenLineageEventPlan.java, OpenLineageResolution.java
- 쓰는 스키마 (8): schema:api/lineage/ addLineage.json; schema:api/lineage/openlineage/ openLineageDataset.json, openLineageFacets.json, openLineageResponse.json, openLineageRunEvent.json; schema:configuration/ openLineageSettings.json; schema:type/ entityLineage.json, entityReference.json

## OpenLineageNamespaceMapping.java
- 이 파일을 씀 (1): service:openlineage/ OpenLineageEntityResolver.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## OpenLineageResolution.java
- 이 파일을 씀 (4): service:openlineage/ OpenLineageEntityCreator.java, OpenLineageEntityResolver.java, OpenLineageMapper.java, OpenLineageTopicResolver.java
- 쓰는 스키마 (2): schema:api/lineage/openlineage/ openLineageResponse.json; schema:type/ entityReference.json

## OpenLineageResponses.java
- 이 파일을 씀 (1): service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (1): service:openlineage/ OpenLineageEventPlan.java
- 쓰는 스키마 (1): schema:api/lineage/openlineage/ openLineageResponse.json

## OpenLineageTopicResolver.java
- 이 파일을 씀 (1): service:openlineage/ OpenLineageEntityResolver.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:openlineage/ OpenLineageResolution.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:api/lineage/openlineage/ openLineageResponse.json; schema:entity/services/ messagingService.json; schema:type/ entityReference.json, include.json
