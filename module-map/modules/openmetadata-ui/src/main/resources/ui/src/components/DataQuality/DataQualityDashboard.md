# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/DataQualityDashboard

데이터 품질 대시보드 본체. DataQualityDashboard 가 섹션(DqDashboardSectionContent)을 그리고 useDataQualityDashboardFilters 로 필터를 관리한다.

## DataQualityDashboard.component.tsx
- 이 파일을 씀 (5): ui:pages/DataQuality/ DataQualityClassBase.ts; ui:pages/TagPage/ TagPage.tsx; ui:utils/ DataProductUtils.tsx; ui:utils/Domain/ LazyDomainComponents.tsx; ui:utils/Glossary/ GlossaryTermClassBase.ts
- 이 파일이 씀 (16): ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ ChevronDown.tsx; ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.interface.ts, DqDashboardSectionContent.component.tsx, useDataQualityDashboardFilters.ts; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/common/FilterSelectDropdown/ FilterSelectDropdown.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, GlossaryTermPicker.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:constants/ DataQuality.constants.ts; ui:utils/ AdvancedSearchPureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## DataQualityDashboard.interface.ts
- 이 파일을 씀 (3): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx, DqDashboardSectionContent.component.tsx, useDataQualityDashboardFilters.ts

## DqDashboardSectionContent.component.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/observability/DataQuality/Dashboard/ DataQualityDashboard.tsx
- 이 파일이 씀 (15): ui-core:components/base/grid/ grid.tsx; ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget/ IncidentTimeChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget/ IncidentTypeAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget/ StatusByDimensionCardWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/ TestCaseStatusAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx; ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.interface.ts; ui:constants/ DataQuality.constants.ts, TestSuite.constant.ts; ui:enums/ DataQuality.enum.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:utils/ ObservabilityRouterClassBase.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## useDataQualityDashboardFilters.ts
- 이 파일을 씀 (5): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/observability/DataQuality/Dashboard/ DataQualityDashboard.tsx, DqFilterBar.types.ts, DqFilterChip.tsx, DqSearchFilterChip.tsx
- 이 파일이 씀 (10): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.interface.ts; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:constants/ DataQuality.constants.ts, char.constants.ts, constants.ts, profiler.constant.ts; ui:enums/ search.enum.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json
