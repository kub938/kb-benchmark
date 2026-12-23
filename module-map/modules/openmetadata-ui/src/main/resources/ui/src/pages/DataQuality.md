# openmetadata-ui/src/main/resources/ui/src/pages/DataQuality

데이터 품질 페이지. DataQualityProvider 와 useDataQualityProvider 가 탭·차트 필터 상태를 공유하고, DataQualityPage 가 탭 화면을 구성한다.

## DataQualityClassBase.ts
- 이 파일을 씀 (2): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx; ui:pages/DataQuality/ DataQualityPage.tsx
- 이 파일이 씀 (9): ui-core:icons/ All.tsx, DashboardLayout.tsx, TestSuite.tsx; ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/DataQuality/TestCases/ TestCases.component.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuites.component.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.interface.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:utils/i18next/ LocalUtil.tsx

## DataQualityPage.interface.ts
- 이 파일을 씀 (25): ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget/ StatusByDimensionCardWidget.component.tsx; ui:components/DataQuality/DataQualityDashboard/ DqDashboardSectionContent.component.tsx; ui:components/DataQuality/TestCases/ TestCases.component.tsx, useTestCaseListPage.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuiteListPanel.component.tsx, TestSuitesTable.component.tsx, useTestSuiteFilters.ts, useTestSuitesData.ts, useTestSuitesListPage.ts; ui:components/observability/DataQuality/ DataQualityPage.tsx; ui:components/observability/DataQuality/TestCases/ TestCases.tsx; ui:components/observability/TestSuiteDetail/ TestSuiteDetail.tsx; ui:constants/ TestSuite.constant.ts; ui:pages/DataQuality/ DataQualityClassBase.ts, DataQualityPage.tsx, DataQualityProvider.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.component.tsx; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx; ui:utils/ EntityGovernanceBreadcrumbUtils.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (1): ui:enums/ DataQuality.enum.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## DataQualityPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (21): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:constants/ Learning.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hoc/ withPageLayout.tsx; ui:hooks/observability/data-quality/ useTabSearchMemory.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/DataQuality/ DataQualityClassBase.ts, DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ ObservabilityRouterClassBase.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testSuite.json

## DataQualityProvider.tsx
- 이 파일을 씀 (8): ui:components/DataQuality/TestCases/ TestCases.component.tsx, useTestCaseListPage.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuites.component.tsx, useTestSuitesListPage.ts; ui:components/observability/DataQuality/ DataQualityPage.tsx; ui:components/observability/DataQuality/TestCases/ TestCases.tsx; ui:components/observability/DataQuality/TestSuites/ TestSuites.tsx; ui:pages/DataQuality/ DataQualityPage.tsx
- 이 파일이 씀 (10): ui:components/DataQuality/ DataQuality.interface.ts; ui:constants/ TestSuite.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ dataQualityDashboardAPI.ts; ui:utils/ PermissionDerivation.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json
