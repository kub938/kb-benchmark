# 영역: data-quality-observability

프로파일러 설정, 테스트 케이스 버전, 테스트 라이브러리, 테스트 스위트 화면. ProfilerConfigurationPage, TestLibraryPage 등이 있다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/DataQuality
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:tests, ui:components/DataQuality/TestCases, ui:pages/DataQuality, ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget

## ui:components/DataQuality/AddDataQualityTest
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:utils, schema:tests, schema:entity/services/ingestionPipelines

## ui:components/DataQuality/AddDataQualityTest/components
(설명 없음)
- 파일 10개
- 이어진 모듈: ui:utils, ui-core:components/application/form-field, ui:constants, schema:tests

## ui:components/DataQuality/AddTestCaseList
(설명 없음)
- 파일 6개
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest/components, ui:components/SearchDropdown, ui:rest

## ui:components/DataQuality/AddToBundleSuiteModal
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:tests, ui:constants, ui-core:components/application/modals

## ui:components/DataQuality/BundleSuiteForm
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, schema:tests, ui-core:components/application/form-field, ui:components/DataQuality/AddTestCaseList

## ui:components/DataQuality/ChartWidgets
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:entity/feed, ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget, ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget

## ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/ChartWidgets/DataStatisticWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/divider, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui:constants, ui:utils/DataQuality, ui-core:components/base/card

## ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui-core:components/base/card, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:tests, ui:components/DataQuality, ui:components/DataQuality/ChartWidgets/StatusCardWidget, ui:components/DataQuality/DataQualityDashboard

## ui:components/DataQuality/ChartWidgets/StatusCardWidget
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:constants, schema:tests, ui-core:components/base/box, ui-core:components/base/card

## ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, schema:entity/feed, ui-core:components/base/skeleton, ui-core:components/base/tooltip

## ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Visualisations/Chart, ui:constants, ui:utils/DataQuality, ui-core:components/base/card

## ui:components/DataQuality/CustomMetricForm
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:constants, schema:tests, ui:components/AppRouter

## ui:components/DataQuality/DataQualityDashboard
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:constants, ui:utils, schema:tests, ui-core:components/base/grid

## ui:components/DataQuality/IncidentManager/DimensionalityTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap, ui:components/common/StatusBadge, ui:enums

## ui:components/DataQuality/IncidentManager/DimensionalityTab/DimensionalityHeatmap
(설명 없음)
- 파일 6개
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui:components/DataQuality/IncidentManager/DimensionalityTab, ui:components/common/StatusBadge

## ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:tests, ui:components/Database/SampleDataTable, ui:context/PermissionProvider

## ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader
(설명 없음)
- 파일 13개
- 이어진 모듈: ui:utils, schema:tests, ui:pages/IncidentManager/IncidentManagerDetailPage, ui-core:components/base/buttons

## ui:components/DataQuality/IncidentManager/Severity
(설명 없음)
- 파일 4개
- 이어진 모듈: schema:tests, ui-core:components/foundations, ui:components/Entity/Task/TaskTabIncidentManagerHeader, ui:constants

## ui:components/DataQuality/IncidentManager/SqlQueryTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/IncidentManager/IncidentManagerDetailPage, schema:tests, ui:components/AppRouter

## ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:enums, ui:constants, ui:rest, ui:utils

## ui:components/DataQuality/IncidentManager/TestCaseIncidentTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:hooks, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:components/ActivityFeed/ActivityFeedList, ui:components/ActivityFeed/ActivityFeedProvider

## ui:components/DataQuality/IncidentManager/TestCaseResultTab
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:tests, ui:enums, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:components/DataQuality/IncidentManager/TestCaseStatus
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus, ui:constants, ui:utils, ui:rest

## ui:components/DataQuality/IncidentManager/TestCaseStatus/InlineIncidentStatus
(설명 없음)
- 파일 6개
- 이어진 모듈: ui:components/DataQuality/IncidentManager/TestCaseStatus, ui-core:components/base/buttons, ui-core:components/base/box, schema:tests

## ui:components/DataQuality/SummaryPannel
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:components/DataQuality/SummaryPannel/SummaryPieChartCard, schema:tests, ui:constants, ui:components/DataQuality/TestCases

## ui:components/DataQuality/SummaryPannel/SummaryPieChartCard
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/SummaryPannel, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/DataQuality/TestCaseStatusModal
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:tests, ui:utils, ui:rest, ui:constants

## ui:components/DataQuality/TestCases
(설명 없음)
- 파일 8개
- 이어진 모듈: ui:utils, ui:constants, ui:pages/DataQuality, ui:components/DataQuality

## ui:components/DataQuality/TestSuite/TestSuiteList
(설명 없음)
- 파일 7개
- 이어진 모듈: ui:utils, ui:pages/DataQuality, ui:enums, schema:tests

## ui:components/DataQuality/TestSuite/TestSuitePipelineTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/ErrorWithPlaceholder, ui:components/common/NextPrevious

## ui:components/IncidentManager
(설명 없음)
- 파일 9개
- 이어진 모듈: ui:utils, schema:tests, ui:rest, ui:pages/IncidentManager

## ui:components/TestLibrary/TestDefinitionForm
(설명 없음)
- 파일 5개
- 이어진 모듈: ui-core:components/application/form-field, schema:tests, ui:utils, ui:components/common/atoms/drawer

## ui:components/TestLibrary/TestDefinitionList
(설명 없음)
- 파일 8개
- 이어진 모듈: ui:utils, schema:tests, ui:constants, ui:components/common/NextPrevious

## ui:pages/DataQuality
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/DataQuality/TestCases, ui:utils, schema:tests

## ui:pages/IncidentManager
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/IncidentManager, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:utils, ui:constants

## ui:pages/IncidentManager/IncidentManagerDetailPage
(설명 없음)
- 파일 8개
- 이어진 모듈: ui:utils, schema:tests, ui:enums, ui:components/DataQuality/AddDataQualityTest/components

## ui:pages/ProfilerConfigurationPage
프로파일러 설정 화면 ProfilerConfigurationPage 와 이를 확장하는 ProfilerConfigurationClassBase 클래스를 담은 설정 페이지.
- 파일 2개
- 이어진 모듈: ui:constants, ui:utils, ui:components/common/TitleBreadcrumb, schema:configuration

## ui:pages/TestCaseVersionPage
테스트 케이스의 버전 이력을 보여 주는 TestCaseVersionPage 화면.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:pages/TestLibrary
데이터 품질 테스트 정의를 모아 보여 주는 TestLibraryPage 화면.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/PageLayoutV1, ui:components/TestLibrary/TestDefinitionList

## ui:pages/TestSuiteDetailsPage
테스트 스위트 상세 페이지. 테스트 케이스 목록 동기화 판단 함수 isTestCaseListSynchronized 와 useTestSuiteDetailsPage 훅을 쓴다.
- 파일 5개
- 이어진 모듈: ui:pages/TestSuiteDetailsPage/hooks, ui:rest, ui:utils, schema:tests

## ui:pages/TestSuiteDetailsPage/hooks
테스트 스위트(번들) 상세 페이지에 필요한 데이터와 처리 함수를 제공하는 useTestSuiteDetailsPage 훅.
- 파일 1개
- 이어진 모듈: ui:pages/TestSuiteDetailsPage, ui:utils, ui:hooks, schema:tests

## ui:pages/TestSuiteIngestionPage
테스트 스위트의 인제스천 파이프라인을 추가하거나 수정하는 TestSuiteIngestionPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataQuality/AddDataQualityTest, ui:components/common/TitleBreadcrumb, ui:rest
