# openmetadata-service/src/main/java/org/openmetadata/service/openlineage

OpenLineage 이벤트 수집. OpenLineageMapper 가 이벤트를 계보 간선으로 바꾸고, OpenLineageColumnMapper 가 컬럼 lineage 를 저장된 컬럼 이름에 연결하며, OpenLineageEntityResolver 가 데이터셋을 테이블·토픽에 연결하고 EntityCreator 가 없는 테이블을 만든다.

## OpenLineageColumnMapper.java
- 설명: 스키마 facet 필드를 Column 으로 바꾸는 정적 유틸(toColumns, toColumn, 데이터 타입 별칭 매핑)이다. toStoredName 은 ::, >, 따옴표, 제어문자를 예약어로 바꾸고 대소문자는 건드리지 않는다. fqnsByFieldPath 는 저장 컬럼 이름의 점 경로를 키로 FQN 맵을 만들어 OpenLineageMapper 가 쓴다. OpenLineageEntityCreator 가 새 테이블 컬럼을 만들 때 toColumns 를 부른다.
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityCreator.java, OpenLineageMapper.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (2): schema:api/lineage/openlineage/ openLineageFacets.json; schema:entity/data/ table.json

## OpenLineageDatasetNameNormalizer.java
- 설명: Glue, Hive 웨어하우스 경로, 점 형식, 짧은 슬래시 형식의 데이터셋 이름을 [catalog.]schema.table 후보(DatasetCandidate)로 바꾼다. symlink 후보가 먼저고 데이터셋 이름이 나중이다. OpenLineageEntityResolver 가 extractCandidates 와 extractGlueCatalogId 를 호출한다.
- 이 파일을 씀 (1): service:openlineage/ OpenLineageEntityResolver.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:api/lineage/openlineage/ openLineageFacets.json

## OpenLineageEntityCreator.java
- 설명: 기존 테이블이 없을 때 매핑된 DatabaseService 아래에 database, schema, table 을 권한 검사 후 만들고, 실패하면 rollBack 으로 되돌린다. 이벤트에 컬럼이 없으면 MISSING_COLUMNS 로 만들지 않는다. OpenLineageEntityResolver.createInMappedService 가 TableLocation 을 넘겨 호출한다.
- 이 파일을 씀 (2): service:openlineage/ OpenLineageEntityResolver.java; service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java, LimitsException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:openlineage/ OpenLineageColumnMapper.java, OpenLineageResolution.java; service:resources/databases/ DatabaseMapper.java, DatabaseSchemaMapper.java, DatabaseUtil.java, TableMapper.java; service:security/ AuthorizationException.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (12): schema:api/data/ createDatabase.json, createDatabaseSchema.json, createTable.json; schema:api/lineage/openlineage/ openLineageFacets.json, openLineageResponse.json; schema:entity/data/ database.json, databaseSchema.json, table.json; schema:entity/services/ databaseService.json; schema:entity/teams/ user.json; schema:type/ entityReference.json, include.json

## OpenLineageEntityResolver.java
- 설명: OpenLineage 데이터셋을 테이블, 컨테이너, 토픽 참조로 해석하고, 없으면 OpenLineageEntityCreator로 만든다. resolveCandidateFqn 이 네임스페이스 매핑, datasource, FQN 접미사 순으로 조회하며, database 를 버리는 .%.%schema.table 패턴과 schema.table 접미사 fallback 이 있다. OpenLineageMapper 가 resolveDataset 을 부르고 OpenLineageNamespaceMapping, OpenLineageDatasetNameNormalizer 를 쓴다.
- 이 파일을 씀 (2): service:openlineage/ OpenLineageMapper.java; service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:openlineage/ OpenLineageDatasetNameNormalizer.java, OpenLineageEntityCreator.java, OpenLineageNamespaceMapping.java, OpenLineageResolution.java, OpenLineageTopicResolver.java; service:util/ LikeEscape.java
- 쓰는 스키마 (7): schema:api/lineage/openlineage/ openLineageDataset.json, openLineageFacets.json, openLineageResponse.json; schema:entity/data/ container.json, table.json; schema:type/ entityReference.json, include.json

## OpenLineageEventPlan.java
- 이 파일을 씀 (3): service:openlineage/ OpenLineageMapper.java, OpenLineageResponses.java; service:resources/lineage/ OpenLineageResource.java
- 쓰는 스키마 (2): schema:api/lineage/ addLineage.json; schema:api/lineage/openlineage/ openLineageResponse.json

## OpenLineageMapper.java
- 설명: OpenLineageRunEvent 를 AddLineage 엣지 목록으로 바꾼다. planEvent 가 입력과 출력을 entityResolver.resolveDataset 으로 풀고, buildEdges 가 출력과 입력의 모든 쌍에 엣지를 만든다. 입력과 출력이 같은 엔티티인지는 검사하지 않는다. OpenLineageResource 가 만든다.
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
