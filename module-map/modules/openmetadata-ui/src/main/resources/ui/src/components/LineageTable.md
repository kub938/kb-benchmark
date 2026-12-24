# openmetadata-ui/src/main/resources/ui/src/components/LineageTable

리니지를 표 형태로 보여 주는 LineageTable 화면. 영향 수준(EImpactLevel)별 행과 설명 셀, useLineageTableState 상태 훅을 가진다.

## LineageTable.interface.ts
- 이 파일을 씀 (4): ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/LineageTable/ LineageTable.tsx, useLineageTableState.ts; ui:utils/Lineage/ LineageUtils.tsx
- 이 파일이 씀 (2): ui:components/Lineage/ Lineage.interface.ts; ui:interface/ lineage.interface.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json

## LineageTable.tsx
- 이 파일을 씀 (1): ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx
- 이 파일이 씀 (47): ui-core:components/application/owner/ owner.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx, TrendDown01.tsx; ui:/ queryClient.ts; ui:components/Database/TableTags/ TableTags.component.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Lineage/ Lineage.interface.ts; ui:components/Lineage/Lineage/ LineageHandlersContext.tsx; ui:components/LineageTable/ LineageTable.interface.ts, LineageTableDescription.tsx, useLineageTableState.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/ TierTag.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/PopOverCard/ EntityPopOverCard.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ AdvancedSearch.constants.ts, Lineage.constants.ts, constants.ts; ui:enums/ AdvancedSearch.enum.ts, entity.enum.ts; ui:hooks/ useFqn.ts, useLineageStore.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ lineage.interface.ts, queryFilter.interface.ts; ui:rest/queries/ lineageQuery.ts; ui:utils/ EntityIconUtils.tsx, EntityLinkUtils.ts, EntityNameUtils.ts, EntitySearchUtils.tsx, ExplorePureUtils.ts, Fqn.ts, SearchClassBase.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/Lineage/ LineagePureUtils.ts, LineageUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:api/lineage/ lineageDirection.json; schema:tests/ testCase.json; schema:type/ paging.json, tagLabel.json

## LineageTableDescription.tsx
- 이 파일을 씀 (1): ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (2): ui-core:components/foundations/ typography.tsx; ui:hooks/ useIsTextClamped.ts

## useLineageTableState.ts
- 이 파일을 씀 (1): ui:components/LineageTable/ LineageTable.tsx
- 이 파일이 씀 (3): ui:components/Lineage/ Lineage.interface.ts; ui:components/LineageTable/ LineageTable.interface.ts; ui:interface/ lineage.interface.ts
- 쓰는 스키마 (1): schema:api/lineage/ lineageDirection.json
