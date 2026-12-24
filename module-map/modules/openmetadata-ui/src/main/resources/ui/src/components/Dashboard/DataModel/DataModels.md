# openmetadata-ui/src/main/resources/ui/src/components/Dashboard/DataModel/DataModels

UI 대시보드 데이터 모델 화면. DataModelDetails 와 DataModelsTable 이 대시보드 데이터 모델의 상세와 컬럼 목록을 표로 보여 준다.

## DataModelDetails.component.tsx
- 이 파일을 씀 (1): ui:pages/DataModelPage/ DataModelPage.component.tsx
- 이 파일이 씀 (28): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Collapse.tsx, Expand.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.interface.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/Loader/ Loader.tsx; ui:enums/ entity.enum.ts, service.enum.ts; ui:hooks/ useCustomPages.ts, useEntityFeedCounts.ts, useFqn.ts; ui:rest/ dataModelsAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, DashboardDataModelClassBase.ts, EntityNameUtils.ts, FqnUtils.ts, PermissionDerivation.ts, RouterUtils.ts, TagsPureUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (3): schema:entity/classification/ tag.json; schema:entity/data/ dashboardDataModel.json; schema:system/ui/ page.json

## DataModelDetails.interface.tsx
- 이 파일을 씀 (2): ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.component.tsx, DataModelsTable.tsx
- 이 파일이 씀 (3): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/classification/ tag.json; schema:entity/data/ dashboardDataModel.json

## DataModelsTable.lazy.tsx
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (2): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx

## DataModelsTable.tsx
- 이 파일을 씀 (1): ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.lazy.tsx
- 이 파일이 씀 (31): ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Assets.tsx, NoSearch.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.interface.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ Table.constants.ts, TableKeys.constants.ts, constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ useFqn.ts, useNameSort.ts, useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/platform/ service.interface.ts; ui:rest/ dashboardAPI.ts, searchAPI.ts; ui:utils/ DatabaseSchemaDetailsUtils.tsx, DatasetDetailsUtils.ts, EntityNameUtils.ts, EntitySearchUtils.tsx, EntitySortUtils.ts, RouterUtils.ts, TableColumn.util.tsx, ToastUtils.ts
- 쓰는 스키마 (2): schema:type/ include.json, paging.json
