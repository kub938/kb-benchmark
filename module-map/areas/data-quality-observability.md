# 영역: data-quality-observability

테스트 케이스, 테스트 스위트, 인시던트, 프로파일러 등 데이터 품질과 옵저버빌리티 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataQuality
데이터 품질 화면 공통 타입. TestSuiteSearchParams, TestCaseSearchParams 등 검색 파라미터와 인시던트·차트 위젯 props 인터페이스를 정의한다.
- 파일 1개
- 이어진 모듈: schema:tests, ui:components/DataQuality/TestCases, ui:pages/DataQuality, ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget

## ui:components/DataQuality/AddDataQualityTest
테스트 케이스와 테스트 스위트 추가 화면의 공통 인터페이스. TestSuiteIngestion 과 rightPanelData 의 우측 패널 안내 문구를 둔다.
- 파일 3개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:utils, schema:tests, schema:entity/services/ingestionPipelines

## ui:components/DataQuality/AddDataQualityTest/components
테스트 케이스 생성/수정 폼. TestCaseFormDrawer, TestCaseFormBody, ParameterForm, TableDiffFields 와 transformTestCaseFormData 로 payload 를 만든다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddTestSuitePipeline.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, schema:tests

## ui:components/DataQuality/AddTestCaseList
번들 테스트 스위트에 테스트 케이스를 추가하는 목록. AddTestCaseList 와 필터 컴포넌트, 선택 항목을 정리하는 AddTestCaseListForm.utils 가 있다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddTestCaseList.component.tsx, AddTestCaseList.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest/components, ui:components/SearchDropdown, ui:rest

## ui:components/DataQuality/AddToBundleSuiteModal
테스트 케이스를 기존 번들 테스트 스위트에 추가하는 모달. AddToBundleSuiteModal 컴포넌트와 props 인터페이스를 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddToBundleSuiteModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:tests, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/DataQuality/BundleSuiteForm
번들 테스트 스위트 생성 폼. BundleSuiteFormDrawer 와 BundleSuiteFormBody, buildCreateTestSuite·buildBundlePipelinePayload 로 요청 데이터를 만든다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:tests, ui-core:components/application/form-field, ui:components/DataQuality/AddTestCaseList

## ui:components/DataQuality/ChartWidgets
데이터 품질 차트 위젯 공통 상수. 테스트 상태 파이 차트의 구간 순서(TEST_CASE_STATUS_PIE_SEGMENT_ORDER 등)를 정의한다.
- 파일 1개
- 이어진 모듈: schema:entity/feed, ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget, ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget

## ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget
데이터 품질 대시보드의 데이터 자산 커버리지 파이 차트 위젯. DataAssetsCoveragePieChartWidget 이 테스트 적용 범위를 보여준다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/ChartWidgets/DataStatisticWidget
데이터 품질 대시보드의 통계 카드 위젯. DataStatisticWidget 이 전체 수치 통계를 표시한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/divider, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget
데이터 품질 대시보드의 엔티티 건강 상태 파이 차트 위젯. EntityHealthStatusPieChartWidget 이 건강한 자산과 아닌 자산 비율을 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui:constants, ui:utils/DataQuality, ui-core:components/base/card

## ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget
인시던트 처리 시간 지표를 보여주는 차트 위젯. IncidentTimeChartWidget 이 데이터 품질 대시보드에 표시된다.
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget
인시던트 유형별 추이를 영역 차트로 보여주는 위젯. IncidentTypeAreaChartWidget 이 대시보드에서 쓰인다.
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget
데이터 품질 차원(dimension)별 상태를 카드로 보여주는 위젯. StatusByDimensionCardWidget 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:tests, ui:components/DataQuality, ui:components/DataQuality/ChartWidgets/StatusCardWidget, ui:components/DataQuality/DataQualityDashboard

## ui:components/DataQuality/ChartWidgets/StatusCardWidget
성공, 실패, 중단 같은 상태 개수를 카드로 보여주는 StatusCardWidget. StatusData 와 props 인터페이스를 함께 둔다.
- 파일 2개
- 이어진 모듈: ui:constants, schema:tests, ui-core:components/base/box, ui-core:components/base/card

## ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget
테스트 케이스 상태 변화를 시간별 영역 차트로 보여주는 TestCaseStatusAreaChartWidget. 데이터 품질 대시보드에서 쓰인다.
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, schema:entity/feed, ui-core:components/base/skeleton, ui-core:components/base/tooltip

## ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget
테스트 케이스 상태 비율을 파이 차트로 보여주는 TestCaseStatusPieChartWidget. 성공, 실패, 중단 구간을 그린다.
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui:constants, ui:utils/DataQuality, ui-core:components/base/card

## ui:components/DataQuality/CustomMetricForm
테이블과 컬럼의 커스텀 메트릭을 추가하고 수정하는 폼. CustomMetricForm 컴포넌트와 CustomMetricFormProps 가 있다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:constants, schema:tests, ui:components/AppRouter

## ui:components/DataQuality/DataQualityDashboard
데이터 품질 대시보드 본체. DataQualityDashboard 가 섹션(DqDashboardSectionContent)을 그리고 useDataQualityDashboardFilters 로 필터를 관리한다.
- 파일 4개
- 이어진 모듈: ui:constants, ui:utils, schema:tests, ui-core:components/base/grid

## ui:components/DataQuality/IncidentManager/DimensionalityTab
인시던트 관리 화면의 차원(Dimensionality) 탭. DimensionalityTab 이 차원별 테스트 결과를 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap, ui:components/common/StatusBadge, ui:enums

## ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap
차원별 테스트 결과를 일별 히트맵으로 보여주는 DimensionalityHeatmap. 결과 변환은 DimensionalityHeatmap.utils, 스크롤은 useScrollIndicator 가 맡는다.
- 파일 6개
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui:components/DataQuality/IncidentManager/DimensionalityTab, ui:components/common/StatusBadge

## ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData
실패한 테스트 케이스의 샘플 데이터를 보여주는 FailedTestCaseSampleData 컴포넌트. 인시던트 상세에서 쓰인다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:tests, ui:components/Database/SampleDataTable, ui:context/PermissionProvider

## ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader
테스트 케이스 상세 상단의 인시던트 헤더. 마지막 실행 배너(TestCaseLastRunBanner), 인시던트 정보와 useTestCaseIncidentHeader 훅이 있다.
- 파일 13개
- 이어진 모듈: ui:utils, schema:tests, ui:pages/IncidentManager/IncidentManagerDetailPage, ui-core:components/base/buttons

## ui:components/DataQuality/IncidentManager/Severity
테스트 케이스 인시던트 심각도(Severity) 표시와 변경 UI. Severity, InlineSeverity, SeverityModal 컴포넌트로 구성된다.
- 파일 4개
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui:components/Entity/Task/TaskTabIncidentManagerHeader, ui:constants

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
- 이어진 모듈: ui:hooks, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:components/ActivityFeed/ActivityFeedList, ui:components/ActivityFeed/ActivityFeedProvider

## ui:components/DataQuality/IncidentManager/TestCaseResultTab
테스트 케이스 상세의 결과 탭. TestCaseResultTab 과 useTestCaseResultTab 훅이 정의, 파라미터, 설명, 태그를 불러와 보여준다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:tests, ui:enums, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:components/DataQuality/IncidentManager/TestCaseStatus
테스트 케이스 인시던트 상태 표시와 변경 UI. TestCaseIncidentManagerStatus 와 InlineTestCaseIncidentStatus 컴포넌트가 있다.
- 파일 3개
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus, ui:constants, ui:utils, ui:rest

## ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus
인라인 인시던트 상태 팝오버를 이루는 부품. ChipTrigger, FailureReasonChipGroup, IncidentScrollableList, IncidentStatusPopoverShell 등.
- 파일 6개
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus, ui-core:components/base/buttons, ui-core:components/base/box, schema:tests

## ui:components/DataQuality/SummaryPannel
데이터 품질 요약 패널. useTestSummaryCards 가 TestSummary 로 전체 테스트, 건강한 자산, 커버리지 카드를 만들고 SummaryDonut 이 도넛을 그린다.
- 파일 4개
- 이어진 모듈: ui:components/DataQuality/SummaryPannel/SummaryPieChartCard, schema:tests, ui:constants, ui:components/DataQuality/TestCases

## ui:components/DataQuality/SummaryPannel/SummaryPieChartCard
데이터 품질 요약 패널의 파이 차트 카드. SummaryPieChartCard 컴포넌트가 하나의 요약 수치를 파이 차트로 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/SummaryPannel, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/TestCaseStatusModal
테스트 케이스 상태를 수동 변경하는 모달. TestCaseStatusModal 이 선택한 상태와 사유를 받아 제출한다.
- 파일 2개
- 이어진 모듈: schema:tests, ui:utils, ui:rest, ui:constants

## ui:components/DataQuality/TestCases
데이터 품질의 테스트 케이스 목록 탭. TestCases 컴포넌트와 useTestCaseList, useTestCaseFilters, useTestCaseActions 훅이 조회, 필터, 수정을 나눠 맡는다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useTestCaseList.ts); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui:pages/DataQuality, ui:components/DataQuality

## ui:components/DataQuality/TestSuite/TestSuiteList
데이터 품질의 테스트 스위트 목록 탭. TestSuites 와 TestSuitesTable, useTestSuitesData·useTestSuiteFilters 훅이 조회, 필터, 정렬을 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useTestSuitesData.ts); 이름은 그대로
- 이어진 모듈: ui:pages/DataQuality, ui:utils, ui:enums, schema:tests

## ui:components/DataQuality/TestSuite/TestSuitePipelineTab
테스트 스위트 상세의 파이프라인 탭. TestSuitePipelineTab 이 스위트에 연결된 수집 파이프라인 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/ErrorWithPlaceholder, ui:components/common/NextPrevious

## ui:components/IncidentManager
인시던트 매니저 목록 화면. 테이블 컴포넌트와 필터, 목록 조회, 행 권한, 담당자·심각도 변경을 나눈 useIncident* 훅들을 담는다.
- 파일 9개
- 이어진 모듈: ui:utils, schema:tests, ui:rest, ui:pages/IncidentManager

## ui:components/TestLibrary/TestDefinitionForm
테스트 라이브러리에서 테스트 정의를 만들고 수정하는 폼. transformTestDefinitionFormData 가 폼 값을 생성 payload 와 편집 패치로 바꾼다.
- 파일 5개
- 이어진 모듈: ui-core:components/application/form-field, schema:tests, ui:utils, ui:components/common/atoms/drawer

## ui:components/TestLibrary/TestDefinitionList
테스트 라이브러리의 테스트 정의 목록 화면. 데이터, 필터, 모달, 행별 권한을 각 훅으로 나누고 TestDefinitionTable 이 표를 그린다.
- 파일 8개
- 이어진 모듈: ui:utils, schema:tests, ui:constants, ui:components/common/NextPrevious

## ui:pages/DataQuality
데이터 품질 페이지. DataQualityProvider 와 useDataQualityProvider 가 탭·차트 필터 상태를 공유하고, DataQualityPage 가 탭 화면을 구성한다.
- 파일 4개
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/DataQuality/TestCases, ui:utils, schema:tests

## ui:pages/IncidentManager
인시던트 관리 목록 페이지. IncidentManagerPage 가 테스트 케이스 인시던트 목록을 보여주고, TestCasePageTabs 로 탭을 구분한다.
- 파일 3개
- 이어진 모듈: ui:components/IncidentManager, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:utils, ui:constants

## ui:pages/IncidentManager/IncidentManagerDetailPage
테스트 케이스 상세·인시던트 상세 페이지. useTestCaseDetailPage 와 useTestCaseStore 가 데이터를 관리하고, 다음 실행 시각을 조회한다.
- 파일 8개
- 이어진 모듈: ui:utils, schema:tests, ui:enums, ui:components/DataQuality/AddDataQualityTest/components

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
- 이어진 모듈: ui:pages/TestSuiteDetailsPage/hooks, ui:rest, ui:utils, schema:tests

## ui:pages/TestSuiteDetailsPage/hooks
테스트 스위트 상세 화면의 훅 useTestSuiteDetailsPage. 번들 테스트 스위트의 데이터를 불러오고 핸들러를 제공한다.
- 파일 1개
- 이어진 모듈: ui:pages/TestSuiteDetailsPage, ui:utils, ui:hooks, schema:tests

## ui:pages/TestSuiteIngestionPage
테스트 스위트의 수집 파이프라인을 추가, 수정하는 TestSuiteIngestionPage. 스케줄과 설정을 받아 파이프라인을 저장한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest, ui:components/common/TitleBreadcrumb, ui:rest
