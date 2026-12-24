# openmetadata-ui/src/main/resources/ui/src/utils/Database

데이터베이스 상세 페이지 유틸. getDatabasePageBaseTabs, getDatabaseWidgetsFromKey 로 탭과 위젯을 만들고 getQueryFilterForDatabase 로 하위 스키마 검색 필터를 만든다.

## Database.util.tsx
- 이 파일을 씀 (2): ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:utils/ TaskEntityFetchUtils.ts
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts

## DatabaseClassBase.ts
- 이 파일을 씀 (3): ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:utils/CustomizePage/ CustomizePageDispatchUtils.ts; ui:utils/Database/ DatabaseTabsUtils.tsx
- 이 파일이 씀 (10): ui:components/common/TabsLabel/ TabsLabel.interface.ts; ui:constants/ CustomizeWidgets.constants.ts, Database.constants.ts; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:interface/ feed.interface.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/CustomizePage/ CustomizePagePureUtils.ts; ui:utils/Database/ DatabaseTabsUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ database.json; schema:system/ui/ uiCustomization.json

## DatabaseDropdownOptions.tsx
- 이 파일을 씀 (1): ui:utils/ EntityUtilClassBase.ts
- 이 파일이 씀 (11): ui-core:icons/ Download01.tsx, Upload01.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.interface.ts; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:constants/ Export.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:hoc/ LimitWrapper.tsx; ui:rest/ databaseAPI.ts; ui:utils/ EntityPureUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## DatabaseTabsUtils.tsx
- 이 파일을 씀 (1): ui:utils/Database/ DatabaseClassBase.ts
- 이 파일이 씀 (17): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericTab/ GenericTab.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx; ui:components/DataContract/ContractTab/ ContractTab.tsx; ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/activity-feed/ActivityFeed/ ActivityFeedTabLabel.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/Database/ DatabaseClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:system/ui/ page.json
