# openmetadata-ui/src/main/resources/ui/src/components/observability/DataQuality

데이터 품질 페이지와 요약 패널. DataQualityPage 가 탭을 구성하고 DqSummaryPanel 이 테스트 상태별 요약 카드를 그린다.

## DataQualityPage.tsx
- 이 파일을 씀 (1): ui:components/observability/ObservabilityModule/ observability.module.tsx
- 이 파일이 씀 (29): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx, Plus.tsx, Upload01.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx, EntityExportModalProvider.interface.ts; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/observability/ observability.constants.ts, observabilityBreadcrumb.utils.ts; ui:components/observability/DataQuality/Dashboard/ DataQualityDashboard.tsx; ui:components/observability/DataQuality/TestCases/ TestCases.tsx; ui:components/observability/DataQuality/TestSuites/ TestSuites.tsx; ui:constants/ Export.constants.ts, Learning.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/observability/data-quality/ useTabSearchMemory.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ ObservabilityRouterClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testSuite.json

## DqSummaryPanel.constants.ts
- 이 파일을 씀 (1): ui:components/observability/DataQuality/ DqSummaryPanel.tsx
- 이 파일이 씀 (2): ui-core:charts/ types.ts; ui:components/DataQuality/SummaryPannel/ SummaryPanel.interface.ts

## DqSummaryPanel.tsx
- 이 파일을 씀 (2): ui:components/observability/DataQuality/TestCases/ TestCases.tsx; ui:components/observability/DataQuality/TestSuites/ TestSuites.tsx
- 이 파일이 씀 (10): ui-core:charts/ palette.ts, use-chart-palette.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/SummaryPannel/ SummaryDonut.component.tsx, SummaryPanel.interface.ts, useTestSummaryCards.ts; ui:components/observability/DataQuality/ DqSummaryPanel.constants.ts; ui:utils/ NumberUtils.ts
