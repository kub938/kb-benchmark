# openmetadata-service/src/main/java/org/openmetadata/service/openlineage

OpenLineage 이벤트를 리니지로 바꾸는 모듈. OpenLineageMapper 가 실행 이벤트를 매핑하고, EntityResolver 가 테이블·파이프라인을 찾고, DatasetNameNormalizer 가 데이터셋 이름을 정규화한다.

## OpenLineageDatasetNameNormalizer.java
- 이 파일을 씀 (1): service:openlineage/ OpenLineageEntityResolver.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:api/lineage/openlineage/ openLineageFacets.json

## OpenLineageEntityResolver.java
- 이 파일을 씀 (2): service:openlineage/ OpenLineageMapper.java; service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, ListFilter.java; service:openlineage/ OpenLineageDatasetNameNormalizer.java; service:util/ LikeEscape.java
- 쓰는 스키마 (7): schema:api/lineage/openlineage/ openLineageDataset.json, openLineageFacets.json; schema:entity/data/ container.json, pipeline.json, table.json; schema:type/ entityReference.json, include.json

## OpenLineageMapper.java
- 이 파일을 씀 (1): service:resources/lineage/ OpenLineageResource.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:openlineage/ OpenLineageEntityResolver.java
- 쓰는 스키마 (7): schema:api/lineage/ addLineage.json; schema:api/lineage/openlineage/ openLineageDataset.json, openLineageFacets.json, openLineageRunEvent.json; schema:configuration/ openLineageSettings.json; schema:type/ entityLineage.json, entityReference.json
