# openmetadata-ui/src/main/resources/ui/src/components/Database/Profiler/TableProfiler

테이블 프로파일러 본체. TableProfilerProvider 컨텍스트와 ColumnPickerMenu, ColumnSummary, SingleColumnProfile, ProfilerClassBase 가 있다.

## ColumnPickerMenu.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/DataObservability/TabFilters/ TabFilters.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx; ui:utils/ EntityNameUtils.ts, TablePureUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ container.json

## ColumnSummary.tsx
- 이 파일을 씀 (1): ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx
- 이 파일이 씀 (8): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui:components/Tag/TagsViewer/ TagsViewer.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/TableTags/ TableTags.utils.tsx
- 쓰는 스키마 (1): schema:entity/data/ container.json

## ProfilerClassBase.ts
- 이 파일을 씀 (2): ui:components/Database/Profiler/DataObservability/ DataObservabilityTab.tsx; ui:components/Database/Profiler/DataObservability/TabFilters/ TabFilters.tsx
- 이 파일이 씀 (7): ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TableProfiler/ TableProfiler.interface.ts; ui:components/Database/Profiler/TableProfiler/ColumnProfileTable/ ColumnProfileTable.tsx; ui:components/Database/Profiler/TableProfiler/IncidentsTab/ IncidentsTab.component.tsx; ui:components/Database/Profiler/TableProfiler/QualityTab/ QualityTab.component.tsx; ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx; ui:utils/i18next/ LocalUtil.tsx

## SingleColumnProfile.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/CustomMetricForm/ CustomMetricFormDrawer.tsx; ui:components/Database/Profiler/TableProfiler/ColumnProfileTable/ ColumnProfileTable.tsx
- 이 파일이 씀 (27): ui-core:charts/ palette.ts, pie-chart.tsx, types.ts, use-chart-palette.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Database/Profiler/ProfilerDetailsCard/ ProfilerDetailsCard.tsx; ui:components/Database/Profiler/ProfilerStateWrapper/ ProfilerStateWrapper.component.tsx; ui:components/Database/Profiler/TableProfiler/ ColumnSummary.tsx, TableProfilerProvider.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/Visualisations/Chart/ CardinalityDistributionChart.component.tsx, DataDistributionHistogram.component.tsx; ui:components/observability/profiler/ExecutionSource/ ProfileExecutionSource.tsx; ui:constants/ profiler.constant.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ tableAPI.ts; ui:utils/ DocumentationLinksClassBase.ts, NumberUtils.ts, TableProfilerUtils.interface.ts, TableProfilerUtils.ts, TablePureUtils.ts, TableShardingUtils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ container.json, table.json

## TableProfiler.interface.ts
- 이 파일을 씀 (8): ui:components/Database/Profiler/DataObservability/ DataObservabilityTab.tsx; ui:components/Database/Profiler/TableProfiler/ ProfilerClassBase.ts, TableProfilerProvider.tsx; ui:components/Database/Profiler/TableProfiler/ColumnProfileTable/ ColumnProfileTable.tsx; ui:components/Database/Profiler/TableProfiler/ProfilerProgressWidget/ ProfilerProgressWidget.tsx; ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal/ ProfilerSettingsModal.tsx; ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx; ui:components/common/TestIndicator/ TestIndicator.tsx
- 이 파일이 씀 (5): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormV1.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ testAPI.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:tests/ testCase.json

## TableProfilerProvider.tsx
- 이 파일을 씀 (8): ui:components/Database/Profiler/DataObservability/ DataObservabilityTab.tsx; ui:components/Database/Profiler/DataObservability/TabFilters/ TabFilters.tsx; ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx; ui:components/Database/Profiler/TableProfiler/ColumnProfileTable/ ColumnProfileTable.tsx; ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:components/Database/Profiler/TableProfiler/IncidentsTab/ IncidentsTab.component.tsx; ui:components/Database/Profiler/TableProfiler/QualityTab/ QualityTab.component.tsx; ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx
- 이 파일이 씀 (26): ui-core:icons/ Column.tsx, DateType.tsx, ProfileSampleType.tsx, RowCount.tsx, Size.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx, TestCaseFormV1.interface.ts; ui:components/DataQuality/CustomMetricForm/ CustomMetricFormDrawer.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TableProfiler/ TableProfiler.interface.ts; ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal/ ProfilerSettingsModal.tsx; ui:constants/ constants.ts, profiler.constant.ts; ui:enums/ entity.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ dataQualityDashboardAPI.ts, tableAPI.ts, testAPI.ts; ui:utils/ NumberUtils.ts, PermissionDerivation.ts, StringUtils.ts, TablePureUtils.ts, ToastUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ table.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:metadataIngestion/ databaseServiceProfilerPipeline.json; schema:tests/ testCase.json; schema:type/ include.json
