# 영역: lineage

Lineage, column lineage, OpenLineage.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 142개): LineageRepository.java
- 이어진 모듈: schema:entity/data, schema:type, schema:api/lineage, service:search

## service:lineage
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:api/lineage, schema:entity/policies/accessControl, schema:type, common/src/main/java/org/openmetadata/common/utils

## service:openlineage
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:api/lineage/openlineage, schema:type, common/src/main/java/org/openmetadata/common/utils, schema:entity/data

## service:resources/lineage
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:api/lineage, service:security/policyevaluator, schema:type, service:csv

## service:search
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 51개): LineagePathPreserver.java
- 이어진 모듈: schema:api/lineage, service:search/elasticsearch, service:search/lineage, service:search/opensearch

## service:search/lineage
(설명 없음)
- 파일 18개
- 이어진 모듈: schema:api/lineage, service:search, common/src/main/java/org/openmetadata/common/utils, service:security/policyevaluator

## service:util
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 85개): LineageGraphExplorer.java, LineageUtil.java
- 이어진 모듈: schema:type, service:jdbi3, service:, schema:api/lineage

## ui:components/Entity/EntityLineage
(설명 없음)
- 파일 13개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:context/LineageProvider

## ui:components/Entity/EntityLineage/AppPipelineModel
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, schema:entity, ui:components/common/ErrorWithPlaceholder

## ui:components/Entity/EntityLineage/EntitySuggestionOption
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity, ui:components/SearchedData, ui:constants

## ui:components/Entity/EntityLineage/LineageControlButtons
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/button-group, ui-core:components/base/dropdown, ui-core:components/base/tooltip, ui:components/Lineage

## ui:components/Entity/EntityLineage/LineageLayers
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:enums, schema:entity/data, schema:settings, ui-core:components/application/popover

## ui:components/Entity/EntityLineage/LineageSearchSelect
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:context/LineageProvider, schema:entity/data, ui:components/Entity/EntityLineage

## ui:components/Entity/EntityLineage/LoadMoreNode
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/Entity/EntityLineage/NodeChildren
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Entity/EntityLineage, ui:constants

## ui:components/Entity/EntityLineage/TestSuiteSummaryWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Entity/EntityLineage, schema:tests

## ui:components/Lineage
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/data, ui:context/LineageProvider, ui:components/Entity/EntityLineage

## ui:components/Lineage/Edges/CanvasLayerWrapper
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Entity/EntityLineage, ui:components/Lineage

## ui:components/Lineage/EntityLineageTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DriveService/Directory, ui:components/DriveService/File, ui:components/DriveService/Spreadsheet

## ui:components/LineageTable
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:api/lineage, ui:components/Lineage, ui:constants

## ui:pages/LineageConfigPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/common/TitleBreadcrumb, ui:utils, schema:configuration

## ui:pages/PlatformLineage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/Entity/EntityLineage, ui:context/LineageProvider

## ui:utils
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 310개): EntityLineageUtils.tsx
- 이어진 모듈: ui:constants, ui:components/Entity/EntityLineage, ui:components/Entity/EntityLineage/LoadMoreNode, ui:components/Lineage
