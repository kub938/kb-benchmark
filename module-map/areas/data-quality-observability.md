# 영역: data-quality-observability

테스트 케이스, 테스트 스위트, 인시던트, 프로파일러 등 데이터 품질과 옵저버빌리티 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataQuality
데이터 품질 화면 공통 타입. TestSuiteSearchParams, TestCaseSearchParams 등 검색 파라미터와 인시던트·차트 위젯 props 인터페이스를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataQuality.interface.ts); 없어진 이름: IncidentTimeMetricsType
- 이어진 모듈: schema:tests, ui:components/DataQuality/TestCases, ui:enums, ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget

## ui:components/DataQuality/AddDataQualityTest
데이터 품질 테스트 추가 화면의 타입 정의. AddDataQualityTestProps, TestCaseFormProps, TestSuiteIngestionDataType 등을 둔다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, schema:tests, schema:api/tests, schema:entity/data

## ui:components/DataQuality/AddDataQualityTest/components
데이터 품질 테스트 케이스 생성 폼. TestCaseFormDrawer 와 TestCaseFormBody 가 테스트 정의, 파라미터(ParameterFields), 테이블 비교(TableDiffFields), 스케줄을 받고 transformTestCaseFormData 가 요청 본문을 만든다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(ParameterFields.tsx, TableDiffFields.tsx, TestCaseFormBody.tsx, TestCaseFormDrawer.tsx, TestCaseFormV1.interface.ts, TestCaseSchedulerSection.tsx 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, schema:tests

## ui:components/DataQuality/AddTestCaseList
번들 테스트 스위트에 테스트 케이스를 추가하는 목록. AddTestCaseList 와 필터 컴포넌트, 선택 항목을 정리하는 AddTestCaseListForm.utils 가 있다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AddTestCaseList.component.tsx, AddTestCaseList.interface.ts, AddTestCaseListFilters.component.tsx, AddTestCaseListFilters.constants.ts, AddTestCaseListForm.utils.ts); 새 이름: isValidTestCaseSelection, isSelectAllPayload
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest/components, ui:rest, schema:tests

## ui:components/DataQuality/AddToBundleSuiteModal
테스트 케이스를 기존 번들 테스트 스위트에 추가하는 모달. AddToBundleSuiteModal 컴포넌트와 props 인터페이스를 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddToBundleSuiteModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui-core:, ui-core:components/application/modals

## ui:components/DataQuality/BundleSuiteForm
번들 테스트 스위트 생성 폼. BundleSuiteFormDrawer 와 BundleSuiteFormBody, buildCreateTestSuite·buildBundlePipelinePayload 로 요청 데이터를 만든다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(BundleSuiteForm.interface.ts, BundleSuiteFormBody.tsx, BundleSuiteFormDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui:constants, ui-core:components/application/form-field

## ui:components/DataQuality/ChartWidgets
데이터 품질 차트 위젯 공통 상수. 테스트 상태 파이 차트의 구간 순서(TEST_CASE_STATUS_PIE_SEGMENT_ORDER 등)를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChartWidgets.constants.ts); 새 이름: EMPTY_CHART_DATA, TEST_CASE_STATUS_CHART_STATUS, STATUS_ICON_CLASS, STATUS_ICON_COLOR_CLASS
- 이어진 모듈: schema:entity/feed, ui-core:charts, ui:components/DataQuality/ChartWidgets/DataStatisticWidget, ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget

## ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget
데이터 품질 대시보드의 데이터 자산 커버리지 파이 차트 위젯. DataAssetsCoveragePieChartWidget 이 테스트 적용 범위를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataAssetsCoveragePieChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Visualisations/Chart, ui:utils, ui:utils/DataQuality, ui-core:components/base/card

## ui:components/DataQuality/ChartWidgets/DataStatisticWidget
데이터 품질 대시보드의 통계 카드 위젯. DataStatisticWidget 이 전체 수치 통계를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataStatisticWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/divider, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget
데이터 품질 대시보드의 엔티티 건강 상태 파이 차트 위젯. EntityHealthStatusPieChartWidget 이 건강한 자산과 아닌 자산 비율을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityHealthStatusPieChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Visualisations/Chart, ui:utils/DataQuality, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget
인시던트 처리 시간 지표를 보여주는 차트 위젯. IncidentTimeChartWidget 이 데이터 품질 대시보드에 표시된다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IncidentTimeChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget
인시던트 유형별 추이를 영역 차트로 보여주는 위젯. IncidentTypeAreaChartWidget 이 대시보드에서 쓰인다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IncidentTypeAreaChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations, ui:components/DataQuality

## ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget
데이터 품질 차원(dimension)별 상태를 카드로 보여주는 위젯. StatusByDimensionCardWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(StatusByDimensionCardWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality, ui:components/DataQuality/ChartWidgets/StatusCardWidget, ui:components/DataQuality/DataQualityDashboard, ui:constants

## ui:components/DataQuality/ChartWidgets/StatusCardWidget
성공, 실패, 중단 같은 상태 개수를 카드로 보여주는 StatusCardWidget. StatusData 와 props 인터페이스를 함께 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(StatusCardWidget.component.tsx, StatusCardWidget.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils/DataQuality, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget
테스트 케이스 상태 변화를 시간별 영역 차트로 보여주는 TestCaseStatusAreaChartWidget. 데이터 품질 대시보드에서 쓰인다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseStatusAreaChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/feed, ui-core:components/base/skeleton, ui-core:components/base/tooltip

## ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget
테스트 케이스 상태 비율을 파이 차트로 보여주는 TestCaseStatusPieChartWidget. 성공, 실패, 중단 구간을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseStatusPieChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Visualisations/Chart, ui:utils/DataQuality, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/CustomMetricForm
커스텀 메트릭 입력 폼. CustomMetricForm 컴포넌트, CustomMetricFormDrawer 서랍 화면과 CustomMetricFormProps 타입을 둔다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomMetricFormDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, schema:tests, ui-core:components/base/input

## ui:components/DataQuality/DataQualityDashboard
데이터 품질 대시보드 본체. DataQualityDashboard 가 섹션(DqDashboardSectionContent)을 그리고 useDataQualityDashboardFilters 로 필터를 관리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataQualityDashboard.component.tsx, DqDashboardSectionContent.component.tsx, useDataQualityDashboardFilters.ts); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/observability/DataQuality/Dashboard, ui:utils, schema:tests

## ui:components/DataQuality/DataQualityIndicator
테이블이나 항목의 데이터 품질 상태 표시기. getDataQualityIndicatorLevel 이 실패한 테스트와 미해결 인시던트 수(countUnresolvedIncidents)로 수준을 정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataQualityIndicator.utils.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:pages/TableDetailsPageV1, schema:configuration, schema:tests

## ui:components/DataQuality/IncidentManager
테스트 케이스 인시던트 관리 화면이 공유하는 zustand 저장소 useTestCaseStore. 현재 선택한 테스트 케이스 상태를 보관한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useTestCase.store.ts); 새 이름: keepFetchedOnlyFields
- 이어진 모듈: ui:components/Database/Profiler/TestSummary, schema:tests, ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData, ui:components/DataQuality/IncidentManager/RunDetailsCard

## ui:components/DataQuality/IncidentManager/DimensionalityTab
인시던트 관리 화면의 차원(Dimensionality) 탭. DimensionalityTab 이 차원별 테스트 결과를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DimensionalityTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap, ui:components/common/StatusBadge, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap
차원별 테스트 결과를 일별 히트맵으로 보여주는 DimensionalityHeatmap. 결과 변환은 DimensionalityHeatmap.utils, 스크롤은 useScrollIndicator 가 맡는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DimensionalityHeatmap.component.tsx, HeatmapCellTooltip.component.tsx, useScrollIndicator.hook.ts); 이름은 그대로
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui-core:icons, ui:components/DataQuality/IncidentManager/DimensionalityTab

## ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData
실패한 테스트 케이스의 샘플 데이터를 보여주는 FailedTestCaseSampleData 컴포넌트. 인시던트 상세에서 쓰인다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FailedTestCaseSampleData.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui:components/Database/SampleDataTable, ui:enums

## ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader
테스트 케이스 상세 상단의 인시던트 헤더. 마지막 실행 배너(TestCaseLastRunBanner), 인시던트 정보와 useTestCaseIncidentHeader 훅이 있다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 11개 바뀜(ExpandableBannerText.tsx, IncidentDetails.component.tsx, IncidentManagerPageHeader.component.tsx, LastRunBannerLayout.component.tsx, LastRunTime.component.tsx, ResultExpected.component.tsx 외 5개); 새 이름: getNotRunMessageKey
- 이어진 모듈: ui:utils, ui-core:icons, schema:tests, ui-core:components/foundations

## ui:components/DataQuality/IncidentManager/RunDetailsCard
테스트 케이스 인시던트 화면의 실행 상세 카드(RunDetailsCard). getRunDetails 와 formatExpectation 으로 기대값과 실제값, 비교 막대, 실행 시간, 상태별 스타일을 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(RunDetailsCard.constants.ts, RunDetailsCard.tsx, RunDetailsCard.utils.ts); 없어진 이름: formatRunDuration
- 이어진 모듈: ui:components/Database/Profiler/TestSummary, ui-core:icons, schema:tests, ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader

## ui:components/DataQuality/IncidentManager/RunExecutionError
테스트 실행 오류 카드(RunExecutionError). 오류 메시지를 세 줄로 줄여 보여 주고 parseTraceback 이 파이썬 트레이스백을 줄 종류별로 나눠 색을 입힌다.
- 파일 2개
- 이어진 모듈: ui:components/observability/TestCaseDetail/RunTestCaseButton, schema:tests, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/DataQuality/IncidentManager/Severity
인시던트 관리자의 심각도(Severity) 표시와 변경 UI. InlineSeverity 컬럼 칩, SeverityModal 선택 모달, getSeverityLabel 이 심각도 라벨을 만든다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Severity.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/observability/IncidentManager/IncidentGroups, schema:tests, ui-core:components/foundations, ui:constants

## ui:components/DataQuality/IncidentManager/SqlQueryTab
테스트 케이스 상세의 SQL 쿼리 탭. SqlQueryTab 이 테스트에 쓰인 SQL 을 보여주고 수정을 연다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SqlQueryTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/IncidentManager/IncidentManagerDetailPage, schema:tests, ui-core:components/base/buttons

## ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal
테스트 케이스에 SQL 쿼리를 추가하거나 수정하는 모달. AddSqlQueryFormModal 컴포넌트와 props 인터페이스.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddSqlQueryFormModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui-core:components/base/input, ui:constants, ui:rest

## ui:components/DataQuality/IncidentManager/TestCaseIncidentTab
테스트 케이스 상세의 인시던트 탭. TestCaseIncidentTab 이 인시던트 상태 이력과 작업 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseIncidentTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui-core:icons, ui:components/ActivityFeed/ActivityFeedProvider

## ui:components/DataQuality/IncidentManager/TestCaseResultTab
인시던트 관리의 테스트 케이스 결과 탭. useTestCaseResultTab이 테스트 정의, 권한, 파라미터, 버전별 설명·태그를 준비하고 편집 가능 여부를 판단한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TestCaseResultTab.component.tsx, TestCaseResultTab.utils.ts, useTestCaseResultTab.tsx); 새 이름: formatParameterValue, getResultTabGridClass; 없어진 이름: getSidePanelColSpanClass
- 이어진 모듈: schema:tests, ui:utils, ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard, ui:hooks

## ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard
테스트 케이스 결과 탭의 구성 카드. 파라미터 행, 대상 SQL 코드 블록(tokenizeSqlLine), 테스트 정의 이름과 카테고리 표시를 담당한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TestCaseConfigurationCard.tsx, TestCaseConfigurationCard.types.ts, TestCaseConfigurationCard.utils.ts); 새 이름: getConfiguredThresholdSentence
- 이어진 모듈: schema:tests, ui:components/DataQuality/IncidentManager/TestCaseResultTab, ui:utils, ui-core:icons

## ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseTestSuitesCard
테스트 케이스가 속한 테스트 스위트를 보여 주는 TestCaseTestSuitesCard. getTestSuiteLink가 스위트 종류별 이동 링크를 만든다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseTestSuitesCard.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui-core:icons, ui-core:components/base/buttons

## ui:components/DataQuality/IncidentManager/TestCaseStatus
테스트 케이스 인시던트 상태 표시와 변경 UI. TestCaseIncidentManagerStatus 와 InlineTestCaseIncidentStatus 컴포넌트가 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(InlineTestCaseIncidentStatus.component.tsx, TestCaseIncidentManagerStatus.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus, ui:constants, ui:utils, ui:rest

## ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus
인시던트 상태를 인라인으로 바꾸는 팝오버 부품. ChipTrigger 가 상태 칩을, FailureReasonChipGroup 이 실패 사유 칩을, IncidentStatusPopoverShell 과 Header 가 팝오버 틀을 그린다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChipTrigger.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DataQuality/IncidentManager/TestCaseStatus, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/DataQuality/SummaryPannel
데이터 품질 요약 패널. useTestSummaryCards 가 TestSummary 로 전체 테스트, 건강한 자산, 커버리지 카드를 만들고 SummaryDonut 이 도넛을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(PieChartSummaryPanel.component.tsx, SummaryDonut.component.tsx, SummaryPanel.interface.ts); 이름은 그대로
- 이어진 모듈: ui:components/observability/DataQuality, ui-core:charts, ui-core:icons, ui:components/DataQuality/SummaryPannel/SummaryPieChartCard

## ui:components/DataQuality/SummaryPannel/SummaryPieChartCard
데이터 품질 요약 패널의 파이 차트 카드. SummaryPieChartCard 컴포넌트가 하나의 요약 수치를 파이 차트로 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SummaryPieChartCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/SummaryPannel, ui-core:charts, ui-core:components/base/box, ui-core:components/base/card

## ui:components/DataQuality/TestCaseStatusModal
테스트 케이스 상태를 수동 변경하는 모달. TestCaseStatusModal 이 선택한 상태와 사유를 받아 제출한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TestCaseStatusModal.component.tsx, TestCaseStatusModal.interface.ts); 새 이름: TestCaseStatusFormValues
- 이어진 모듈: schema:tests, ui:rest, ui:utils, ui-core:components/base/input

## ui:components/DataQuality/TestCases
데이터 품질 테스트 케이스 목록 화면(TestCases). 목록 조회 useTestCaseList, 필터 useTestCaseFilters, 행 수정 useTestCaseActions 훅과 ClassicTestCaseFilter 를 둔다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(ClassicTestCaseFilter.tsx, TestCaseListTableHeader.component.tsx, TestCases.component.tsx, useTestCaseFilterOptions.tsx, useTestCaseFilters.ts, useTestCaseList.ts 외 1개); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui:pages/DataQuality, ui:enums

## ui:components/DataQuality/TestSuite/TestSuiteList
데이터 품질의 테스트 스위트 목록 탭. TestSuites 와 TestSuitesTable, useTestSuitesData·useTestSuiteFilters 훅이 조회, 필터, 정렬을 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(TestSuiteListPanel.component.tsx, TestSuites.component.tsx, TestSuitesTable.component.tsx, useTestSuiteFilters.ts, useTestSuitesData.ts, useTestSuitesListPage.ts); 이름은 그대로
- 이어진 모듈: ui:pages/DataQuality, ui:utils, ui-core:icons, ui:enums

## ui:components/DataQuality/TestSuite/TestSuitePipelineTab
테스트 스위트 상세의 파이프라인 탭. TestSuitePipelineTab 이 스위트에 연결된 수집 파이프라인 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuitePipelineTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:enums, ui:components/common/NextPrevious

## ui:components/IncidentManager
인시던트 관리자 목록 화면(IncidentManager). 목록 조회, URL 필터, 담당자 옵션, 행별 권한, 심각도·상태·담당자 변경을 각각 훅으로 나눠 맡는다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(IncidentManager.component.tsx, IncidentManagerTable.component.tsx, useIncidentActions.ts, useIncidentFilterOptions.ts, useIncidentFilters.ts, useIncidentList.ts 외 2개); 새 이름: useIncidentAssignees
- 이어진 모듈: ui:utils, ui:rest, ui:constants, schema:tests

## ui:components/TestLibrary/TestDefinitionDetailsPanel
테스트 라이브러리의 테스트 정의 상세 패널. TestDefinitionDetailsPanel 과 useTestDefinitionTestCases 가 해당 정의를 쓰는 테스트 케이스를 페이지로 불러온다.
- 파일 2개
- 이어진 모듈: ui:constants, schema:tests, ui-core:, ui-core:components/application/slideout-menus

## ui:components/TestLibrary/TestDefinitionForm
테스트 라이브러리에서 테스트 정의를 만들고 수정하는 폼. transformTestDefinitionFormData 가 폼 값을 생성 payload 와 편집 패치로 바꾼다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(TestDefinitionForm.component.tsx, TestDefinitionForm.interface.ts, TestDefinitionFormBody.tsx, testDefinitionFormDocs.ts, transformTestDefinitionFormData.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, schema:tests, ui:utils, ui-core:components/base/buttons

## ui:components/TestLibrary/TestDefinitionList
테스트 라이브러리의 테스트 정의 목록 화면. 데이터, 필터, 모달, 행별 권한을 각 훅으로 나누고 TestDefinitionTable 이 표를 그린다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(TestDefinitionList.component.tsx, TestDefinitionTable.component.tsx, TestDefinitionTable.interface.ts, useTestDefinitionData.ts, useTestDefinitionFilters.ts, useTestDefinitionListPage.ts 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui:constants, ui-core:icons

## ui:components/observability
Observability 모듈의 공통 상수와 브레드크럼. OBSERVABILITY_ROUTES, 알럿 수 쿼리 키, getObservabilityRootBreadcrumb 이 있다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(observability.constants.ts, observabilityBreadcrumb.utils.ts); 새 이름: OBSERVABILITY_PAGE_LAYOUT_CLASS
- 이어진 모듈: ui:components/observability/Alerts, ui:components/observability/DataQuality, ui:components/observability/IncidentManager, ui:components/observability/TestCaseDetail

## ui:components/observability/Alerts
AI 알림(Alerts) 화면. 알림 목록·상세·편집 모달, 알림 폼과 대상(destination) 입력, 규칙 섹션, 검증, 진단·최근 이벤트 탭, 이벤트 개수를 맡는다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 19개 바뀜(AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiEventCounts.tsx, AlertAiForm.component.tsx, AlertAiFormFields.component.tsx 외 13개); 새 이름: AlertAiRuleSectionProps, getAlertFieldAccess, resolveAlertAiArgumentLabels; 없어진 이름: ALERT_AI_DEFAULT_DOWNSTREAM_DEPTH, AlertAiFormValue, RuleSectionField, getRuleEventTypes, getAlertAiFqnSearchIndexes, getAlertAiSourceItems, NOTIFICATION_ALERT_KIND
- 이어진 모듈: ui:utils, ui-core:icons, schema:events, ui:constants

## ui:components/observability/DataQuality
데이터 품질 페이지와 요약 패널. DataQualityPage 가 탭을 구성하고 DqSummaryPanel 이 테스트 상태별 요약 카드를 그린다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataQualityPage.tsx, DqSummaryPanel.constants.ts, DqSummaryPanel.tsx); 새 이름: SEGMENT_STATUS; 없어진 이름: SEGMENT_COLORS
- 이어진 모듈: ui:components/DataQuality/SummaryPannel, ui-core:charts, ui-core:icons, schema:tests

## ui:components/observability/DataQuality/Dashboard
Data Quality 대시보드 탭 DataQualityDashboard. 필터 막대(DqFilterBar), 필터 칩, 섹션 카드(DqSectionCard)로 구성된다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataQualityDashboard.tsx, DqFilterChip.tsx, DqSearchFilterChip.tsx, dqFilterChip.utils.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/DataQualityDashboard, ui-core:components/base/box, ui-core:icons, ui:components/common/GlossaryTermPicker

## ui:components/observability/DataQuality/TestCases
데이터 품질의 Test Cases 탭. TestCases 가 useTestCaseListPage 훅으로 필터 바, 요약, 테스트 케이스 표를 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCases.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/TestCases, ui:utils, ui:components/observability/DataQuality, ui:pages/DataQuality

## ui:components/observability/DataQuality/TestSuites
데이터 품질의 Test Suites 탭. TestSuites 가 테스트 스위트 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuites.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/observability/DataQuality, ui:utils

## ui:components/observability/IncidentManager
인시던트 매니저 페이지. IncidentManagerPage 와 IncidentManagerPageWidgets 가 인시던트 목록과 위젯을 구성한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IncidentManagerPage.tsx, IncidentManagerPageWidgets.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/observability/IncidentManager/IncidentGroups, ui:components/observability, ui:utils

## ui:components/observability/IncidentManager/IncidentGroups
인시던트 관리의 그룹 보기. 차원별로 묶은 IncidentGroupsView, 그룹 상세·드로어, 필터, 추세 스파크라인, 상태 일괄 변경(useIncidentGroupBulkUpdate)과 실패 모달을 맡는다.
- 파일 24개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 22개 바뀜(IncidentGroupBulk.utils.ts, IncidentGroupBulkStatusModal.tsx, IncidentGroupByDropdown.tsx, IncidentGroupDetail.tsx, IncidentGroupDrawer.tsx, IncidentGroupIncidents.utils.ts 외 16개); 새 이름: getNextIncidentPage, getIncidentPageCount, getAdjacentIncidentPage, INCIDENT_GROUP_SORT_FIELD_PARAM, INCIDENT_GROUP_SORT_TYPE_PARAM, IncidentPage, isRising, countRisingIncidentGroups, parseIncidentGroupSort; 없어진 이름: INCIDENT_GROUPS_PAGE_SIZE, INCIDENT_GROUPS_PAGE_SIZE_OPTIONS, isRecurring, countRecurringIncidentGroups
- 이어진 모듈: ui-core:icons, schema:tests, ui:utils, ui:constants

## ui:components/observability/ObservabilityLayout
Observability 화면 공통 레이아웃. ObservabilityLayout 이 하위 페이지를 감싼다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ObservabilityLayout.tsx); 이름은 그대로
- 이어진 모듈: ui:components/platform/ai-shell, ui:components/DataQuality/AddDataQualityTest/components, ui:components/DataQuality/BundleSuiteForm, ui:components/observability/ObservabilityModule

## ui:components/observability/ObservabilityModule
Observability 앱 모듈 정의. observabilityModule 이 메뉴 항목과 라우트를 등록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(observability.module.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/observability/Alerts, schema:entity/policies, ui:components/AppRouter

## ui:components/observability/TestCaseDetail
테스트 케이스 상세 페이지. TestCaseDetail 이 테스트 케이스 정보, 결과, 인시던트를 보여주고 TestCaseDetailProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseDetail.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader

## ui:components/observability/TestCaseDetail/RunTestCaseButton
테스트 케이스 상세의 실행 버튼 RunTestCaseButton. useRunTestCase 가 권한, 실행 가능한 파이프라인(getRunnablePipeline), 진행 중 여부와 비활성 사유를 계산한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RunTestCaseButton.tsx, useRunTestCase.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:tests, ui:components/DataQuality/IncidentManager/RunExecutionError

## ui:components/observability/TestLibrary
Test Library 페이지. TestLibraryPage 가 테스트 정의 목록을 보여주고 TestDefinitionFilterBar 가 필터를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TestDefinitionFilterBar.tsx, TestLibraryPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:components/TestLibrary/TestDefinitionList, ui:components/observability

## ui:components/observability/TestSuiteDetail
테스트 스위트 상세 페이지. TestSuiteDetail 이 스위트의 테스트 케이스와 편집 권한(EditTests, EditAll)에 따른 동작을 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuiteDetail.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddTestCaseList, ui:components/common/EmptyPlaceholder, ui:components/observability

## ui:components/observability/common/FilterChip
Observability 공통 필터 칩 컴포넌트. FilterBar 와 FilterChip 이 변형(FilterChipVariant)별 필터 UI 를 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(FilterBar.tsx, FilterChip.tsx); 없어진 이름: FilterChipVariant
- 이어진 모듈: ui-core:icons, ui:components/DataQuality/TestCases, ui-core:, ui-core:components/base/box

## ui:components/observability/data-quality/ThresholdPreview
데이터 품질 임계값 미리보기. ThresholdPreview 가 임계값을 "10 row(s)"나 "1% of non-null values" 같은 문장으로 풀어 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ThresholdPreview.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:utils/observability/data-quality, schema:entity/data, schema:tests

## ui:components/observability/profiler/ExecutionSource
프로파일러 실행 출처 표시. ExecutionSource 와 ProfileExecutionSource 가 프로파일 실행 방식을 보여 준다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs, ui:components/Visualisations/Chart

## ui:pages/DataQuality
데이터 품질 페이지. DataQualityProvider 와 useDataQualityProvider 가 탭·차트 필터 상태를 공유하고, DataQualityPage 가 탭 화면을 구성한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataQualityClassBase.ts, DataQualityPage.interface.ts, DataQualityPage.tsx, DataQualityProvider.tsx); 없어진 이름: DataQualityPageTabs, DataQualitySubTabs, DataQualityDashboardChartFilters
- 이어진 모듈: ui:utils, ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/DataQuality/TestCases, schema:tests

## ui:pages/DataQualitySettingsPage
데이터 품질 차원을 관리하는 설정 페이지. DataQualitySettingsPage 와 DimensionForm 으로 만들고 수정하며 DeleteDimensionModal 로 삭제한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataQualitySettingsPage.tsx, DeleteDimensionModal.tsx, DimensionForm.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui-core:components/foundations, ui-core:icons

## ui:pages/IncidentManager
인시던트 관리 목록 페이지. IncidentManagerPage 가 테스트 케이스 인시던트 목록을 보여주고, TestCasePageTabs 로 탭을 구분한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IncidentManager.interface.ts, IncidentManagerPage.tsx); 없어진 이름: TestCasePageTabs
- 이어진 모듈: ui:components/IncidentManager, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:constants, ui:utils

## ui:pages/IncidentManager/IncidentManagerDetailPage
테스트 케이스 상세·인시던트 상세 페이지. useTestCaseDetailPage 와 useTestCaseStore 가 데이터를 관리하고, 다음 실행 시각을 조회한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(IncidentManagerDetailPage.constants.ts, IncidentManagerDetailPage.tsx, IncidentManagerDetailPage.utils.ts, TestCaseClassBase.ts, TestCaseHeaderTitle.component.tsx, TestCaseTabBarExtraContent.component.tsx 외 2개); 없어진 이름: TEST_SUITE_PIPELINE_LIMIT, UseTestCaseStoreInterface, useTestCaseStore
- 이어진 모듈: ui:utils, ui-core:icons, ui:enums, schema:tests

## ui:pages/ProfilerConfigurationPage
프로파일러 설정 페이지. ProfilerConfigurationPage 가 데이터 타입별 메트릭 설정을 편집하고, utils 의 getProfilerConfigurationValues, getProfilerConfigurationPayload 가 폼 값과 요청 본문을 변환한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ProfilerConfigurationClassBase.ts, ProfilerConfigurationPage.tsx); 새 이름: SparkAgentConfigProps
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:constants, ui:utils, schema:configuration

## ui:pages/TestCaseVersionPage
테스트 케이스의 버전 이력을 비교해 보여 주는 TestCaseVersionPage. 선택한 버전의 정의와 변경 내용을 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:pages/TestLibrary
데이터 품질 테스트 정의 목록을 보여 주는 TestLibraryPage. 테스트 정의를 나열하고 관리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestLibraryPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/grid, ui:components/AppRouter, ui:components/PageLayoutV1, ui:components/TestLibrary/TestDefinitionList

## ui:pages/TestSuiteDetailsPage
테스트 스위트 상세 화면 TestSuiteDetailsPage.component 와 동기화 판별 유틸. isUnfilteredTestCaseRequest, isTestCaseListSynchronized 로 테스트 케이스 목록 갱신 상태를 판단한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TestSuiteDetailsPage.component.tsx, TestSuiteDetailsPage.interface.ts, TestSuiteDetailsPage.utils.ts); 새 이름: isTestCaseRemovalIndexed; 없어진 이름: shouldResetTestCaseLoading
- 이어진 모듈: ui:pages/TestSuiteDetailsPage/hooks, ui:utils, ui:rest, schema:tests

## ui:pages/TestSuiteDetailsPage/hooks
테스트 스위트 상세 화면의 훅 useTestSuiteDetailsPage. 번들 테스트 스위트의 데이터를 불러오고 핸들러를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useTestSuiteDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/TestSuiteDetailsPage, ui:utils, ui:hooks, schema:tests

## ui:pages/TestSuiteIngestionRedirect
테스트 스위트 수집 파이프라인 추가·수정 주소를 처리하는 리디렉션 페이지. TestSuiteIngestionRedirect 가 파이프라인 탭의 드로어 화면으로 이동시킨다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:components/common/Loader, ui:enums
