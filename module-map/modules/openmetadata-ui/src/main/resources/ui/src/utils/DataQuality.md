# openmetadata-ui/src/main/resources/ui/src/utils/DataQuality

데이터 품질 유틸리티. 테스트 케이스 필터와 패치 생성(DataQualityPureUtils), 인시던트 재오픈, 테스트 요약 차트 데이터, 툴팁, 폼 필드 문서 파싱을 제공한다.

## CustomDQTooltip.component.tsx
- 이 파일을 씀 (6): ui:components/DataContract/ContractExecutionChart/ ContractExecutionChartTooltip.component.tsx; ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/Visualisations/Chart/ CustomBarChart.tsx, DataDistributionHistogram.component.tsx; ui:utils/ DataInsightChartUtils.tsx
- 이 파일이 씀 (3): ui-core:charts/ types.ts; ui:interface/ data-insight.interface.ts; ui:utils/ DataInsightPureUtils.ts

## DataQualityPureUtils.ts
- 설명: 데이터 품질 필터와 변환 유틸. buildMustEsFilterForDataProducts 가 접두어를 받아 dataProducts.fullyQualifiedName term 필터를 만들고, buildDataQualityDashboardFilters 가 owner, tag, tier, 데이터 제품, 상태, 기간 필터를 testCase 인덱스용으로 합친다. transformToTestCaseStatusObject 는 상태별 집계 버킷을 success, failed, aborted 합계로 바꾼다. dataQualityDashboardAPI 와 차트 위젯이 호출한다.
- 이 파일을 씀 (21): ui:components/BulkEditEntity/ BulkEditEntity.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestCaseFormDrawer.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx; ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget/ StatusByDimensionCardWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusCardWidget/ StatusCardWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx; ui:components/DataQuality/DataQualityDashboard/ DqDashboardSectionContent.component.tsx; ui:components/DataQuality/TestCases/ useTestCaseList.ts, useTestCaseListPage.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Database/Profiler/TableProfiler/ TableProfiler.interface.ts, TableProfilerProvider.tsx; ui:components/Database/Profiler/TableProfiler/QualityTab/ QualityTab.component.tsx; ui:pages/DataQuality/ DataQualityProvider.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx; ui:rest/ dataQualityDashboardAPI.ts; ui:utils/ TestCaseUtils.tsx
- 이 파일이 씀 (31): ui-core:icons/ Accuracy.tsx, ActivityAssetUpdated.tsx, Completeness.tsx, Dimension.tsx, Integrity.tsx, Sql.tsx, SuccessfulTests.tsx, Uniqueness.tsx; ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/ChartWidgets/StatusCardWidget/ StatusCardWidget.interface.ts; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:constants/ DataQuality.constants.ts, DataQualityDimension.constants.ts, profiler.constant.ts; ui:enums/ AdvancedSearch.enum.ts, DataQuality.enum.ts, TestSuite.enum.ts, entity.enum.ts; ui:interface/ search.interface.ts; ui:interface/observability/ dataQuality.interface.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ testAPI.ts; ui:utils/ DatePickerMenuUtils.tsx, DomainFilterUtils.ts, EntityLink.ts, EntityPureUtils.ts, FeedUtilsPure.ts, RouterUtils.ts, TablePureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (6): schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:entity/feed/ testCaseResult.json; schema:tests/ dataQualityReport.json, testCase.json, testDefinition.json

## DataQualityUtils.tsx
- 이 파일을 씀 (3): ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx
- 이 파일이 씀 (5): ui-core:components/foundations/ typography.tsx; ui-core:icons/ Column.tsx, Table.tsx; ui:components/common/SelectionCardGroup/ SelectionCardGroup.interface.ts; ui:enums/ TestSuite.enum.ts

## FormFieldDocs.ts
- 이 파일을 씀 (3): ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx; ui:components/observability/Alerts/ AlertAiFormFields.component.tsx; ui:hooks/ useFormFieldDocs.ts
- 이 파일이 씀 (2): ui:rest/ miscAPI.ts; ui:utils/i18next/ LocalUtil.interface.ts

## FormHintDocUtils.ts
- 이 파일을 씀 (2): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx

## IncidentManagerUtils.ts
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/TestCaseStatus/ InlineTestCaseIncidentStatus.component.tsx; ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx
- 이 파일이 씀 (3): ui:rest/ incidentManagerAPI.ts, tasksAPI.ts; ui:utils/ EntityPureUtils.ts
- 쓰는 스키마 (3): schema:api/tests/ createTestCaseResolutionStatus.json; schema:tests/ resolved.json, testCaseResolutionStatus.json

## TestCaseExport.utils.ts
- 이 파일을 씀 (2): ui:utils/ TestCaseUtils.tsx; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (1): ui:rest/ testAPI.ts

## TestSummaryGraphUtils.ts
- 이 파일을 씀 (9): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.utils.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.utils.ts; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.utils.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts, TestSummaryGraph.tsx, TestSummaryRunList.tsx, TestSummaryStatusKey.tsx, useSelectedRunInUrl.ts; ui:components/Database/Profiler/TestSummaryCustomTooltip/ TestSummaryCustomTooltip.component.tsx
- 이 파일이 씀 (8): ui-core:charts/ types.ts; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:constants/ profiler.constant.ts; ui:utils/ ChartUtils.tsx, DataInsightPureUtils.ts, TaskNavigationUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/observability/data-quality/ testCaseThreshold.utils.ts
- 쓰는 스키마 (2): schema:entity/tasks/ task.json; schema:tests/ testCase.json
