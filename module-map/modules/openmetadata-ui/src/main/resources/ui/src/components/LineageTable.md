# openmetadata-ui/src/main/resources/ui/src/components/LineageTable

리니지를 표 형태로 보여 주는 LineageTable. useLineageTableState 로 영향 수준(EImpactLevel), 페이징, 노드 데이터 상태를 관리한다.

## LineageTable.interface.ts
- 이 파일을 씀 (7): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/LineageTable/ LineageTable.tsx, useLineageTableState.ts; ui:components/common/LineageSection/ LineageSection.tsx; ui:rest/ lineageAPI.ts; ui:utils/ EntityLineageNodeUtils.ts; ui:utils/Lineage/ LineageUtils.tsx
- 이 파일이 씀 (2): ui:components/Lineage/ Lineage.interface.ts; ui:interface/ search.interface.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json

## LineageTable.tsx
- 이 파일을 씀 (1): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx
- 이 파일이 씀 (44): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui:components/Database/TableTags/ TableTags.component.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Lineage/ Lineage.interface.ts; ui:components/LineageTable/ LineageTable.interface.ts, useLineageTableState.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/ TierTag.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/ErrorWithPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/PopOverCard/ EntityPopOverCard.tsx; ui:components/common/Table/ TableV2.tsx; ui:constants/ AdvancedSearch.constants.ts, Lineage.constants.ts, constants.ts; ui:context/LineageProvider/ LineageProvider.tsx; ui:enums/ AdvancedSearch.enum.ts, common.enum.ts, entity.enum.ts; ui:hooks/ useFqn.ts, useLineageStore.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ search.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts; ui:rest/ lineageAPI.ts; ui:utils/ EntityIconUtils.tsx, EntityLinkUtils.ts, EntityNameUtils.ts, EntitySearchUtils.tsx, ExplorePureUtils.ts, Fqn.ts, SearchClassBase.ts, StringUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/Lineage/ LineagePureUtils.ts, LineageUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:api/lineage/ lineageDirection.json; schema:tests/ testCase.json; schema:type/ paging.json, tagLabel.json

## useLineageTableState.ts
- 이 파일을 씀 (1): ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (2): ui:components/Lineage/ Lineage.interface.ts; ui:components/LineageTable/ LineageTable.interface.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json
