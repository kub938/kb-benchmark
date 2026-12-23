# openmetadata-ui/src/main/resources/ui/src/utils/DataQuality

데이터 품질 화면 유틸. 테스트 케이스 파라미터와 패치 생성, 대시보드 ES 필터(태그, 오너, 티어), 인시던트 재오픈(reopenResolvedIncident), 테스트 요약 그래프 데이터와 툴팁, 폼 도움말 문서 로딩을 담는다.

## CustomDQTooltip.component.tsx
- 이 파일을 씀 (4): ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/Visualisations/Chart/ CustomBarChart.tsx, DataDistributionHistogram.component.tsx
- 이 파일이 씀 (3): ui:interface/ data-insight.interface.ts; ui:utils/ DataInsightPureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## DataQualityPureUtils.ts
- 이 파일을 씀 (14): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestCaseFormDrawer.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget/ StatusByDimensionCardWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx; ui:components/DataQuality/DataQualityDashboard/ DqDashboardSectionContent.component.tsx; ui:components/DataQuality/TestCases/ useTestCaseList.ts; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Database/Profiler/TableProfiler/ TableProfiler.interface.ts, TableProfilerProvider.tsx; ui:pages/DataQuality/ DataQualityProvider.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:rest/ dataQualityDashboardAPI.ts
- 이 파일이 씀 (20): ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/ChartWidgets/StatusCardWidget/ StatusCardWidget.interface.ts; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:constants/ DataQuality.constants.ts, DataQualityDimension.constants.ts, profiler.constant.ts; ui:enums/ DataQuality.enum.ts, TestSuite.enum.ts; ui:interface/ search.interface.ts; ui:interface/observability/ dataQuality.interface.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ DatePickerMenuUtils.tsx, EntityLink.ts, EntityPureUtils.ts, FeedUtilsPure.ts, RouterUtils.ts, TablePureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (6): schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:entity/feed/ testCaseResult.json; schema:tests/ dataQualityReport.json, testCase.json, testDefinition.json

## DataQualityUtils.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx
- 이 파일이 씀 (3): ui:components/common/SelectionCardGroup/ SelectionCardGroup.interface.ts; ui:constants/ constants.ts; ui:enums/ TestSuite.enum.ts

## FormFieldDocs.ts
- 이 파일을 씀 (3): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx; ui:components/observability/Alerts/ AlertAiFormFields.component.tsx
- 이 파일이 씀 (2): ui:rest/ miscAPI.ts; ui:utils/i18next/ LocalUtil.interface.ts

## FormHintDocUtils.ts
- 이 파일을 씀 (2): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx

## IncidentManagerUtils.ts
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/TestCaseStatus/ InlineTestCaseIncidentStatus.component.tsx; ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:rest/ incidentManagerAPI.ts, tasksAPI.ts; ui:utils/ EntityPureUtils.ts
- 쓰는 스키마 (3): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ resolved.json, testCaseResolutionStatus.json

## TestCaseFormVariantUtils.ts
- 이 파일을 씀 (3): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx
- 이 파일이 씀 (2): ui:constants/ appMode.constants.ts; ui:hooks/ useAppMode.ts

## TestSummaryGraphUtils.ts
- 이 파일을 씀 (4): ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts, TestSummaryGraph.tsx, TestSummaryStatusKey.tsx; ui:components/Database/Profiler/TestSummaryCustomTooltip/ TestSummaryCustomTooltip.component.tsx
- 이 파일이 씀 (7): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:constants/ Color.constants.ts, profiler.constant.ts; ui:utils/ ChartUtils.tsx, DataInsightPureUtils.ts, TaskNavigationUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:tests/ testCase.json
