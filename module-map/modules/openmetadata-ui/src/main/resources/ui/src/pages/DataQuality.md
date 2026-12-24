# openmetadata-ui/src/main/resources/ui/src/pages/DataQuality

데이터 품질 페이지. DataQualityProvider 와 useDataQualityProvider 가 탭·차트 필터 상태를 공유하고, DataQualityPage 가 탭 화면을 구성한다.

## DataQualityClassBase.ts
- 이 파일을 씀 (2): ui:components/DataQuality/TestCases/ useTestCaseListPage.tsx; ui:pages/DataQuality/ DataQualityPage.tsx
- 이 파일이 씀 (5): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/DataQuality/TestCases/ TestCases.component.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuites.component.tsx; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:utils/i18next/ LocalUtil.tsx

## DataQualityPage.interface.ts
- 이 파일을 씀 (25): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget/ StatusByDimensionCardWidget.component.tsx; ui:components/DataQuality/DataQualityDashboard/ DqDashboardSectionContent.component.tsx; ui:components/DataQuality/TestCases/ TestCases.component.tsx, useTestCaseList.ts, useTestCaseListPage.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuiteListPanel.component.tsx, TestSuitesTable.component.tsx, useTestSuiteFilters.ts, useTestSuitesData.ts, useTestSuitesListPage.ts; ui:constants/ TestSuite.constant.ts; ui:pages/DataQuality/ DataQualityClassBase.ts, DataQualityPage.tsx, DataQualityProvider.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.component.tsx; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx; ui:rest/ dataQualityDashboardAPI.ts; ui:utils/ EntityGovernanceBreadcrumbUtils.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (2): ui:enums/ TestSuite.enum.ts, entity.enum.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## DataQualityPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (11): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:constants/ Learning.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hoc/ withPageLayout.tsx; ui:pages/DataQuality/ DataQualityClassBase.ts, DataQualityPage.interface.ts, DataQualityProvider.tsx; ui:utils/ ObservabilityRouterClassBase.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testSuite.json

## DataQualityProvider.tsx
- 이 파일을 씀 (5): ui:components/DataQuality/TestCases/ TestCases.component.tsx, useTestCaseListPage.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuites.component.tsx, useTestSuitesListPage.ts; ui:pages/DataQuality/ DataQualityPage.tsx
- 이 파일이 씀 (10): ui:components/DataQuality/ DataQuality.interface.ts; ui:constants/ TestSuite.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ dataQualityDashboardAPI.ts; ui:utils/ PermissionsUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (2): schema:entity/policies/ policy.json; schema:tests/ testCase.json
