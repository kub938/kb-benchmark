# openmetadata-ui/src/main/resources/ui/src/components/integration/ConnectionsPage

Connections 목록 페이지. 카테고리별 카드와 목록 보기, 건강 상태 및 삭제 필터, 검색, 서비스 추가 액션을 두며 useConnectionsData, useServicesOverview 가 서비스 데이터를 조회한다.

## ConnectionsFilterButton.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ Check.tsx, ChevronDown.tsx, Search.tsx

## ConnectionsListView.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionsPage/ ConnectionsPage.tsx
- 이 파일이 씀 (29): ui-core:/ index.ts; ui-core:components/application/owner/ owner.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/integration/ConnectionsPage/ ConnectionsFilterButton.tsx, ConnectionsPage.constants.ts, ConnectionsPageSkeleton.tsx, ConnectionsSecondaryNav.tsx, ServiceConnectionCard.tsx, useAddServiceAction.ts, useConnectionsData.ts, useConnectionsViewMode.ts; ui:constants/ ServiceEmptyState.constant.ts, constants.ts; ui:hoc/ LimitWrapper.tsx; ui:utils/ ConnectionsRouterClassBase.ts, EntityNameUtils.ts, ExtensionPointTypes.ts, InteractiveTargetUtils.ts, ServiceIconUtils.ts, ServicePureUtils.ts, ServiceUtilClassBase.ts
- 쓰는 스키마 (2): schema:api/services/ servicesOverview.json; schema:type/ tagLabel.json

## ConnectionsPage.constants.ts
- 이 파일을 씀 (11): ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx, useIngestionPipelineStats.ts; ui:components/integration/ConnectionServiceDetailsPage/ connectionsBreadcrumb.utils.ts; ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ConnectionsPage.tsx, ConnectionsSecondaryNav.tsx, ServiceConnectionCard.tsx, useConnectionsData.ts, useConnectionsViewMode.ts, useServicesOverview.ts; ui:utils/ ConnectionsRouterClassBase.ts
- 이 파일이 씀 (4): ui-core:icons/ Search.tsx; ui:constants/ ServiceEmptyState.constant.ts; ui:enums/ search.enum.ts, service.enum.ts

## ConnectionsPage.tsx
- 이 파일을 씀 (1): ui:components/integration/ connections.module.tsx
- 이 파일이 씀 (16): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ LayoutGrid01.tsx, List.tsx, Search.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ConnectionsPage.constants.ts, useAddServiceAction.ts, useConnectionsData.ts, useConnectionsViewMode.ts; ui:components/integration/hooks/ useSlotInset.ts; ui:hoc/ LimitWrapper.tsx; ui:utils/ ExtensionPointTypes.ts

## ConnectionsPageSkeleton.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx
- 이 파일이 씀 (1): ui-core:components/base/skeleton/ skeleton.tsx

## ConnectionsSecondaryNav.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx
- 이 파일이 씀 (18): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:icons/ ApiService.tsx, DashboardService.tsx, DatabaseService.tsx, DriveService.tsx, MessagingService.tsx, MetadataService.tsx, MlModelService.tsx, Pipeline.tsx, Search.tsx, SearchService.tsx, SecurityService.tsx, StorageService.tsx; ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts, useConnectionsData.ts; ui:enums/ service.enum.ts; ui:utils/ ServicePureUtils.ts

## ServiceConnectionCard.tsx
- 이 파일을 씀 (1): ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx
- 이 파일이 씀 (15): ui-core:components/application/owner/ owner.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts; ui:enums/ service.enum.ts; ui:utils/ ConnectionsRouterClassBase.ts, EntityNameUtils.ts, InteractiveTargetUtils.ts, ServicePureUtils.ts, ServiceUtilClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:api/services/ servicesOverview.json; schema:type/ tagLabel.json

## useAddServiceAction.ts
- 이 파일을 씀 (7): ui:components/MyData/WelcomeScreen/ WelcomeScreen.component.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusWidget.tsx; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx; ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ConnectionsPage.tsx
- 이 파일이 씀 (6): ui:components/integration/ConnectionsPage/ useConnectionsData.ts; ui:constants/ Services.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:utils/ ConnectionsRouterClassBase.ts, PermissionsUtils.ts, ServicePureUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## useConnectionsData.ts
- 이 파일을 씀 (4): ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ConnectionsPage.tsx, ConnectionsSecondaryNav.tsx, useAddServiceAction.ts
- 이 파일이 씀 (5): ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts, useServicesOverview.ts; ui:components/platform/ai-shell/context/ useRouteActivation.ts; ui:constants/ constants.ts; ui:hooks/paging/ usePaging.ts
- 쓰는 스키마 (2): schema:api/services/ servicesOverview.json; schema:type/ include.json

## useConnectionsViewMode.ts
- 이 파일을 씀 (2): ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ConnectionsPage.tsx
- 이 파일이 씀 (2): ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts

## useServicesOverview.ts
- 이 파일을 씀 (1): ui:components/integration/ConnectionsPage/ useConnectionsData.ts
- 이 파일이 씀 (2): ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts; ui:rest/ serviceAPI.ts
- 쓰는 스키마 (1): schema:api/services/ servicesOverview.json
