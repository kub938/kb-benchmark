# openmetadata-ui/src/main/resources/ui/src/utils/MetricEntityUtils

메트릭 화면 유틸리티. 상세 탭 구성, 유형·세분성 배지 표시, 계층 트리 행(MetricHierarchyUtils), 연결 자산 쿼리 필터를 만든다.

## MetricDetailsClassBase.ts
- 이 파일을 씀 (3): ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:utils/CustomizePage/ CustomizePageDispatchUtils.ts; ui:utils/MetricEntityUtils/ MetricUtils.tsx
- 이 파일이 씀 (11): ui:components/common/TabsLabel/ TabsLabel.interface.ts; ui:constants/ CustomizeWidgets.constants.ts, Metric.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:interface/ feed.interface.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/CustomizePage/ CustomizePagePureUtils.ts; ui:utils/MetricEntityUtils/ MetricUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ metric.json; schema:system/ui/ uiCustomization.json

## MetricDisplayUtils.ts
- 이 파일을 씀 (7): ui:components/Metric/AddMetric/ AddMetricForm.tsx; ui:components/Metric/MetricDefinitionCard/ MetricDefinitionCard.tsx; ui:components/Metric/MetricHierarchyCard/ MetricHierarchyCard.tsx; ui:components/Metric/MetricVersion/ MetricVersion.utils.ts; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx; ui:utils/MetricEntityUtils/ MetricSettingsUtils.ts; ui:utils/entity/hover-card/ dataAssetHoverCard.configs.ts
- 쓰는 스키마 (2): schema:entity/data/ metric.json; schema:type/ tagLabel.json

## MetricHierarchyUtils.ts
- 이 파일을 씀 (2): ui:hooks/ useMetricHierarchy.ts; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx
- 쓰는 스키마 (2): schema:entity/data/ metric.json, metricGroup.json

## MetricPureUtils.ts
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/Metric/MetricAssetsTab/ MetricAssetsTab.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx
- 이 파일이 씀 (2): ui:enums/ codemirror.enum.ts, entity.enum.ts
- 쓰는 스키마 (1): schema:entity/data/ metric.json

## MetricSettingsUtils.ts
- 이 파일을 씀 (5): ui:components/Metric/AddMetric/ AddMetricForm.tsx, AddMetricForm.utils.ts, useMetricCreateDrawer.tsx; ui:components/Metric/MetricDefinitionCard/ MetricDefinitionCard.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ MetricSettings.tsx
- 이 파일이 씀 (1): ui:utils/MetricEntityUtils/ MetricDisplayUtils.ts
- 쓰는 스키마 (2): schema:api/configuration/ appConfiguration.json; schema:entity/data/ metric.json

## MetricUtils.tsx
- 이 파일을 씀 (1): ui:utils/MetricEntityUtils/ MetricDetailsClassBase.ts
- 이 파일이 씀 (24): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericTab/ GenericTab.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx; ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:components/Metric/MetricAssetsTab/ MetricAssetsTab.tsx; ui:components/Metric/MetricDefinitionCard/ MetricDefinitionCard.tsx; ui:components/Metric/MetricHierarchyCard/ MetricHierarchyCard.tsx; ui:components/Metric/MetricSemanticList/ MetricSemanticList.interface.ts, MetricSemanticList.tsx; ui:components/Metric/RelatedMetrics/ RelatedMetrics.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/activity-feed/ActivityFeed/ ActivityFeedTabLabel.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/ PermissionsUtils.ts; ui:utils/MetricEntityUtils/ MetricDetailsClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ metric.json; schema:system/ui/ page.json
