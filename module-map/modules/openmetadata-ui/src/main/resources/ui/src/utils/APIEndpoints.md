# openmetadata-ui/src/main/resources/ui/src/utils/APIEndpoints

API 엔드포인트 상세 페이지의 탭과 위젯을 구성한다. getApiEndpointDetailsPageTabs, getApiEndpointWidgetsFromKey 와 extractApiEndpointFields 로 응답 필드를 뽑는다.

## APIEndpointClassBase.ts
- 이 파일을 씀 (3): ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:utils/APIEndpoints/ APIEndpointUtils.tsx; ui:utils/CustomizePage/ CustomizePageDispatchUtils.ts
- 이 파일이 씀 (10): ui:components/common/TabsLabel/ TabsLabel.interface.ts; ui:constants/ APICollection.constants.ts, CustomizeWidgets.constants.ts; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:interface/ feed.interface.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/APIEndpoints/ APIEndpointUtils.tsx; ui:utils/CustomizePage/ CustomizePagePureUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ apiEndpoint.json; schema:system/ui/ uiCustomization.json

## APIEndpointFieldUtils.ts
- 이 파일을 씀 (1): ui:utils/ TablePureUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ apiEndpoint.json; schema:type/ entityReference.json, schema.json

## APIEndpointUtils.tsx
- 이 파일을 씀 (1): ui:utils/APIEndpoints/ APIEndpointClassBase.ts
- 이 파일이 씀 (19): ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericTab/ GenericTab.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx; ui:components/DataContract/ContractTab/ ContractTab.tsx; ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/activity-feed/ActivityFeed/ ActivityFeedTabLabel.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/APIEndpoints/ APIEndpointClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:system/ui/ page.json
