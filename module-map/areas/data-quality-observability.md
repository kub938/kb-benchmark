# 영역: data-quality-observability

테스트 케이스, 테스트 스위트, 인시던트, 프로파일러 등 데이터 품질과 옵저버빌리티 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataQuality
데이터 품질 화면 공통 타입. TestSuiteSearchParams, TestCaseSearchParams 등 검색 파라미터와 인시던트·차트 위젯 props 인터페이스를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataQuality.interface.ts); 없어진 이름: IncidentTimeMetricsType
- 이어진 모듈: schema:tests, ui:components/DataQuality/TestCases, ui:enums, ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget

## ui:components/DataQuality/AddDataQualityTest
테스트 케이스와 테스트 스위트 추가 화면의 공통 인터페이스. TestSuiteIngestion 과 rightPanelData 의 우측 패널 안내 문구를 둔다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddDataQualityTest.interface.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:utils, schema:tests, schema:entity/services/ingestionPipelines

## ui:components/DataQuality/AddDataQualityTest/components
테스트 케이스 생성/수정 폼. TestCaseFormDrawer, TestCaseFormBody, ParameterForm, TableDiffFields 와 transformTestCaseFormData 로 payload 를 만든다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(AddTestSuitePipeline.tsx, ParameterFields.tsx, ParameterForm.tsx, TestCaseFormBody.tsx, TestCaseFormDrawer.tsx, TestCaseFormV1.interface.ts 외 2개); 새 이름: toDataQualityDimensionItem
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, schema:tests

## ui:components/DataQuality/AddTestCaseList
번들 테스트 스위트에 테스트 케이스를 추가하는 목록. AddTestCaseList 와 필터 컴포넌트, 선택 항목을 정리하는 AddTestCaseListForm.utils 가 있다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(AddTestCaseList.component.tsx, AddTestCaseList.interface.ts, AddTestCaseListFilters.component.tsx, AddTestCaseListFilters.constants.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest/components, ui:rest, schema:tests

## ui:components/DataQuality/AddToBundleSuiteModal
테스트 케이스를 기존 번들 테스트 스위트에 추가하는 모달. AddToBundleSuiteModal 컴포넌트와 props 인터페이스를 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddToBundleSuiteModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/DataQuality/BundleSuiteForm
번들 테스트 스위트 생성 폼. BundleSuiteFormDrawer 와 BundleSuiteFormBody, buildCreateTestSuite·buildBundlePipelinePayload 로 요청 데이터를 만든다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(BundleSuiteFormBody.tsx, BundleSuiteFormDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui-core:components/application/form-field, ui:components/DataQuality/AddTestCaseList

## ui:components/DataQuality/ChartWidgets
데이터 품질 차트 위젯 공통 상수. 테스트 상태 파이 차트의 구간 순서(TEST_CASE_STATUS_PIE_SEGMENT_ORDER 등)를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChartWidgets.constants.ts); 새 이름: EMPTY_CHART_DATA
- 이어진 모듈: schema:entity/feed, ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget, ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget, ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget

## ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget
데이터 품질 대시보드의 데이터 자산 커버리지 파이 차트 위젯. DataAssetsCoveragePieChartWidget 이 테스트 적용 범위를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataAssetsCoveragePieChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/ChartWidgets/DataStatisticWidget
데이터 품질 대시보드의 통계 카드 위젯. DataStatisticWidget 이 전체 수치 통계를 표시한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/divider, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget
데이터 품질 대시보드의 엔티티 건강 상태 파이 차트 위젯. EntityHealthStatusPieChartWidget 이 건강한 자산과 아닌 자산 비율을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityHealthStatusPieChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Visualisations/Chart, ui:constants, ui:utils/DataQuality, ui-core:components/base/card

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
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(StatusCardWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget
테스트 케이스 상태 변화를 시간별 영역 차트로 보여주는 TestCaseStatusAreaChartWidget. 데이터 품질 대시보드에서 쓰인다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseStatusAreaChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/feed, ui-core:components/base/skeleton, ui-core:components/base/tooltip, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget
테스트 케이스 상태 비율을 파이 차트로 보여주는 TestCaseStatusPieChartWidget. 성공, 실패, 중단 구간을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseStatusPieChartWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Visualisations/Chart, ui:constants, ui:utils/DataQuality, ui-core:components/base/card

## ui:components/DataQuality/CustomMetricForm
테이블과 컬럼의 커스텀 메트릭을 추가하고 수정하는 폼. CustomMetricForm 컴포넌트와 CustomMetricFormProps 가 있다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:constants, schema:tests, ui:components/AppRouter

## ui:components/DataQuality/DataQualityDashboard
데이터 품질 대시보드 본체. DataQualityDashboard 가 섹션(DqDashboardSectionContent)을 그리고 useDataQualityDashboardFilters 로 필터를 관리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataQualityDashboard.component.tsx, DqDashboardSectionContent.component.tsx, useDataQualityDashboardFilters.ts); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/observability/DataQuality/Dashboard, ui:utils, schema:tests

## ui:components/DataQuality/IncidentManager/DimensionalityTab
인시던트 관리 화면의 차원(Dimensionality) 탭. DimensionalityTab 이 차원별 테스트 결과를 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap, ui:components/common/StatusBadge, ui:enums

## ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap
차원별 테스트 결과를 일별 히트맵으로 보여주는 DimensionalityHeatmap. 결과 변환은 DimensionalityHeatmap.utils, 스크롤은 useScrollIndicator 가 맡는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(HeatmapCellTooltip.component.tsx, useScrollIndicator.hook.ts); 이름은 그대로
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui:components/DataQuality/IncidentManager/DimensionalityTab, ui:components/common/StatusBadge

## ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData
실패한 테스트 케이스의 샘플 데이터를 보여주는 FailedTestCaseSampleData 컴포넌트. 인시던트 상세에서 쓰인다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FailedTestCaseSampleData.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui:components/Database/SampleDataTable, ui:enums

## ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader
테스트 케이스 상세 상단의 인시던트 헤더. 마지막 실행 배너(TestCaseLastRunBanner), 인시던트 정보와 useTestCaseIncidentHeader 훅이 있다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(ExpandableBannerText.tsx, IncidentDetails.component.tsx, IncidentManagerPageHeader.component.tsx, LastRunBannerLayout.component.tsx, TestCaseLastRunBanner.component.tsx, TestCaseLastRunBanner.constants.ts 외 3개); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui:pages/IncidentManager/IncidentManagerDetailPage, ui-core:components/base/buttons

## ui:components/DataQuality/IncidentManager/Severity
테스트 케이스 인시던트 심각도(Severity) 표시와 변경 UI. Severity, InlineSeverity, SeverityModal 컴포넌트로 구성된다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(InlineSeverity.component.tsx, Severity.component.tsx); 이름은 그대로
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui:constants, schema:entity/policies

## ui:components/DataQuality/IncidentManager/SqlQueryTab
테스트 케이스 상세의 SQL 쿼리 탭. SqlQueryTab 이 테스트에 쓰인 SQL 을 보여주고 수정을 연다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/IncidentManager/IncidentManagerDetailPage, schema:tests, ui:components/AppRouter

## ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal
테스트 케이스에 SQL 쿼리를 추가하거나 수정하는 모달. AddSqlQueryFormModal 컴포넌트와 props 인터페이스.
- 파일 2개
- 이어진 모듈: ui:enums, ui:constants, ui:rest, ui:utils

## ui:components/DataQuality/IncidentManager/TestCaseIncidentTab
테스트 케이스 상세의 인시던트 탭. TestCaseIncidentTab 이 인시던트 상태 이력과 작업 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseIncidentTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:components/ActivityFeed/ActivityFeedList, ui:components/ActivityFeed/ActivityFeedProvider

## ui:components/DataQuality/IncidentManager/TestCaseResultTab
인시던트 관리의 테스트 케이스 결과 탭. useTestCaseResultTab이 테스트 정의, 권한, 파라미터, 버전별 설명·태그를 준비하고 편집 가능 여부를 판단한다.
- 파일 5개
- 이어진 모듈: ui:utils, schema:tests, ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard, ui:hooks

## ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard
테스트 케이스 결과 탭의 구성 카드. 파라미터 행, 대상 SQL 코드 블록(tokenizeSqlLine), 테스트 정의 이름과 카테고리 표시를 담당한다.
- 파일 3개
- 이어진 모듈: schema:tests, ui:components/DataQuality/IncidentManager/TestCaseResultTab, ui-core:components/base/box, ui-core:components/foundations

## ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseTestSuitesCard
테스트 케이스가 속한 테스트 스위트를 보여 주는 TestCaseTestSuitesCard. getTestSuiteLink가 스위트 종류별 이동 링크를 만든다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:tests, ui-core:icons, ui-core:components/base/buttons

## ui:components/DataQuality/IncidentManager/TestCaseStatus
테스트 케이스 인시던트 상태 표시와 변경 UI. TestCaseIncidentManagerStatus 와 InlineTestCaseIncidentStatus 컴포넌트가 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(InlineTestCaseIncidentStatus.component.tsx, TestCaseIncidentManagerStatus.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus, ui:constants, ui:utils, ui:rest

## ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus
인라인 인시던트 상태 팝오버를 이루는 부품. ChipTrigger, FailureReasonChipGroup, IncidentScrollableList, IncidentStatusPopoverShell 등.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChipTrigger.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus, ui-core:components/base/buttons, ui-core:components/base/box, schema:tests

## ui:components/DataQuality/SummaryPannel
데이터 품질 요약 패널. useTestSummaryCards 가 TestSummary 로 전체 테스트, 건강한 자산, 커버리지 카드를 만들고 SummaryDonut 이 도넛을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SummaryDonut.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/observability/DataQuality, ui:components/DataQuality/SummaryPannel/SummaryPieChartCard, schema:tests, ui:components/DataQuality/TestCases

## ui:components/DataQuality/SummaryPannel/SummaryPieChartCard
데이터 품질 요약 패널의 파이 차트 카드. SummaryPieChartCard 컴포넌트가 하나의 요약 수치를 파이 차트로 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/SummaryPannel, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/TestCaseStatusModal
테스트 케이스 상태를 수동 변경하는 모달. TestCaseStatusModal 이 선택한 상태와 사유를 받아 제출한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestCaseStatusModal.component.tsx); 이름은 그대로
- 이어진 모듈: schema:tests, ui:utils, ui:rest, ui:constants

## ui:components/DataQuality/TestCases
데이터 품질 테스트 케이스 목록. TestCases 컴포넌트와 필터(useTestCaseFilters), 목록 조회(useTestCaseList), 행 상태 수정(useTestCaseActions) 훅이 있다.
- 파일 9개
- 이어진 모듈: ui:constants, ui:utils, ui:pages/DataQuality, ui:enums

## ui:components/DataQuality/TestSuite/TestSuiteList
데이터 품질의 테스트 스위트 목록 탭. TestSuites 와 TestSuitesTable, useTestSuitesData·useTestSuiteFilters 훅이 조회, 필터, 정렬을 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(TestSuiteListPanel.component.tsx, TestSuites.component.tsx, TestSuitesTable.component.tsx, useTestSuiteFilters.ts, useTestSuitesData.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/DataQuality, ui:enums, schema:tests

## ui:components/DataQuality/TestSuite/TestSuitePipelineTab
테스트 스위트 상세의 파이프라인 탭. TestSuitePipelineTab 이 스위트에 연결된 수집 파이프라인 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuitePipelineTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/ErrorWithPlaceholder, ui:components/common/NextPrevious

## ui:components/IncidentManager
인시던트 매니저 목록 화면. 테이블 컴포넌트와 필터, 목록 조회, 행 권한, 담당자·심각도 변경을 나눈 useIncident* 훅들을 담는다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(IncidentManager.component.tsx, IncidentManagerTable.component.tsx, useIncidentFilters.ts, useIncidentList.ts, useIncidentManagerListPage.ts, useIncidentRowPermissions.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui:rest, ui:pages/IncidentManager

## ui:components/TestLibrary/TestDefinitionForm
테스트 라이브러리에서 테스트 정의를 만들고 수정하는 폼. transformTestDefinitionFormData 가 폼 값을 생성 payload 와 편집 패치로 바꾼다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TestDefinitionForm.component.tsx, TestDefinitionFormBody.tsx, transformTestDefinitionFormData.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui:utils, schema:tests, ui:components/common/atoms/drawer

## ui:components/TestLibrary/TestDefinitionList
테스트 라이브러리의 테스트 정의 목록 화면. 데이터, 필터, 모달, 행별 권한을 각 훅으로 나누고 TestDefinitionTable 이 표를 그린다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(TestDefinitionList.component.tsx, TestDefinitionTable.component.tsx, TestDefinitionTable.interface.ts, useTestDefinitionData.ts, useTestDefinitionFilters.ts, useTestDefinitionListPage.ts 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:tests, ui:components/common/NextPrevious

## ui:components/observability
Observability 모듈의 공통 상수와 브레드크럼. OBSERVABILITY_ROUTES, 알럿 수 쿼리 키, getObservabilityRootBreadcrumb 이 있다.
- 파일 2개
- 이어진 모듈: ui:components/observability/Alerts, ui:components/observability/DataQuality, ui:components/observability/IncidentManager, ui:components/observability/TestCaseDetail

## ui:components/observability/Alerts
Observability 알럿 화면. 알럿 목록, 상세, 편집 모달, 폼 필드, 대상 설정, 알림 템플릿, 진단 탭과 최근 이벤트 탭, validateAlertAiForm 검증이 있다.
- 파일 30개
- 이어진 모듈: ui:utils, schema:events, ui:constants, ui-core:components/base/box

## ui:components/observability/DataQuality
데이터 품질 페이지와 요약 패널. DataQualityPage 가 탭을 구성하고 DqSummaryPanel 이 테스트 상태별 요약 카드를 그린다.
- 파일 3개
- 이어진 모듈: ui:components/DataQuality/SummaryPannel, ui:constants, schema:tests, ui:components/Entity/EntityExportModalProvider

## ui:components/observability/DataQuality/Dashboard
데이터 품질 대시보드 탭. DataQualityDashboard 와 DqFilterBar, DqDateRangeFilter, 필터 칩, DqSectionCard 가 필터와 위젯 영역을 구성하고 calendarDate.utils 가 날짜를 변환한다.
- 파일 9개
- 이어진 모듈: ui:components/DataQuality/DataQualityDashboard, ui-core:components/base/box, ui:components/Database/Profiler/TestSummary, ui:components/common/GlossaryTermPicker

## ui:components/observability/DataQuality/TestCases
데이터 품질의 Test Cases 탭. TestCases 가 useTestCaseListPage 훅으로 필터 바, 요약, 테스트 케이스 표를 구성한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/TestCases, ui:components/observability/DataQuality, ui:pages/DataQuality

## ui:components/observability/DataQuality/TestSuites
데이터 품질의 Test Suites 탭. TestSuites 가 테스트 스위트 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/observability/DataQuality, ui:utils, ui-core:components/application/empty-placeholder

## ui:components/observability/IncidentManager
인시던트 매니저 페이지. IncidentManagerPage 와 IncidentManagerPageWidgets 가 인시던트 목록과 위젯을 구성한다.
- 파일 2개
- 이어진 모듈: ui:constants, ui:components/IncidentManager, ui:components/observability, ui:enums

## ui:components/observability/IncidentManager/IncidentGroups
인시던트 그룹별 보기. IncidentGroupsView, IncidentGroupByDropdown, useIncidentGroups 가 URL 의 Group by 값(parseIncidentGroupBy)에 따라 그룹 목록을 조회한다.
- 파일 6개
- 이어진 모듈: schema:tests, ui-core:icons, schema:type, ui-core:components/base/box

## ui:components/observability/ObservabilityLayout
Observability 화면 공통 레이아웃. ObservabilityLayout 이 하위 페이지를 감싼다.
- 파일 1개
- 이어진 모듈: ui:components/platform/ai-shell, ui:components/DataQuality/AddDataQualityTest/components, ui:components/DataQuality/BundleSuiteForm, ui:components/observability/ObservabilityModule

## ui:components/observability/ObservabilityModule
Observability 앱 모듈 정의. observabilityModule 이 메뉴 항목과 라우트를 등록한다.
- 파일 1개
- 이어진 모듈: ui:components/observability/Alerts, schema:entity/policies, ui:components/AppRouter, ui:components/Settings/Applications/plugins

## ui:components/observability/ObservabilityPageShell
Observability 페이지 공통 셸. ObservabilityPageShell 이 페이지 제목, 브레드크럼, 본문 영역의 틀을 제공한다.
- 파일 1개
- 이어진 모듈: ui:components/observability/Alerts, ui:components/common/DocumentTitle, ui:components/observability/DataQuality, ui:components/observability/IncidentManager

## ui:components/observability/TestCaseDetail
테스트 케이스 상세 페이지. TestCaseDetail 이 테스트 케이스 정보, 결과, 인시던트를 보여주고 TestCaseDetailProps 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader, ui:enums, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:components/observability/TestCaseDetail/RunTestCaseButton
테스트 케이스 실행 버튼. RunTestCaseButton 과 getRunnablePipeline, getTriggerPermissions, getRunDisabledReasonKey 가 실행할 파이프라인, 권한, 진행 상태를 판단한다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, ui:context/PermissionProvider, ui:enums

## ui:components/observability/TestLibrary
Test Library 페이지. TestLibraryPage 가 테스트 정의 목록을 보여주고 TestDefinitionFilterBar 가 필터를 제공한다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/buttons, ui:components/TestLibrary/TestDefinitionList, ui:constants, ui-core:

## ui:components/observability/TestSuiteDetail
테스트 스위트 상세 페이지. TestSuiteDetail 이 스위트의 테스트 케이스와 편집 권한(EditTests, EditAll)에 따른 동작을 처리한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddTestCaseList, ui:components/observability, ui:enums

## ui:components/observability/common/FilterChip
Observability 공통 필터 칩 컴포넌트. FilterBar 와 FilterChip 이 변형(FilterChipVariant)별 필터 UI 를 그린다.
- 파일 2개
- 이어진 모듈: ui:components/DataQuality/TestCases, ui:components/observability/DataQuality/Dashboard, ui-core:, ui-core:components/base/box

## ui:components/observability/data-quality/ThresholdPreview
데이터 품질 임계값 미리보기. ThresholdPreview 가 임계값을 "10 row(s)"나 "1% of non-null values" 같은 문장으로 풀어 보여준다.
- 파일 2개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, schema:entity/data, schema:tests, ui-core:components/application/form-field

## ui:pages/DataQuality
데이터 품질 페이지. DataQualityProvider 와 useDataQualityProvider 가 탭·차트 필터 상태를 공유하고, DataQualityPage 가 탭 화면을 구성한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DataQualityClassBase.ts, DataQualityPage.interface.ts, DataQualityPage.tsx, DataQualityProvider.tsx); 없어진 이름: DataQualityDashboardChartFilters
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/DataQuality/TestCases, ui:utils, schema:tests

## ui:pages/DataQualitySettingsPage
데이터 품질 차원을 관리하는 설정 페이지. DataQualitySettingsPage 와 DimensionForm 으로 만들고 수정하며 DeleteDimensionModal 로 삭제한다.
- 파일 3개
- 이어진 모듈: ui:constants, ui:utils, ui-core:components/foundations, schema:tests

## ui:pages/IncidentManager
인시던트 관리 목록 페이지. IncidentManagerPage 가 테스트 케이스 인시던트 목록을 보여주고, TestCasePageTabs 로 탭을 구분한다.
- 파일 3개
- 이어진 모듈: ui:components/IncidentManager, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:utils, ui:constants

## ui:pages/IncidentManager/IncidentManagerDetailPage
테스트 케이스 상세·인시던트 상세 페이지. useTestCaseDetailPage 와 useTestCaseStore 가 데이터를 관리하고, 다음 실행 시각을 조회한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(IncidentManagerDetailPage.tsx, TestCaseHeaderTitle.component.tsx, useTestCase.store.ts, useTestCaseDetailPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:tests, ui:components/DataQuality/AddDataQualityTest/components

## ui:pages/ProfilerConfigurationPage
프로파일러 설정 화면 ProfilerConfigurationPage 와 설정 항목을 정하는 ProfilerConfigurationClassBase. 프로파일러 관련 설정을 조회하고 저장한다.
- 파일 2개
- 이어진 모듈: ui:constants, ui:utils, ui:components/common/TitleBreadcrumb, schema:configuration

## ui:pages/TestCaseVersionPage
테스트 케이스의 버전 이력을 비교해 보여 주는 TestCaseVersionPage. 선택한 버전의 정의와 변경 내용을 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:pages/TestLibrary
데이터 품질 테스트 정의 목록을 보여 주는 TestLibraryPage. 테스트 정의를 나열하고 관리한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/PageLayoutV1, ui:components/TestLibrary/TestDefinitionList

## ui:pages/TestSuiteDetailsPage
테스트 스위트 상세 화면 TestSuiteDetailsPage.component 와 동기화 판별 유틸. isUnfilteredTestCaseRequest, isTestCaseListSynchronized 로 테스트 케이스 목록 갱신 상태를 판단한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TestSuiteDetailsPage.component.tsx, TestSuiteDetailsPage.interface.ts, TestSuiteDetailsPage.utils.ts); 없어진 이름: shouldResetTestCaseLoading
- 이어진 모듈: ui:pages/TestSuiteDetailsPage/hooks, ui:utils, ui:rest, schema:tests

## ui:pages/TestSuiteDetailsPage/hooks
테스트 스위트 상세 화면의 훅 useTestSuiteDetailsPage. 번들 테스트 스위트의 데이터를 불러오고 핸들러를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useTestSuiteDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/TestSuiteDetailsPage, ui:utils, ui:hooks, schema:tests

## ui:pages/TestSuiteIngestionPage
테스트 스위트의 수집 파이프라인을 추가, 수정하는 TestSuiteIngestionPage. 스케줄과 설정을 받아 파이프라인을 저장한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest, ui:components/common/TitleBreadcrumb, ui:rest
