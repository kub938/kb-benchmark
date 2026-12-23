# openmetadata-ui/src/main/resources/ui/src/components/integration/ConnectionServiceDetailsPage

연결 서비스 상세 페이지. ConnectionServiceDetailsPage, DataAssetsTab 과 getConnectionsRootBreadcrumb, getServiceCategoryBreadcrumb 로 서비스 상세와 브레드크럼을 그린다.

## ConnectionServiceDetailsPage.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ index.tsx
- 이 파일이 씀 (49): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx, EntityNameModal.interface.ts; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Services/ServiceConnectionDetails/ ServiceConnectionDetails.component.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:components/common/EntityPageInfos/AnnouncementDrawer/ AnnouncementDrawer.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:components/integration/ConnectionServiceDetailsPage/ DataAssetsTab.tsx, connectionsBreadcrumb.utils.ts; ui:components/integration/ConnectionServiceDetailsPage/DataAssetHeaderDetailsRow/ DataAssetHeaderDetailsRow.tsx; ui:components/integration/hooks/ useSlotInset.ts; ui:constants/ Export.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, service.enum.ts; ui:hooks/ useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ SearchIndexAPI.ts, apiCollectionsAPI.ts, dashboardAPI.ts, databaseAPI.ts, mlModelAPI.ts, pipelineAPI.ts, serviceAPI.ts, storageAPI.ts, topicsAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, EntityDisplayUtils.tsx, EntityNameUtils.ts, EntityPureUtils.ts, ExtensionPointTypes.ts, PermissionDerivation.ts, PermissionsUtils.ts, ServicePureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (6): schema:entity/ type.json; schema:entity/classification/ tag.json; schema:entity/domains/ dataProduct.json; schema:type/ include.json, paging.json, tagLabel.json

## DataAssetsTab.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (12): ui-core:components/application/accordion/ accordion.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/common/TagsSection/ TagsSection.tsx; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ service.enum.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:interface/platform/ service.interface.ts; ui:pages/ServiceDetailsPage/ ServiceMainTabContent.tsx; ui:utils/ PermissionDerivation.ts, ServicePureUtils.ts
- 쓰는 스키마 (3): schema:entity/domains/ dataProduct.json; schema:type/ paging.json, tagLabel.json

## connectionsBreadcrumb.utils.ts
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (3): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui:components/integration/ connections.constants.ts; ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts

## index.tsx
- 이 파일을 씀 (1): ui:components/integration/ connections.module.tsx
- 이 파일이 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
