# openmetadata-ui/src/main/resources/ui/src/utils/MetricEntityUtils

메트릭 상세 페이지 유틸. getMetricDetailsPageTabs, getMetricWidgetsFromKey 로 탭과 위젯을 만들고 getMetricExpressionLanguageName, getSortedOptions 로 표현식 언어 옵션을 다룬다.

## MetricDetailsClassBase.ts
- 이 파일을 씀 (3): ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:utils/CustomizePage/ CustomizePageDispatchUtils.ts; ui:utils/MetricEntityUtils/ MetricUtils.tsx
- 이 파일이 씀 (10): ui:components/common/TabsLabel/ TabsLabel.interface.ts; ui:constants/ CustomizeWidgets.constants.ts, Metric.constants.ts; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:interface/ feed.interface.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/CustomizePage/ CustomizePagePureUtils.ts; ui:utils/MetricEntityUtils/ MetricUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ metric.json; schema:system/ui/ uiCustomization.json

## MetricPureUtils.ts
- 이 파일을 씀 (3): ui:components/Metric/MetricExpression/ MetricExpression.tsx; ui:components/Metric/MetricHeaderInfo/ MetricHeaderInfo.tsx, UnitOfMeasurementInfoItem.tsx
- 이 파일이 씀 (1): ui:enums/ codemirror.enum.ts
- 쓰는 스키마 (1): schema:entity/data/ metric.json

## MetricUtils.tsx
- 이 파일을 씀 (1): ui:utils/MetricEntityUtils/ MetricDetailsClassBase.ts
- 이 파일이 씀 (20): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericTab/ GenericTab.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx; ui:components/Lineage/EntityLineageTab/ EntityLineageTab.tsx; ui:components/Metric/MetricDimensions/ MetricDimensions.tsx; ui:components/Metric/MetricExpression/ MetricExpression.tsx; ui:components/Metric/MetricMeasures/ MetricMeasures.tsx; ui:components/Metric/RelatedMetrics/ RelatedMetrics.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/MetricEntityUtils/ MetricDetailsClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:system/ui/ page.json
