# openmetadata-ui/src/main/resources/ui/src/components/integration/ConnectionServiceDetailsPage

연결 서비스 상세 페이지. 데이터 자산 탭, 에이전트 탭, 파일·스프레드시트 탭, AutoPilot 실행·팔로우 버튼, 브레드크럼, 하위 자산 개수 조회를 담당한다.

## ConnectionServiceDetailsPage.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ index.tsx
- 이 파일이 씀 (59): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Settings01.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx, EntityNameModal.interface.ts; ui:components/ServiceInsights/ ServiceInsightsTab.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Services/ServiceConnectionDetails/ ServiceConnectionDetails.component.tsx; ui:components/common/AnnouncementsWidget/ AnnouncementsWidgetV3Body.component.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:components/common/EntityPageInfos/AnnouncementDrawer/ AnnouncementDrawer.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/HeaderVersionButton/ HeaderVersionButton.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:components/integration/ConnectionServiceDetailsPage/ DataAssetsTab.tsx, ServiceAgentsTab.tsx, ServiceAutoPilotButton.tsx, ServiceDriveAssetTabs.tsx, ServiceFollowButton.tsx, connectionServiceChildren.utils.ts, connectionsBreadcrumb.utils.ts, useActiveAnnouncements.ts, useServiceAgents.ts, useServiceAssetCounts.ts; ui:components/integration/ConnectionServiceDetailsPage/DataAssetHeaderDetailsRow/ DataAssetHeaderDetailsRow.tsx; ui:components/integration/hooks/ useSlotInset.ts; ui:constants/ Export.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, service.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts, useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ serviceAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, DatasetDetailsUtils.ts, EntityDisplayUtils.tsx, EntityNameUtils.ts, EntityPureUtils.ts, ExtensionPointTypes.ts, PermissionDerivation.ts, PermissionsUtils.ts, RouterUtils.ts, ServicePureUtils.ts, ServiceUtilClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/classification/ tag.json; schema:entity/domains/ dataProduct.json; schema:type/ include.json, tagLabel.json

## DataAssetsTab.constants.ts
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ DataAssetsTab.tsx
- 이 파일이 씀 (2): ui:enums/ CustomizeDetailPage.enum.ts; ui:interface/ customization.interface.ts

## DataAssetsTab.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (13): ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/integration/ConnectionServiceDetailsPage/ DataAssetsTab.constants.ts; ui:constants/ Customize.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ service.enum.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:interface/platform/ service.interface.ts; ui:pages/ServiceDetailsPage/ ServiceMainTabContent.tsx; ui:utils/ PermissionDerivation.ts, ServicePureUtils.ts
- 쓰는 스키마 (2): schema:entity/domains/ dataProduct.json; schema:type/ paging.json

## ServiceAgentsTab.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (13): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ Code01.tsx, Suggestions.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/components/ DeploymentSummaryCard.component.tsx, MetadataAgentsView.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/AirflowMessageBanner/ AirflowMessageBanner.tsx; ui:components/integration/ConnectionServiceDetailsPage/ useServiceAgents.ts; ui:enums/ service.enum.ts; ui:interface/ service.interface.ts; ui:utils/ ExtensionPointTypes.ts

## ServiceAutoPilotButton.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (12): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ Trigger.tsx; ui:constants/ Applications.constant.ts, ServiceType.constant.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts, service.enum.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:utils/ ExtensionPointTypes.ts, PermissionDerivation.ts, ServicePureUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## ServiceDriveAssetTabs.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (4): ui:components/DriveService/File/FilesTable/ FilesTable.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetsTable/ SpreadsheetsTable.tsx; ui:components/integration/ConnectionServiceDetailsPage/ useServiceDriveAssets.ts; ui:enums/ entity.enum.ts
- 쓰는 스키마 (2): schema:entity/data/ file.json, spreadsheet.json

## ServiceFollowButton.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (5): ui:components/DataAssets/DataAssetsHeader/ FollowStarIcon.component.tsx, StatItem.component.tsx; ui:hooks/ useApplicationStore.ts; ui:rest/ serviceAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## connectionServiceChildren.utils.ts
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx, useServiceAssetCounts.ts
- 이 파일이 씀 (12): ui:enums/ entity.enum.ts, service.enum.ts; ui:interface/platform/ service.interface.ts; ui:rest/ SearchIndexAPI.ts, apiCollectionsAPI.ts, dashboardAPI.ts, databaseAPI.ts, driveAPI.ts, mlModelAPI.ts, pipelineAPI.ts, storageAPI.ts, topicsAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ directory.json; schema:type/ include.json

## connectionsBreadcrumb.utils.ts
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:utils/ ConnectionsRouterClassBase.ts
- 이 파일이 씀 (5): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:icons/ Connections.tsx; ui:components/integration/ connections.constants.ts; ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts; ui:constants/ ServiceType.constant.ts

## index.tsx
- 이 파일을 씀 (1): ui:components/integration/ connections.module.tsx
- 이 파일이 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx

## useActiveAnnouncements.ts
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:rest/ announcementsAPI.ts; ui:utils/ EntityPureUtils.ts, ToastUtils.ts

## useServiceAgents.ts
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx, ServiceAgentsTab.tsx
- 이 파일이 씀 (18): ui:components/ServiceAgents/hooks/ useAgentActionAvailability.ts, useMetadataAgents.ts; ui:components/ServiceInsights/ ServiceInsightsTab.interface.ts; ui:constants/ Applications.constant.ts, ServiceInsightsTab.constants.ts, Services.constant.ts; ui:enums/ entity.enum.ts, service.enum.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:rest/ applicationAPI.ts, ingestionPipelineAPI.ts, workflowAPI.ts; ui:utils/ EntityPureUtils.ts, ExtensionPointTypes.ts, ServicePureUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:governance/workflows/ workflowInstance.json; schema:type/ paging.json

## useServiceAssetCounts.ts
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ connectionServiceChildren.utils.ts; ui:enums/ service.enum.ts
- 쓰는 스키마 (1): schema:type/ include.json

## useServiceDriveAssets.ts
- 이 파일을 씀 (1): ui:components/integration/ConnectionServiceDetailsPage/ ServiceDriveAssetTabs.tsx
- 이 파일이 씀 (8): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ driveAPI.ts; ui:utils/ DatasetDetailsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ file.json, spreadsheet.json; schema:type/ include.json
