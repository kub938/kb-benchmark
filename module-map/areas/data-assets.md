# 영역: data-assets

테이블, 대시보드, 파이프라인, 컨테이너 같은 데이터 자산의 상세 화면과 공통 위젯, 규칙을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/APIEndpoint/APIEndpointDetails
API 엔드포인트 상세 화면. APIEndpointDetails 컴포넌트와 APIEndpointDetailsProps 타입을 담는다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/DataAssets/DataAssetsHeader

## ui:components/APIEndpoint/APIEndpointSchema
API 엔드포인트의 스키마 보기 화면. SchemaViewType 으로 요청과 응답 스키마 보기 형태를 나눈다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:hooks, schema:type, ui:constants

## ui:components/APIEndpoint/APIEndpointVersion
API 엔드포인트의 버전 기록 화면. APIEndpointVersion 컴포넌트가 APIEndpointVersionProp 을 받아 버전을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, schema:entity/policies

## ui:components/Chart/ChartDetails
차트(Chart) 엔티티 상세 화면을 그리는 ChartDetails 컴포넌트와 ChartDetailsProps 타입.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/DataAssets/DataAssetsHeader

## ui:components/Chart/ChartVersion
차트(Chart) 엔티티의 버전 비교 화면을 그리는 ChartVersion 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, schema:entity/policies

## ui:components/Container/ContainerChildren
컨테이너(Container) 상세의 하위 컨테이너 목록 ContainerChildren. ContainerChildrenCountContext 와 useContainerChildrenCountSetter 로 개수를 전달한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, ui:components/Container/ContainerWidget

## ui:components/Container/ContainerDataModel
컨테이너(Container)의 데이터 모델 컬럼 목록을 보여 주는 ContainerDataModel 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:constants

## ui:components/Container/ContainerVersion
컨테이너(Container) 엔티티의 버전 비교 화면 ContainerVersion 컴포넌트와 ContainerVersionProp 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, ui:constants, schema:entity/data

## ui:components/Container/ContainerWidget
컨테이너(Container) 정보를 위젯 형태로 보여 주는 ContainerWidget 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/AppRouter, ui:components/Container/ContainerChildren, ui:components/Container/ContainerDataModel

## ui:components/Dashboard/DashboardChartTable
대시보드에 속한 차트 목록을 표로 보여 주는 DashboardChartTable.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:constants, ui:context/PermissionProvider

## ui:components/Dashboard/DashboardDetails
대시보드 엔티티의 상세 화면 DashboardDetails. ChartType 과 ChartsPermissions 로 차트와 권한을 다룬다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, ui:context/PermissionProvider, ui:hooks

## ui:components/Dashboard/DashboardVersion
대시보드의 변경 이력 버전을 비교해 보여 주는 DashboardVersion 화면.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/Dashboard/DataModel/DataModelVersion
대시보드 데이터 모델의 변경 이력 버전을 보여 주는 DataModelVersion 화면.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/Dashboard/DataModel/DataModels
대시보드 데이터 모델의 상세 화면 DataModelDetails 와 데이터 모델 목록을 표로 보여 주는 DataModelsTable.
- 파일 3개
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, ui:enums

## ui:components/Dashboard/DataModel/DataModels/ModelTab
대시보드 데이터 모델 상세에서 컬럼 모델 정보를 보여 주는 ModelTab 탭.
- 파일 1개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, schema:entity/data

## ui:components/DataAssetRules
데이터 자산 규칙(시맨틱 규칙)을 목록으로 보고 추가, 수정, 삭제하는 DataAssetRules 화면. AddEditSemanticsRuleModal 과 useSemanticsRuleList 를 쓴다.
- 파일 1개
- 이어진 모듈: ui:enums, ui:utils, schema:settings, ui:components/Explore/AdvanceSearchProvider

## ui:components/DataAssetSummaryPanelV1
데이터 자산의 요약 패널 DataAssetSummaryPanelV1. TestCaseStatusCounts 로 테스트 케이스 상태별 개수를 함께 보여 준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, ui:rest, ui:constants

## ui:components/DataAssets/AssetHealthWidget
자산 상세의 건강 상태 위젯 AssetHealthWidget. useAssetHealth 와 utils 가 파이프라인, 데이터 품질, 관측성, 계약 상태 행과 헤더를 만든다.
- 파일 6개
- 이어진 모듈: schema:entity/data, ui:rest, schema:entity/services/ingestionPipelines, ui:enums

## ui:components/DataAssets/AssetsSelectionModal
자산을 골라 다른 엔티티에 연결하는 AssetSelectionModal 과 AssetSelectionDrawer. useAssetSelectionState 가 선택 상태를 관리하고 Footer 가 확인 동작을 맡는다.
- 파일 6개
- 이어진 모듈: schema:entity/data, schema:entity/services, ui:rest, ui:components/Glossary/GlossaryTerms/tabs

## ui:components/DataAssets/CommonWidgets
엔티티 상세 페이지에서 공통으로 쓰는 위젯을 렌더링하는 CommonWidgets. 태그 등을 고쳐 엔티티 데이터를 갱신한다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/common/CustomPropertyTable, ui:constants

## ui:components/DataAssets/DataAssetAsyncSelectList
서버에서 옵션을 비동기로 불러와 데이터 자산을 고르는 선택 목록 DataAssetAsyncSelectList.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/DataAssets/DataAssetSelectList, ui:components/KnowledgeCenter/RelatedDataAssets, ui:components/Metric/RelatedMetrics

## ui:components/DataAssets/DataAssetSelectList
데이터 자산을 고르는 선택 목록 DataAssetSelectList. DataAssetPickerShell 과 DataAssetPickerRow 로 그리고 useAsyncDataAssetOptions 로 옵션을 불러온다.
- 파일 5개
- 이어진 모듈: ui:utils, ui:components/DataAssets/DataAssetAsyncSelectList, ui:enums, ui-core:components/base/badges

## ui:components/DataAssets/DataAssetsHeader
엔티티 상세 페이지 상단의 DataAssetsHeader. 자산 종류별 헤더 타입, 팔로우 별 아이콘 FollowStarIcon, 통계 항목 StatItem 을 포함한다.
- 파일 6개
- 이어진 모듈: schema:entity/data, ui:utils, schema:entity/services, ui:constants

## ui:components/DataAssets/DataAssetsVersionHeader
엔티티 버전 이력 화면의 상단에 쓰는 DataAssetsVersionHeader.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/common/TitleBreadcrumb, ui:enums

## ui:components/DataAssets/DomainAssetDryRunModal
도메인에 자산을 옮길 때 사전 실행 결과를 보여 주는 DomainAssetDryRunModal.
- 파일 2개
- 이어진 모듈: schema:type, ui:utils, ui-core:components/application/modals, ui-core:components/base/alert

## ui:components/DataAssets/DomainLabelV2
엔티티의 도메인을 표시하고 바꾸는 DomainLabelV2 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity, ui:components/AppRouter, ui:components/Classifications/ClassificationDetails

## ui:components/DataAssets/OwnerLabelV2
엔티티의 소유자를 표시하고 바꾸는 OwnerLabelV2 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity, ui:components/AppRouter, ui:components/Classifications/ClassificationDetails

## ui:components/DataAssets/ReviewerLabelV2
엔티티의 리뷰어를 표시하고 바꾸는 ReviewerLabelV2 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity, schema:type, ui:components/AppRouter, ui:components/Customization/GenericProvider

## ui:components/Database/ColumnDetailPanel
테이블 컬럼 상세 사이드 패널. ColumnDetailPanel 과 NestedColumnsSection 이 컬럼 정보와 중첩 컬럼, 테스트 상태 개수를 보여준다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Customization/GenericProvider, ui:enums

## ui:components/Database/ColumnDetailPanel/KeyProfileMetrics
컬럼 상세 패널의 핵심 프로파일 지표 영역. KeyProfileMetrics 가 ProfileMetric 목록을 보여준다.
- 파일 3개
- 이어진 모듈: schema:entity/data, ui-core:components/base/tooltip, ui:components/Database/ColumnDetailPanel, ui:utils

## ui:components/Database/ColumnFilter
테이블 컬럼을 고르는 필터 컴포넌트. ColumnFilter 가 컬럼 기준으로 결과를 걸러낸다.
- 파일 1개
- 이어진 모듈: ui:components/APIEndpoint/APIEndpointSchema, ui:components/Container/ContainerDataModel, ui:components/Dashboard/DashboardChartTable, ui:components/Dashboard/DataModel/DataModels/ModelTab

## ui:components/Database/DatabaseSchema/DatabaseSchemaTable
데이터베이스 스키마 화면의 스키마 목록 테이블. DatabaseSchemaTable 이 DatabaseSchemaTableProps 로 스키마 행을 표시한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, schema:type, schema:entity/data

## ui:components/Database/Profiler/DataObservability
프로파일러의 데이터 옵저버빌리티 탭. DataObservabilityTab 이 테이블의 테스트와 인시던트 현황을 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:utils, schema:tests, ui-core:components/application/tabs

## ui:components/Database/Profiler/DataObservability/TabFilters
데이터 옵저버빌리티 탭의 상단 필터 모음. TabFilters 컴포넌트가 탭 목록을 걸러낸다.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:enums, ui:utils, schema:entity/policies

## ui:components/Database/Profiler/DataQualityTab
프로파일러의 데이터 품질 탭. DataQualityTab 이 테이블 또는 컬럼에 걸린 테스트 케이스 목록과 동작을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:tests, ui:components/common/StatusBadge, ui:context/PermissionProvider

## ui:components/Database/Profiler/ProfilerDashboard
프로파일러 대시보드 공통 타입. ProfilerDetailsCardProps, TestCaseAction, TestCasePermission 등 데이터 품질 탭과 차트용 인터페이스.
- 파일 1개
- 이어진 모듈: ui:utils, schema:tests, ui:components/Database/Profiler/TableProfiler, ui:components/IncidentManager

## ui:components/Database/Profiler/ProfilerDetailsCard
프로파일러 지표를 차트로 보여주는 카드. ProfilerDetailsCard 컴포넌트가 시계열 프로파일 값을 그린다.
- 파일 1개
- 이어진 모듈: ui:constants, ui-core:components/base/skeleton, ui:components/Database/Profiler/ProfilerDashboard, ui:components/Database/Profiler/ProfilerLatestValue

## ui:components/Database/Profiler/ProfilerLatestValue
프로파일러 최신 측정값을 보여주는 ProfilerLatestValue 컴포넌트. 지표별 가장 최근 값을 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/ProfilerDashboard, ui:components/Database/Profiler/ProfilerDetailsCard, ui:components/Database/Profiler/ProfilerStateWrapper, ui:utils

## ui:components/Database/Profiler/ProfilerSettings
테이블 프로파일러 설정 UI. ProfilerSettings 폼과 CustomRangeWidget, ProfilerObjectFieldTemplate 로 샘플링 같은 설정을 편집한다.
- 파일 3개
- 이어진 모듈: ui:components/common/Form/JSONSchema/JSONSchemaTemplate, ui:utils, schema:entity/data, ui:components/common/Form/JSONSchema/JSONSchemaTemplate/FieldErrorTemplate

## ui:components/Database/Profiler/ProfilerStateWrapper
프로파일러 차트와 상태를 감싸는 래퍼. ProfilerStateWrapper 가 제목과 로딩, 빈 상태를 처리한다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/skeleton, ui:components/Database/Profiler/ProfilerDashboard, ui:components/Database/Profiler/ProfilerLatestValue, ui:components/Database/Profiler/TableProfiler

## ui:components/Database/Profiler/TableProfiler
테이블 프로파일러 본체. TableProfilerProvider 컨텍스트와 ColumnPickerMenu, ColumnSummary, SingleColumnProfile, ProfilerClassBase 가 있다.
- 파일 6개
- 이어진 모듈: ui:utils, schema:entity/data, ui:rest, ui:components/Database/Profiler/TableProfiler/ColumnProfileTable

## ui:components/Database/Profiler/TableProfiler/ColumnProfileTable
테이블 프로파일러의 컬럼 프로파일 테이블. ColumnProfileTable 이 컬럼별 프로파일 지표와 테스트 상태를 행으로 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TableProfiler, ui:components/common/ErrorWithPlaceholder, ui:components/common/NextPrevious

## ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs
테이블 프로파일러의 커스텀 메트릭 그래프. CustomMetricGraphs 가 커스텀 메트릭 값을 차트로 그리고 메뉴 옵션을 둔다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TableProfiler, ui:constants, schema:entity/data

## ui:components/Database/Profiler/TableProfiler/IncidentsTab
테이블 프로파일러의 인시던트 탭. IncidentsTab 이 테이블 테스트 케이스의 인시던트 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:components/IncidentManager

## ui:components/Database/Profiler/TableProfiler/NoProfilerBanner
프로파일러 데이터가 없을 때 나오는 안내 배너. NoProfilerBanner 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler/ColumnProfileTable, ui:components/Database/Profiler/TableProfiler/TableProfilerChart, ui:utils

## ui:components/Database/Profiler/TableProfiler/ProfilerProgressWidget
프로파일러 진행률을 보여주는 ProfilerProgressWidget. 테스트나 지표 진행 비율을 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/Database/Profiler/TableProfiler, ui:utils

## ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal
테이블 프로파일러의 설정을 편집하는 모달 화면. ProfilerSettingsModal 이 프로파일링 옵션을 입력받아 저장한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TableProfiler, schema:entity/data, ui:components/AppRouter

## ui:components/Database/Profiler/TableProfiler/QualityTab
테이블 프로파일러의 데이터 품질 탭. QualityTab 이 테이블에 걸린 테스트 케이스 목록과 결과를 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:components/Database/Profiler/TableProfiler

## ui:components/Database/Profiler/TableProfiler/TableProfilerChart
테이블 프로파일러의 차트 탭 화면. TableProfilerChart 가 테이블 단위 프로파일 지표를 그래프로 그린다.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:utils, schema:entity/data, ui:components/Database/Profiler/ProfilerDashboard

## ui:components/Database/Profiler/TestSummary
테스트 케이스 요약 패널과 결과 추이 그래프. TestSummary 와 TestSummaryGraph 가 실행 결과 상태 점과 차트 여백 상수를 사용해 그린다.
- 파일 4개
- 이어진 모듈: ui:constants, ui:utils, schema:tests, ui:rest

## ui:components/Database/Profiler/TestSummaryCustomTooltip
테스트 결과 그래프에 마우스를 올릴 때 나오는 툴팁. TestSummaryCustomTooltip 컴포넌트가 실행 결과 값을 표시한다.
- 파일 1개
- 이어진 모듈: ui:constants, schema:entity/feed, schema:entity/tasks, schema:tests

## ui:components/Database/RetentionPeriod
데이터베이스 엔티티의 보존 기간(Retention Period)을 보여주고 수정하는 컴포넌트. RetentionPeriodProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:components/DataAssets/DataAssetsHeader, ui:constants, ui:utils

## ui:components/Database/SampleDataTable
테이블 샘플 데이터를 표로 보여주는 모듈. SampleDataTable 컴포넌트와 RowData 셀, CSV 내보내기용 buildSampleDataCSVContent 를 가진다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData, ui:components/Modals/SchemaModal

## ui:components/Database/SampleDataWithMessages
샘플 데이터가 없거나 문제가 있을 때 메시지와 함께 샘플 데이터를 보여주는 화면. SampleDataWithMessages 와 MessageCard 로 구성된다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:rest, ui:components/AppRouter, ui:components/Database/SchemaEditor

## ui:components/Database/SchemaEditor
SQL 등 스키마와 코드를 보여주고 편집하는 에디터. SchemaEditor 가 CodeEditor 를 감싸며 Mode 와 SchemaEditorProps 를 쓴다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:enums, ui:components/DataQuality/AddDataQualityTest/components, ui:components/Modals/SchemaModal

## ui:components/Database/SchemaTable
테이블의 컬럼 목록을 표로 보여주는 SchemaTable.component. 컬럼 설명과 태그 수정 값은 UpdatedColumnFieldData 로 다룬다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, schema:entity/data

## ui:components/Database/StoredProcedureCodeCard
스토어드 프로시저의 코드를 보여주는 카드 컴포넌트. StoredProcedureCodeCard 가 프로시저 정의 코드를 표시한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/AppRouter, ui:components/Customization/GenericProvider, ui:components/Database/SchemaEditor

## ui:components/Database/StoredProcedureVersion
스토어드 프로시저의 버전 이력 비교 화면. StoredProcedureVersion 컴포넌트가 StoredProcedureVersionProp 으로 선택된 버전을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, schema:entity/policies

## ui:components/Database/TableDataCardBody
검색 결과나 목록의 테이블 카드 본문 영역. TableDataCardBody 가 설명, 소유자, 태그 등 요약 정보를 표시한다.
- 파일 1개
- 이어진 모듈: schema:type, ui:components/ExploreV1/ExploreSearchCard, ui:components/Tag/TagsViewer, ui:components/common/EntitySummaryDetails

## ui:components/Database/TableDescription
테이블 설명을 보여주고 수정하는 컴포넌트. TableDescription 이 TableDescriptionProps 를 받아 설명 편집을 처리한다.
- 파일 2개
- 이어진 모듈: ui:enums, ui:utils, schema:entity/data, ui:components/APIEndpoint/APIEndpointSchema

## ui:components/Database/TableQueries
테이블에 연결된 쿼리 목록 화면. TableQueries 가 쿼리를 조회·필터링하고 QueryCard 가 각 쿼리와 투표 정보를 보여준다.
- 파일 3개
- 이어진 모듈: ui:rest, ui:utils, ui:constants, ui:enums

## ui:components/Database/TableQueries/QueryCardExtraOption
쿼리 카드의 추가 동작 메뉴. QueryCardExtraOption 이 QueryCardExtraOptionProps 로 쿼리 수정·삭제 등 옵션을 제공한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Database/TableQueries, ui:hooks, schema:entity/data

## ui:components/Database/TableQueries/QueryUsedByOtherTable
쿼리가 함께 사용하는 다른 테이블 목록을 보여주는 컴포넌트. QueryUsedByOtherTable 이 연관 테이블을 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/Database/TableQueries, ui:constants, ui:enums, ui:utils

## ui:components/Database/TableQueries/TableQueryRightPanel
테이블 쿼리 상세의 오른쪽 패널. TableQueryRightPanel 이 쿼리의 소유자, 사용 테이블 등 메타데이터를 보여준다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:utils, schema:type, ui:components/Database/TableQueries

## ui:components/Database/TableTags
테이블 컬럼의 태그와 용어집 용어를 표시하고 수정하는 컴포넌트. TableTags 가 TableTagsProps 로 태그 편집을 처리한다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:constants, schema:type, ui:components/APIEndpoint/APIEndpointSchema

## ui:components/Database/TableVersion
테이블의 버전 이력 비교 화면. TableVersion 컴포넌트가 TableVersionProp 으로 버전별 변경 내용을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/DriveService/Directory
드라이브 서비스의 디렉터리 상세 화면. DirectoryDetails 가 DirectoryDetailsProps 로 디렉터리 정보와 탭을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/ActivityFeed/ActivityFeedTab

## ui:components/DriveService/Directory/DirectoryChildrenTable
디렉터리 하위 항목을 표로 보여주는 DirectoryChildrenTable. 디렉터리 안의 파일과 폴더 목록을 표시한다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Customization/GenericProvider, ui:components/common/ErrorWithPlaceholder

## ui:components/DriveService/Directory/DirectoryVersion
디렉터리의 버전 이력 비교 화면. DirectoryVersion 이 DirectoryVersionProps 로 버전별 변경을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/DriveService/File
드라이브 서비스의 파일 상세 화면. FileDetails 가 FileDetailsProps 로 파일 정보와 탭을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/ActivityFeed/ActivityFeedTab

## ui:components/DriveService/File/FileColumnsTable
파일의 컬럼 목록을 표로 보여주는 FileColumnsTable. 파일 안에 정의된 컬럼 정보를 표시한다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:constants, schema:type

## ui:components/DriveService/File/FileVersion
파일의 버전 이력 비교 화면. FileVersion 이 FileVersionProps 로 버전별 변경 내용을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/DriveService/File/FilesTable
파일 목록을 표로 보여주는 FilesTable. FilesTableProps 로 받은 파일들을 드라이브 서비스 화면에 표시한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:pages/ServiceDetailsPage

## ui:components/DriveService/Spreadsheet
드라이브 서비스의 스프레드시트 상세 화면. SpreadsheetDetails 가 SpreadsheetDetailsProps 로 정보와 탭을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/ActivityFeed/ActivityFeedTab

## ui:components/DriveService/Spreadsheet/SpreadsheetVersion
스프레드시트의 버전 이력 비교 화면. SpreadsheetVersion 이 SpreadsheetVersionProps 로 버전별 변경을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/DriveService/Spreadsheet/SpreadsheetsTable
스프레드시트 목록을 표로 보여주는 SpreadsheetsTable. SpreadsheetsTableProps 로 받은 항목을 표시한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:pages/ServiceDetailsPage

## ui:components/DriveService/Spreadsheet/WorkflowsTable
스프레드시트 화면에서 워크시트 목록을 표로 보여주는 WorkflowsTable 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Customization/GenericProvider, ui:components/common/ErrorWithPlaceholder

## ui:components/DriveService/Worksheet
드라이브 서비스의 워크시트 상세 화면. WorksheetDetails 가 WorksheetDetailsProps 로 정보와 탭을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/ActivityFeed/ActivityFeedTab, ui:components/DataAssets/DataAssetsHeader

## ui:components/DriveService/Worksheet/WorksheetColumnsTable
워크시트의 컬럼 목록을 표로 보여주는 WorksheetColumnsTable. 워크시트에 정의된 컬럼 정보를 표시한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, schema:entity/data, schema:type

## ui:components/DriveService/Worksheet/WorksheetVersion
워크시트의 버전 이력 비교 화면. WorksheetVersion 이 WorksheetVersionProps 로 버전별 변경 내용을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, ui:constants, schema:entity/data

## ui:components/Entity/EntityExportModalProvider
엔티티 내보내기 모달과 Provider. EntityExportModalProvider 가 CSV·PDF 내보내기 작업과 웹소켓 응답을 관리하고 EntityExportModal 이 화면을 그린다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:rest, ui:constants, ui:context/LineageProvider

## ui:components/Entity/EntityHeader
엔티티 상세 페이지 상단 헤더. EntityHeader 컴포넌트가 엔티티 이름, 경로, 아이콘과 동작 버튼을 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Glossary/GlossaryHeader, ui:components/common/TitleBreadcrumb, ui:components/DataProducts/DataProductsDetailsPage, ui:components/Domain/DomainDetails

## ui:components/Entity/EntityHeaderTitle
엔티티 헤더의 제목 영역. EntityHeaderTitle 이 EntityHeaderTitleProps 로 아이콘, 이름, 표시 이름을 그린다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:components/Classifications/ClassificationDetails, ui:components/DataAssets/DataAssetsVersionHeader

## ui:components/Entity/EntityInfoDrawer
리니지 그래프에서 엣지 정보를 보여주는 드로어. EdgeInfoDrawer 가 선택한 엣지의 상세 정보를 표시하며 LineageDrawerProps 를 쓴다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:api/lineage, ui:constants, ui:enums

## ui:components/Entity/EntityLabel
엔티티를 이름과 링크가 있는 라벨로 표시하는 컴포넌트. EntityLabel 이 목록이나 필드 안에서 엔티티 참조를 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Database/TableQueries/QueryUsedByOtherTable, ui:pages/AddQueryPage, ui:utils

## ui:components/Entity/EntityLineage
엔티티 리니지 그래프 화면의 핵심 부품. CustomNodeV1 노드, 캔버스 엣지 렌더러, 컨트롤, 시간 필터, 설정 모달, 노드 검색 제안을 가진다.
- 파일 13개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:context/LineageProvider

## ui:components/Entity/EntityLineage/AppPipelineModel
리니지 엣지에 파이프라인을 연결하는 모달. AddPipeLineModal 이 엣지에 붙일 파이프라인을 선택해 추가한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, schema:entity, ui:components/common/ErrorWithPlaceholder

## ui:components/Entity/EntityLineage/EntitySuggestionOption
리니지 노드 검색 결과의 한 항목 표시. EntitySuggestionOption 이 EntitySuggestionOptionProps 로 엔티티 제안 옵션을 그린다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity, ui:components/SearchedData, ui:constants

## ui:components/Entity/EntityLineage/LineageControlButtons
리니지 화면의 줌과 보기 제어 버튼 모음. LineageControlButtons 컴포넌트가 담당한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/button-group, ui-core:components/base/dropdown, ui-core:components/base/tooltip, ui:components/Lineage

## ui:components/Entity/EntityLineage/LineageLayers
리니지 화면의 레이어 선택 컨트롤. LineageLayers 가 LineageLayersProps 로 컬럼 레벨, 도메인 등 표시 레이어 전환을 제공한다.
- 파일 2개
- 이어진 모듈: ui:enums, schema:entity/data, schema:settings, ui-core:components/application/popover

## ui:components/Entity/EntityLineage/LineageSearchSelect
리니지 그래프 안에서 노드를 검색해 선택하는 컴포넌트. LineageSearchSelect 가 담당한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:context/LineageProvider, schema:entity/data, ui:components/Entity/EntityLineage

## ui:components/Entity/EntityLineage/LoadMoreNode
리니지 그래프에서 숨겨진 노드를 더 불러오는 LoadMoreNode 컴포넌트. 노드 목록 끝에 '더 보기' 형태로 표시된다.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/Entity/EntityLineage/NodeChildren
리니지 노드 안의 컬럼 목록을 보여주는 NodeChildren 과 VirtualColumnList. 컬럼을 가상 스크롤로 그리고 EntityChildren 타입을 정의한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Entity/EntityLineage, ui:constants

## ui:components/Entity/EntityLineage/TestSuiteSummaryWidget
리니지 노드에서 테스트 스위트의 데이터 품질 테스트 결과를 요약해 보여주는 TestSuiteSummaryWidget 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Entity/EntityLineage, schema:tests

## ui:components/Entity/EntityRightPanel
엔티티 상세의 오른쪽 패널 EntityRightPanel 과 세로 탭 내비게이션. 스키마, 리니지, 커스텀 속성 탭 집합 상수를 정의한다.
- 파일 4개
- 이어진 모듈: ui:enums, ui:utils, ui:components/Database/ColumnDetailPanel, ui:components/Explore/EntitySummaryPanel

## ui:components/Entity/EntityStatusBadge
엔티티의 승인·초안 등 상태를 배지로 표시하는 EntityStatusBadge 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/ContextCenter/ArticleDetailHeader, ui:components/DataAssets/DataAssetsHeader, ui:components/DataProducts/DataProductsDetailsPage

## ui:components/Entity/EntityVersionTimeLine
엔티티 버전 이력을 타임라인으로 나열하는 EntityVersionTimeLine 과 개별 버전 버튼 VersionButton. 버전 선택을 처리한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:type, schema:entity, ui:components/APIEndpoint/APIEndpointVersion

## ui:components/Entity/EntityVersionTimeLine/BulkImportVersionSummary
벌크 임포트로 생긴 버전 변경 내역을 요약해 보여주는 BulkImportVersionSummary 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils/CSV, schema:type, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/Entity/Task/TaskTab
태스크 상세 탭 TaskTabNew 컴포넌트. 태스크 내용과 담당자 목록(처음 몇 명만 표시)을 그리고 TaskTabProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:rest, ui:pages/TasksPage/shared, schema:entity

## ui:components/Entity/Task/TaskTabIncidentManagerHeader
인시던트 매니저에서 태스크 상단 헤더를 그리는 TaskTabIncidentManagerHeader 와 태스크 기반 변형 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:constants, schema:tests, ui:components/ActivityFeed/ActivityFeedProvider, ui:components/DataQuality/IncidentManager/Severity

## ui:components/Entity/VersionTable
엔티티 버전 비교 화면에서 컬럼 등 변경된 항목을 표로 보여주는 VersionTable 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/common/NextPrevious, ui:components/common/RichTextEditor

## ui:components/Entity/Voting
엔티티의 추천·비추천 투표 버튼과 개수를 보여주고 투표를 처리하는 Voting 컴포넌트. VotingProps 를 정의한다.
- 파일 2개
- 이어진 모듈: ui:components/DataProducts/DataProductsDetailsPage, ui:components/Database/TableQueries, ui:components/Domain/DomainDetails, ui:components/Glossary/GlossaryHeader

## ui:components/MlModel/MlModelDetail
ML 모델 상세 화면. MlModelDetail 이 MlModelFeaturesList 로 피처 목록을, SourceList 로 피처 소스를 보여 준다.
- 파일 4개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:enums

## ui:components/MlModel/MlModelVersion
ML 모델의 버전 변경 이력을 비교해 보여 주는 MlModelVersion 컴포넌트와 MlModelVersionProp 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, schema:entity/policies

## ui:components/Pipeline/Execution
파이프라인 실행 이력 탭 Execution 컴포넌트. 목록 보기와 트리 보기를 전환한다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, schema:entity/data, ui:components/Pipeline/Execution/ListView

## ui:components/Pipeline/Execution/ListView
파이프라인 실행 이력을 목록으로 보여주는 ListViewTab 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/Pipeline/Execution, ui:components/common/ErrorWithPlaceholder, ui:components/common/Table

## ui:components/Pipeline/Execution/TreeView
파이프라인 실행 이력을 트리 형태로 보여주는 TreeViewTab 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/Pipeline/Execution, ui:utils, ui:utils/date-time

## ui:components/Pipeline/PipelineDetails
파이프라인 상세 페이지 PipelineDetails 컴포넌트. props 타입은 PipeLineDetailsProp.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/DataAssets/DataAssetsHeader, ui:context/PermissionProvider

## ui:components/Pipeline/PipelineTaskTab
파이프라인 상세의 태스크 탭 PipelineTaskTab. 파이프라인 태스크 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, schema:entity/data

## ui:components/Pipeline/PipelineVersion
파이프라인 버전 비교 화면 PipelineVersion 컴포넌트. props 타입은 PipelineVersionProp.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/Pipeline/TasksDAGView
파이프라인 태스크 관계를 그래프로 그리는 TasksDAGView 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Pipeline/PipelineTaskTab, ui:components/Pipeline/TasksDAGView/TaskNode

## ui:components/Pipeline/TasksDAGView/TaskNode
TasksDAGView 그래프에서 태스크 하나를 나타내는 노드 TaskNode 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Pipeline/TasksDAGView, ui:enums

## ui:components/SearchIndexVersion
검색 인덱스 버전 비교 화면 SearchIndexVersion 컴포넌트. props 타입은 SearchIndexVersionProps.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/Suggestions/SuggestionsAlert
변경 제안(Suggestion)이 있을 때 안내와 수락/거절 동작을 보여주는 SuggestionsAlert 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/Suggestions/SuggestionsProvider, ui:types, ui:components/DataAssets/DataAssetsHeader, ui:components/Database/TableDescription

## ui:components/Suggestions/SuggestionsProvider
제안(Suggestion) 데이터를 불러와 SuggestionsContext 로 하위에 공급하고 수락/거절 동작을 처리하는 SuggestionsProvider. useSuggestionsContext 로 쓴다.
- 파일 2개
- 이어진 모듈: schema:entity, ui:components/Suggestions/SuggestionsAlert, ui:components/Suggestions/SuggestionsSlider, ui:hooks

## ui:components/Suggestions/SuggestionsSlider
여러 제안(Suggestion)을 슬라이더 형태로 넘겨보며 보여주는 SuggestionsSlider 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Suggestions/SuggestionsProvider, ui:components/common/AvatarCarousel, ui:components/common/EntityDescription, ui:types

## ui:components/Topic/TopicDetails
토픽(Topic) 상세 페이지를 구성하는 TopicDetails 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/ActivityFeed/ActivityFeedTab

## ui:components/Topic/TopicSchema
토픽의 스키마 필드를 보여주는 TopicSchema 컴포넌트. SchemaViewType 으로 보기 방식을 바꾼다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:constants

## ui:components/Topic/TopicVersion
토픽의 변경 이력 버전을 비교해 보여주는 TopicVersion 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, schema:entity/policies

## ui:components/common/EntityDescription
엔티티 설명을 보여 주고 편집하는 Description 컴포넌트와 DescriptionProps. 설명 편집 모달과 연결된다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, schema:entity/domains, ui-core:components/base/box

## ui:components/common/EntityDescription/EntityAttachmentProvider
엔티티 첨부 파일 컨텍스트를 제공하는 EntityAttachmentProvider 와 useEntityAttachment 훅. EntityAttachmentType 을 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor, ui:components/APIEndpoint/APIEndpointSchema, ui:components/BlockEditor/Extensions/File, ui:components/BlockEditor/Extensions/image

## ui:context/RuleEnforcementProvider
엔티티 규칙을 불러와 데이터 자산이 규칙을 만족하는지 검사하는 RuleEnforcementProvider 와 useRuleEnforcementProvider 훅.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:rest, ui:components/AppRouter

## ui:pages/APICollectionPage
API 컬렉션 상세 페이지와 버전 페이지, 컬렉션에 속한 API 엔드포인트 목록 탭(APIEndpointsTab)을 보여준다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:rest

## ui:pages/APIEndpointPage
API 엔드포인트 엔티티의 상세 페이지(APIEndpointPage).
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/AddQueryPage
테이블에 SQL 쿼리를 추가하는 AddQueryPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:constants, ui:rest

## ui:pages/AlertDetailsPage
알림(Alert) 상세 페이지 AlertDetailsPage. 설정, 최근 이벤트 등 탭과 AlertDetailsPageProps 를 정의한다.
- 파일 2개
- 이어진 모듈: ui:pages/AlertDetailsPage/hooks, ui:components/AppRouter, ui:enums, ui:pages/AlertDetailsPage/components

## ui:pages/AlertDetailsPage/components
알림 상세 화면의 본문을 그리는 AlertDetailsContent 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:pages/AlertDetailsPage, schema:events, ui:components/Entity/EntityHeaderTitle, ui:components/common/DeleteModal

## ui:pages/AlertDetailsPage/hooks
알림 상세 페이지의 데이터 조회와 상태를 맡는 useAlertDetailsPage, 권한 계산을 맡는 useAlertDetailsPermissions 훅.
- 파일 2개
- 이어진 모듈: ui:utils, ui:pages/AlertDetailsPage, ui:constants, ui:context/PermissionProvider

## ui:pages/BotDetailsPage
봇(Bot) 상세 페이지. 봇 토큰, 설명, 연결된 사용자 정보를 보여주고 수정한다.
- 파일 1개
- 이어진 모듈: ui:context/PermissionProvider, ui:enums, ui:hooks, ui:rest

## ui:pages/ChartDetailsPage
차트(Chart) 엔티티 상세 페이지 ChartDetailsPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/ContainerPage
스토리지 컨테이너 엔티티의 상세 페이지 ContainerPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:hooks

## ui:pages/CustomizeDetailsPage
페르소나별 상세 페이지 커스터마이징 화면. CustomizeDetailsPage 가 PageTypeToEntityTypeMap 으로 페이지 유형을 엔티티 유형에 대응시킨다.
- 파일 2개
- 이어진 모듈: schema:system/ui, ui:enums, ui:pages/CustomizablePage, ui:utils/CustomizePage

## ui:pages/DashboardDetailsPage
대시보드 상세 페이지. DashboardDetailsPage.component.tsx 가 대시보드와 그에 속한 차트(ChartType) 정보를 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, schema:entity/data, ui:context/PermissionProvider

## ui:pages/DataModelPage
데이터 모델 상세 페이지. DataModelPage.component.tsx 가 데이터 모델 엔티티의 정보와 탭을 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/DatabaseDetailsPage
데이터베이스 상세 페이지. DatabaseDetailsPage.tsx 가 데이터베이스 엔티티의 정보와 하위 스키마 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:hooks

## ui:pages/DatabaseSchemaPage
데이터베이스 스키마 상세 페이지. DatabaseSchemaPage.component.tsx 와 SchemaTablesTab 이 스키마 정보와 소속 테이블 목록을 보여준다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:hooks

## ui:pages/DatabaseSchemaVersionPage
데이터베이스 스키마의 버전 이력 페이지. DatabaseSchemaVersionPage.tsx 가 스키마 버전별 변경 내용을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:context/PermissionProvider

## ui:pages/DatabaseVersionPage
데이터베이스의 버전 이력 페이지. DatabaseVersionPage.tsx 가 데이터베이스 버전별 변경 내용을 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:type, ui:context/PermissionProvider, ui:enums

## ui:pages/DirectoryDetailsPage
디렉터리 엔티티 상세 페이지. DirectoryDetailsPage.tsx 가 디렉터리의 정보와 탭을 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/EntityVersionPage
엔티티 버전 이력 페이지. EntityVersionPage.component.tsx 가 엔티티 유형별 VersionData 를 불러와 버전 간 차이를 보여준다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:rest, ui:utils, schema:type

## ui:pages/FileDetailsPage
파일 엔티티 상세 페이지. FileDetailsPage.tsx 가 파일의 정보와 탭을 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/MlModelPage
ML 모델 상세 페이지. MlModelPage.component.tsx 가 ML 모델 엔티티의 정보와 탭을 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/PipelineDetails
파이프라인 상세 페이지. PipelineDetailsPage.component.tsx 가 파이프라인 엔티티의 정보와 탭을 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/QueryPage
테이블에 연결된 쿼리(Query)의 상세를 보여 주는 QueryPage.component. 쿼리 내용과 메타데이터를 한 화면에 표시한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Database/TableQueries, ui:components/common/TitleBreadcrumb, ui:context/PermissionProvider

## ui:pages/SearchIndexDetailsPage
검색 인덱스(SearchIndex) 엔티티 상세 화면 SearchIndexDetailsPage. 필드, 샘플 데이터, 버전, 팔로우 같은 탭과 헤더를 구성한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:hooks, ui:components/DataAssets/DataAssetsHeader, ui:context/PermissionProvider

## ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTab
검색 인덱스 상세 화면의 필드 탭 SearchIndexFieldsTab. 검색 인덱스의 필드 목록을 SearchIndexFieldsTable 로 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/AppRouter, ui:components/Customization/GenericProvider

## ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable
검색 인덱스 필드를 트리 표로 보여 주는 SearchIndexFieldsTable. 필드 이름, 타입, 설명, 태그 셀을 렌더링한다(SearchIndexFieldsTableProps).
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, schema:entity/data

## ui:pages/ServiceDetailsPage
서비스(Service) 상세 화면 ServiceDetailsPage 와 메인 탭 ServiceMainTabContent. 서비스 아래 데이터베이스 같은 자산 목록, 수집 파이프라인, 태그 갱신을 다룬다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:rest, schema:entity/data, schema:entity/services

## ui:pages/ServiceVersionPage
서비스의 이전 버전을 비교해 보여 주는 ServiceVersionPage 와 ServiceVersionMainTabContent. 버전 간 변경된 자산 목록을 표시한다.
- 파일 3개
- 이어진 모듈: ui:rest, ui:utils, schema:type, ui:enums

## ui:pages/SpreadsheetDetailsPage
드라이브 서비스의 스프레드시트(Spreadsheet) 상세 화면 SpreadsheetDetailsPage. 시트 정보와 하위 워크시트를 탭으로 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/StoredProcedure
저장 프로시저(StoredProcedure) 상세 화면 StoredProcedurePage 와 코드를 보여 주는 StoredProcedureTab. 프로시저 정의와 메타데이터를 표시한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:constants

## ui:pages/TableDetailsPageV1
테이블 상세 화면 TableDetailsPageV1 과 로딩 중 표시용 TableDetailsPageSkeleton. 컬럼, 프로파일러, 리니지 등 탭을 구성한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, ui:rest

## ui:pages/TableDetailsPageV1/FrequentlyJoinedTables
테이블 상세 화면에서 자주 함께 조인되는 테이블을 보여 주는 FrequentlyJoinedTables.component. 조인된 테이블 목록과 링크를 표시한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, schema:entity/data, ui:components/Customization/GenericProvider

## ui:pages/TableDetailsPageV1/PartitionedKeys
테이블의 파티션 키 목록을 보여 주는 PartitionedKeys.component. 파티션 컬럼 이름을 테이블 상세 화면에 표시한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/Customization/GenericProvider, ui:components/Entity/EntityRightPanel, ui:components/common/Table

## ui:pages/TableDetailsPageV1/TableConstraints
테이블 제약 조건 표시. TableConstraints 가 제약 목록을, ForeignKeyConstraint 가 외래 키 관계를, ConstraintIcon 이 제약 종류별 아이콘을 그린다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Customization/GenericProvider, ui:components/common/WidgetActionButton

## ui:pages/TableDetailsPageV1/TableConstraints/TableConstraintsModal
테이블 제약 조건을 추가, 수정하는 TableConstraintsModal.component. 제약 종류와 컬럼을 폼으로 선택한다(TableConstraintModalProps).
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, ui:constants, ui:components/common/Loader

## ui:pages/TestSuiteDetailsPage
테스트 스위트 상세 화면 TestSuiteDetailsPage.component 와 동기화 판별 유틸. isUnfilteredTestCaseRequest, isTestCaseListSynchronized 로 테스트 케이스 목록 갱신 상태를 판단한다.
- 파일 5개
- 이어진 모듈: ui:pages/TestSuiteDetailsPage/hooks, ui:rest, ui:utils, schema:tests

## ui:pages/TestSuiteDetailsPage/hooks
테스트 스위트 상세 화면의 훅 useTestSuiteDetailsPage. 번들 테스트 스위트의 데이터를 불러오고 핸들러를 제공한다.
- 파일 1개
- 이어진 모듈: ui:pages/TestSuiteDetailsPage, ui:utils, ui:hooks, schema:tests

## ui:pages/TopicDetails
토픽(Topic) 상세 화면 TopicDetailsPage.component. 스키마, 샘플 데이터, 리니지, 설정 탭을 구성하고 수정과 팔로우를 처리한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/WorksheetDetailsPage
드라이브 서비스의 워크시트(Worksheet) 상세 화면 WorksheetDetailsPage. 컬럼과 메타데이터를 탭으로 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:constants, ui:context/PermissionProvider
