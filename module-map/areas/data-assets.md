# 영역: data-assets

테이블, 대시보드, 파이프라인, 컨테이너 같은 데이터 자산의 상세 화면과 공통 위젯, 규칙을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/APIEndpoint/APIEndpointDetails
API 엔드포인트 상세 화면. APIEndpointDetails 컴포넌트와 APIEndpointDetailsProps 타입을 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(APIEndpointDetails.interface.ts, APIEndpointDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/APIEndpoint/APIEndpointSchema
API 엔드포인트의 스키마 보기 화면. SchemaViewType 으로 요청과 응답 스키마 보기 형태를 나눈다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(APIEndpointSchema.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, schema:type

## ui:components/APIEndpoint/APIEndpointVersion
API 엔드포인트의 버전 기록 화면. APIEndpointVersion 컴포넌트가 APIEndpointVersionProp 을 받아 버전을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(APIEndpointVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, ui:components/common/TabsLabel

## ui:components/Chart/ChartDetails
차트(Chart) 엔티티 상세 화면을 그리는 ChartDetails 컴포넌트와 ChartDetailsProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ChartDetails.component.tsx, ChartDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, schema:entity/data

## ui:components/Chart/ChartVersion
차트(Chart) 엔티티의 버전 비교 화면을 그리는 ChartVersion 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChartVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:components/common/TabsLabel, schema:entity/data

## ui:components/Container/ContainerChildren
컨테이너(Container) 상세의 하위 컨테이너 목록 ContainerChildren. ContainerChildrenCountContext 와 useContainerChildrenCountSetter 로 개수를 전달한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContainerChildren.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/common/EmptyPlaceholder, ui:components/common/Table

## ui:components/Container/ContainerDataModel
컨테이너(Container)의 데이터 모델 컬럼 목록을 보여 주는 ContainerDataModel 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContainerDataModel.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/common/EmptyPlaceholder

## ui:components/Container/ContainerVersion
컨테이너(Container) 엔티티의 버전 비교 화면 ContainerVersion 컴포넌트와 ContainerVersionProp 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContainerVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:constants, schema:entity/data

## ui:components/Container/ContainerWidget
컨테이너(Container) 정보를 위젯 형태로 보여 주는 ContainerWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContainerWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/AppRouter, ui:components/Container/ContainerChildren

## ui:components/Dashboard/DashboardChartTable
대시보드에 속한 차트 목록을 표로 보여 주는 DashboardChartTable.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DashboardChartTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:components/common/EmptyPlaceholder

## ui:components/Dashboard/DashboardDetails
대시보드 엔티티의 상세 화면 DashboardDetails. ChartType 과 ChartsPermissions 로 차트와 권한을 다룬다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DashboardDetails.component.tsx, DashboardDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui:enums

## ui:components/Dashboard/DashboardVersion
대시보드의 변경 이력 버전을 비교해 보여 주는 DashboardVersion 화면.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DashboardVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/Table

## ui:components/Dashboard/DataModel/DataModelVersion
대시보드 데이터 모델의 변경 이력 버전을 보여 주는 DataModelVersion 화면.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataModelVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/Dashboard/DataModel/DataModels
UI 대시보드 데이터 모델 화면. DataModelDetails 와 DataModelsTable 이 대시보드 데이터 모델의 상세와 컬럼 목록을 표로 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataModelsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui-core:icons, ui:enums

## ui:components/Dashboard/DataModel/DataModels/ModelTab
대시보드 데이터 모델 상세에서 컬럼 모델 정보를 보여 주는 ModelTab 탭.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ModelTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:components/common/Table, ui:constants

## ui:components/DataAssetRules
데이터 자산 규칙(시맨틱 규칙)을 목록으로 보고 추가, 수정, 삭제하는 DataAssetRules 화면. AddEditSemanticsRuleModal 과 useSemanticsRuleList 를 쓴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataAssetRules.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui:utils, schema:settings, ui-core:components/application/modals

## ui:components/DataAssetSummaryPanelV1
데이터 자산의 요약 패널 DataAssetSummaryPanelV1. TestCaseStatusCounts 로 테스트 케이스 상태별 개수를 함께 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataAssetSummaryPanelV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, ui:constants, ui:enums

## ui:components/DataAssets/AssetHealthWidget
자산 상세의 건강 상태 위젯 AssetHealthWidget. useAssetHealth 와 utils 가 파이프라인, 데이터 품질, 관측성, 계약 상태 행과 헤더를 만든다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AssetHealthRowItem.component.tsx, AssetHealthWidget.component.tsx, AssetHealthWidget.constant.ts, AssetHealthWidget.utils.ts, useAssetHealth.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, schema:entity/services/ingestionPipelines, ui:enums

## ui:components/DataAssets/AssetsSelectionModal
자산을 골라 다른 엔티티에 연결하는 AssetSelectionModal 과 AssetSelectionDrawer. useAssetSelectionState 가 선택 상태를 관리하고 Footer 가 확인 동작을 맡는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(AssetSelectionContentBody.tsx, AssetSelectionDrawer.tsx, AssetSelectionFooter.tsx, AssetSelectionModal.interface.ts, AssetSelectionModal.tsx, useAssetSelectionState.ts); 이름은 그대로
- 이어진 모듈: schema:entity/data, schema:entity/services, ui:enums, ui:rest

## ui:components/DataAssets/CommonWidgets
데이터 자산 상세 페이지 공통 우측 위젯. CommonWidgets 디스패처, 위젯 레지스트리, resolveWidgetKey, 태그·설명 갱신 훅(useTagsUpdateHandler)이 있다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CommonWidgets.hooks.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataAssets/CommonWidgets/widgets, ui:utils, ui:enums, schema:entity/data

## ui:components/DataAssets/CommonWidgets/widgets
데이터 자산 공통 위젯 구현. Description, Tags, Owner, Domain, Tier, Certification, Glossary, DataProducts, Reviewer, CustomProperties 위젯이 있다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(CustomPropertiesWidget.tsx, GlossaryWidget.tsx, OwnerWidget.tsx, TagsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataAssets/CommonWidgets, ui:components/AppRouter, schema:entity/data, ui:components/common/Skeleton/EntityDetailWidgetSkeleton

## ui:components/DataAssets/DataAssetAsyncSelectList
서버에서 옵션을 비동기로 불러와 데이터 자산을 고르는 선택 목록 DataAssetAsyncSelectList.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataAssetAsyncSelectList.interface.ts, DataAssetAsyncSelectList.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataAssets/DataAssetSelectList, ui:components/ContextCenter/CreateMemoryModal, ui:enums, ui:components/Database/TableQueries/QueryUsedByOtherTable

## ui:components/DataAssets/DataAssetSelectList
데이터 자산 선택 목록 UI. DataAssetSelectList, DataAssetPickerShell, 행·개수 바·푸터·로딩 조각과 비동기로 옵션을 불러오는 useAsyncDataAssetOptions 훅을 둔다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DataAssetPickerRow.tsx, DataAssetPickerShell.tsx, useAsyncDataAssetOptions.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataAssets/DataAssetAsyncSelectList, ui:utils, ui-core:components/base/box, ui-core:components/foundations

## ui:components/DataAssets/DataAssetsHeader
데이터 자산 상세 페이지 상단의 DataAssetsHeader. 자산 이름, 소유자, 도메인, 팔로우(FollowStarIcon), 통계 항목(StatItem)을 보여 주고 자산 유형별 타입을 정의한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:entity/data, ui:utils, ui-core:icons, schema:entity/services

## ui:components/DataAssets/DataAssetsVersionHeader
엔티티 버전 이력 화면의 상단에 쓰는 DataAssetsVersionHeader.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataAssetsVersionHeader.interface.ts, DataAssetsVersionHeader.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/common/TitleBreadcrumb, ui:enums

## ui:components/DataAssets/DomainAssetDryRunModal
도메인에 자산을 옮길 때 사전 실행 결과를 보여 주는 DomainAssetDryRunModal.
- 파일 2개
- 이어진 모듈: schema:type, ui:utils, ui-core:components/application/modals, ui-core:components/base/alert

## ui:components/DataAssets/EntityHeaderProperties
엔티티 상세 헤더에 표시할 커스텀 속성 UI. EntityHeaderProperties, CustomizeEntityHeaderPanel, HeaderCustomPropertyEditor 와 useHeaderCustomProperties 훅이 고정할 속성을 고르고 편집한다.
- 파일 6개
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/base/buttons, ui:components/DataAssets/DataAssetsHeader

## ui:components/DataAssets/ReviewerLabelV2
엔티티의 리뷰어를 표시하고 바꾸는 ReviewerLabelV2 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ReviewerLabelV2.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity, schema:entity/policies

## ui:components/Database/ColumnDetailPanel
UI 테이블 컬럼 상세 패널. ColumnDetailPanel 이 컬럼의 설명, 태그, 커스텀 속성, 테스트를 보여 주고 NestedColumnsSection 이 중첩 컬럼을 보여 준다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ColumnDetailPanel.component.tsx, NestedColumnsSection.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:icons, ui:components/Customization/GenericProvider

## ui:components/Database/ColumnDetailPanel/KeyProfileMetrics
컬럼 상세 패널의 핵심 프로파일 지표 KeyProfileMetrics. 컬럼 프로파일의 주요 지표(ProfileMetric)를 보여 준다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui-core:components/base/tooltip, ui-core:icons, ui:components/Database/ColumnDetailPanel

## ui:components/Database/ColumnFilter
테이블 컬럼을 고르는 필터 컴포넌트. ColumnFilter 가 컬럼 기준으로 결과를 걸러낸다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnFilter.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/checkbox, ui:components/APIEndpoint/APIEndpointSchema, ui:components/Container/ContainerDataModel

## ui:components/Database/DatabaseSchema/DatabaseSchemaTable
데이터베이스 스키마 화면의 스키마 목록 테이블. DatabaseSchemaTable 이 DatabaseSchemaTableProps 로 스키마 행을 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DatabaseSchemaTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:hooks

## ui:components/Database/Profiler/DataObservability
프로파일러의 데이터 옵저버빌리티 탭. DataObservabilityTab 이 테이블의 테스트와 인시던트 현황을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataObservabilityTab.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:utils, schema:tests, ui-core:components/application/tabs

## ui:components/Database/Profiler/DataObservability/TabFilters
데이터 옵저버빌리티 탭의 상단 필터 모음. TabFilters 컴포넌트가 탭 목록을 걸러낸다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TabFilters.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui-core:components/base/buttons, ui-core:icons, ui:utils

## ui:components/Database/Profiler/DataQualityTab
프로파일러의 데이터 품질 탭. DataQualityTab 이 테이블 또는 컬럼에 걸린 테스트 케이스 목록과 동작을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataQualityTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:tests, ui:enums

## ui:components/Database/Profiler/ProfilerDashboard
프로파일러 대시보드 공통 타입. ProfilerDetailsCardProps, TestCaseAction, TestCasePermission 등 데이터 품질 탭과 차트용 인터페이스.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(profilerDashboard.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TestSummary, schema:tests, ui:components/Database/Profiler/TableProfiler

## ui:components/Database/Profiler/ProfilerDetailsCard
프로파일러 지표를 차트로 보여주는 카드. ProfilerDetailsCard 컴포넌트가 시계열 프로파일 값을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilerDetailsCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:charts, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/Database/Profiler/ProfilerLatestValue
프로파일러 최신 측정값을 보여주는 ProfilerLatestValue 컴포넌트. 지표별 가장 최근 값을 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilerLatestValue.tsx); 이름은 그대로
- 이어진 모듈: ui-core:charts, ui-core:components/base/box, ui-core:components/base/card, ui:components/Database/Profiler/ProfilerDashboard

## ui:components/Database/Profiler/ProfilerSettings
테이블 프로파일러 설정 UI. ProfilerSettings 폼과 CustomRangeWidget, ProfilerObjectFieldTemplate 로 샘플링 같은 설정을 편집한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CustomRangeWidget.tsx, ProfilerObjectFieldTemplate.tsx, ProfilerSettings.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/buttons, ui:components/common/Form/JSONSchema/JSONSchemaTemplate, ui:utils

## ui:components/Database/Profiler/ProfilerStateWrapper
프로파일러 차트와 상태를 감싸는 래퍼. ProfilerStateWrapper 가 제목과 로딩, 빈 상태를 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilerStateWrapper.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton, ui:components/Database/Profiler/ProfilerDashboard

## ui:components/Database/Profiler/TableProfiler
테이블 프로파일러 본체. TableProfilerProvider 컨텍스트와 ColumnPickerMenu, ColumnSummary, SingleColumnProfile, ProfilerClassBase 가 있다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(ColumnPickerMenu.tsx, ColumnSummary.tsx, ProfilerClassBase.ts, SingleColumnProfile.tsx, TableProfiler.interface.ts, TableProfilerProvider.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:icons, ui:rest

## ui:components/Database/Profiler/TableProfiler/ColumnProfileTable
테이블 프로파일러의 컬럼 프로파일 테이블. ColumnProfileTable 이 컬럼별 프로파일 지표와 테스트 상태를 행으로 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ColumnProfileTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TableProfiler, ui-core:icons, ui:components/common/EmptyPlaceholder

## ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs
테이블 프로파일러의 커스텀 메트릭 그래프. CustomMetricGraphs 가 커스텀 메트릭 값을 차트로 그리고 메뉴 옵션을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomMetricGraphs.component.tsx, CustomMetricGraphs.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:charts, ui:utils, ui:components/Database/Profiler/ProfilerDashboard, ui:components/Database/Profiler/TableProfiler

## ui:components/Database/Profiler/TableProfiler/IncidentsTab
테이블 프로파일러의 인시던트 탭. IncidentsTab 이 테이블 테스트 케이스의 인시던트 목록을 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Database/Profiler/TableProfiler, ui:components/IncidentManager

## ui:components/Database/Profiler/TableProfiler/NoProfilerBanner
프로파일러 데이터가 없을 때 나오는 안내 배너. NoProfilerBanner 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NoProfilerBanner.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/tooltip, ui-core:components/foundations/featured-icon, ui:components/Database/Profiler/TableProfiler/ColumnProfileTable

## ui:components/Database/Profiler/TableProfiler/ProfilerProgressWidget
프로파일러 진행률을 보여주는 ProfilerProgressWidget. 테스트나 지표 진행 비율을 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilerProgressWidget.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/progress-indicators, ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/Database/Profiler/TableProfiler

## ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal
테이블 프로파일러 설정 모달(ProfilerSettingsModal). 프로파일 대상 컬럼과 지표를 고르고 toProfilerConfig 로 설정값을 만들어 저장한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfilerSettingsModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui-core:components/base/input, ui-core:icons, schema:entity/data

## ui:components/Database/Profiler/TableProfiler/QualityTab
테이블 프로파일러의 데이터 품질 탭. QualityTab 이 테이블에 걸린 테스트 케이스 목록과 결과를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QualityTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui:enums

## ui:components/Database/Profiler/TableProfiler/TableProfilerChart
테이블 프로파일러의 차트 탭 화면. TableProfilerChart 가 테이블 단위 프로파일 지표를 그래프로 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableProfilerChart.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Database/Profiler/TableProfiler, schema:entity/data, ui-core:components/base/tooltip

## ui:components/Database/Profiler/TestSummary
테스트 케이스 요약 패널(TestSummary). 실행 이력 그래프 TestSummaryGraph, 실행 목록, 상태 범례, 기대값 대비 결과 문구를 보여 주고 선택한 실행을 URL 에 둔다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TestSummary.tsx, TestSummaryGraph.tsx); 이름은 그대로
- 이어진 모듈: schema:tests, ui-core:charts, ui:components/DataQuality/IncidentManager/RunDetailsCard, ui:utils/DataQuality

## ui:components/Database/Profiler/TestSummary/RunSummaryTiles
테스트 실행 결과 요약 타일 RunSummaryTiles. getRunSummary가 완료된 실행 대비 통과 비율 등을 계산한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RunSummaryTiles.tsx); 이름은 그대로
- 이어진 모듈: schema:tests, ui:components/Database/Profiler/TestSummary, ui-core:components/base/box, ui-core:components/foundations

## ui:components/Database/Profiler/TestSummaryCustomTooltip
테스트 결과 그래프에 마우스를 올릴 때 나오는 툴팁. TestSummaryCustomTooltip 컴포넌트가 실행 결과 값을 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSummaryCustomTooltip.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/tasks, schema:tests, ui-core:components/application/owner, ui-core:components/base/box

## ui:components/Database/RetentionPeriod
데이터베이스 엔티티의 보존 기간(Retention Period)을 보여주고 수정하는 컴포넌트. RetentionPeriodProps 를 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RetentionPeriod.component.tsx, RetentionPeriod.interface.ts); 새 이름: isValidRetentionPeriod, formatRetentionPeriod
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/alert, ui-core:components/base/buttons, ui-core:components/base/input

## ui:components/Database/SampleDataTable
테이블 샘플 데이터를 표로 보여주는 모듈. SampleDataTable 컴포넌트와 RowData 셀, CSV 내보내기용 buildSampleDataCSVContent 를 가진다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(RowData.tsx, SampleData.interface.ts, SampleDataTable.component.tsx, SampleDataTable.utils.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:components/foundations, ui-core:icons

## ui:components/Database/SampleDataWithMessages
샘플 데이터가 없거나 문제가 있을 때 메시지와 함께 샘플 데이터를 보여주는 화면. SampleDataWithMessages 와 MessageCard 로 구성된다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MessageCard.tsx, SampleDataWithMessages.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:rest, ui-core:components/application/accordion, ui-core:components/base/badges

## ui:components/Database/SchemaEditor
SQL 등 스키마와 코드를 보여주고 편집하는 에디터. SchemaEditor 가 CodeEditor 를 감싸며 Mode 와 SchemaEditorProps 를 쓴다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CodeEditor.tsx, SchemaEditor.interface.ts, SchemaEditor.tsx); 없어진 이름: Mode
- 이어진 모듈: ui:interface, ui:components/Modals/SchemaModal, ui:components/common/CopyButton, ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers

## ui:components/Database/SchemaTable
UI 테이블 스키마 탭. SchemaTable 이 컬럼 표를 그리고, ColumnCustomPropertyCell 이 컬럼별 커스텀 속성 열을, SchemaTable.utils 가 컬럼 검색 필터를 처리한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ColumnCustomPropertyCell.tsx, ColumnCustomPropertyCell.utils.tsx, SchemaTable.component.tsx); 새 이름: ExtensionUpdateHandler
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/Database/StoredProcedureCodeCard
스토어드 프로시저의 코드를 보여주는 카드 컴포넌트. StoredProcedureCodeCard 가 프로시저 정의 코드를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(StoredProcedureCodeCard.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:components/base/card, ui:components/AppRouter, ui:components/Customization/GenericProvider

## ui:components/Database/StoredProcedureVersion
스토어드 프로시저의 버전 이력 비교 화면. StoredProcedureVersion 컴포넌트가 StoredProcedureVersionProp 으로 선택된 버전을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(StoredProcedureVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/Database/TableDataCardBody
검색 결과나 목록의 테이블 카드 본문 영역. TableDataCardBody 가 설명, 소유자, 태그 등 요약 정보를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableDataCardBody.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:components/ExploreV1/ExploreSearchCard, ui:components/Tag/TagsViewer

## ui:components/Database/TableDescription
테이블 설명을 보여주고 수정하는 컴포넌트. TableDescription 이 TableDescriptionProps 를 받아 설명 편집을 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableDescription.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/data, ui-core:components/base/box

## ui:components/Database/TableQueries
테이블에 연결된 쿼리 목록 화면. TableQueries 가 쿼리를 조회·필터링하고 QueryCard 가 각 쿼리와 투표 정보를 보여준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(QueryCard.tsx, TableQueries.interface.ts, TableQueries.tsx); 없어진 이름: QueryVoteType, QueryVote
- 이어진 모듈: ui:constants, ui:enums, ui:utils, ui-core:icons

## ui:components/Database/TableQueries/QueryCardExtraOption
쿼리 카드의 추가 동작 메뉴. QueryCardExtraOption 이 QueryCardExtraOptionProps 로 쿼리 수정·삭제 등 옵션을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(QueryCardExtraOption.component.tsx, QueryCardExtraOption.interface.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/base/buttons, ui:hooks

## ui:components/Database/TableQueries/QueryUsedByOtherTable
쿼리가 함께 사용하는 다른 테이블 목록을 보여주는 컴포넌트. QueryUsedByOtherTable 이 연관 테이블을 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QueryUsedByOtherTable.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/DataAssets/DataAssetAsyncSelectList, ui:components/Database/TableQueries, ui:enums, ui:utils

## ui:components/Database/TableQueries/TableQueryRightPanel
테이블 쿼리 상세의 오른쪽 패널. TableQueryRightPanel 이 쿼리의 소유자, 사용 테이블 등 메타데이터를 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableQueryRightPanel.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:icons, schema:type

## ui:components/Database/TableTags
테이블 컬럼의 태그와 용어집 용어를 표시하고 수정하는 컴포넌트. TableTags 가 TableTagsProps 로 태그 편집을 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TableTags.component.tsx, TableTags.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:constants, schema:type, ui:components/APIEndpoint/APIEndpointSchema

## ui:components/Database/TableVersion
테이블의 버전 이력 비교 화면. TableVersion 컴포넌트가 TableVersionProp 으로 버전별 변경 내용을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/DriveService/Directory
드라이브 서비스의 디렉터리 상세 화면. DirectoryDetails 가 DirectoryDetailsProps 로 디렉터리 정보와 탭을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DirectoryDetails.interface.ts, DirectoryDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/DriveService/Directory/DirectoryChildrenTable
디렉터리 하위 항목을 표로 보여주는 DirectoryChildrenTable. 디렉터리 안의 파일과 폴더 목록을 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DirectoryChildrenTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:components/common/Table, schema:entity/data

## ui:components/DriveService/Directory/DirectoryVersion
디렉터리의 버전 이력 비교 화면. DirectoryVersion 이 DirectoryVersionProps 로 버전별 변경을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DirectoryVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/Table

## ui:components/DriveService/File
드라이브 서비스의 파일 상세 화면. FileDetails 가 FileDetailsProps 로 파일 정보와 탭을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(FileDetails.interface.ts, FileDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/DriveService/File/FileColumnsTable
파일의 컬럼 목록을 표로 보여주는 FileColumnsTable. 파일 안에 정의된 컬럼 정보를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FileColumnsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/common/EmptyPlaceholder, ui:components/common/Table

## ui:components/DriveService/File/FileVersion
파일의 버전 이력 비교 화면. FileVersion 이 FileVersionProps 로 버전별 변경 내용을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FileVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/DriveService/File/FilesTable
파일 목록을 표로 보여주는 FilesTable. FilesTableProps 로 받은 파일들을 드라이브 서비스 화면에 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FilesTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:entity/data, ui-core:icons

## ui:components/DriveService/Spreadsheet
드라이브 서비스의 스프레드시트 상세 화면. SpreadsheetDetails 가 SpreadsheetDetailsProps 로 정보와 탭을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SpreadsheetDetails.interface.ts, SpreadsheetDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/DriveService/Spreadsheet/SpreadsheetVersion
스프레드시트의 버전 이력 비교 화면. SpreadsheetVersion 이 SpreadsheetVersionProps 로 버전별 변경을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SpreadsheetVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/Table

## ui:components/DriveService/Spreadsheet/SpreadsheetsTable
스프레드시트 목록을 표로 보여주는 SpreadsheetsTable. SpreadsheetsTableProps 로 받은 항목을 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SpreadsheetsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:entity/data, ui-core:icons

## ui:components/DriveService/Spreadsheet/WorkflowsTable
스프레드시트 화면에서 워크시트 목록을 표로 보여주는 WorkflowsTable 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:components/common/Table, schema:entity/data

## ui:components/DriveService/Worksheet
드라이브 서비스의 워크시트 상세 화면. WorksheetDetails 가 WorksheetDetailsProps 로 정보와 탭을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(WorksheetDetails.interface.ts, WorksheetDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/DriveService/Worksheet/WorksheetColumnsTable
워크시트의 컬럼 목록을 표로 보여주는 WorksheetColumnsTable. 워크시트에 정의된 컬럼 정보를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorksheetColumnsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:components/common/Table, ui:constants

## ui:components/DriveService/Worksheet/WorksheetVersion
워크시트의 버전 이력 비교 화면. WorksheetVersion 이 WorksheetVersionProps 로 버전별 변경 내용을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorksheetVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:constants, schema:entity/data

## ui:components/Entity/EntityDetailsPageSkeleton
엔티티 상세 페이지를 불러오는 동안 보여 주는 스켈레톤 화면. EntityDetailsPageSkeleton 이 상단 자리표시자를 그린다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/grid, ui-core:components/base/skeleton

## ui:components/Entity/EntityExportModalProvider
엔티티 내보내기 모달과 Provider. EntityExportModalProvider 가 CSV·PDF 내보내기 작업과 웹소켓 응답을 관리하고 EntityExportModal 이 화면을 그린다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(EntityExportModal.component.tsx, EntityExportModalProvider.component.tsx, EntityExportModalProvider.interface.ts); 없어진 이름: CSVExportResponse
- 이어진 모듈: ui:utils, ui:constants, ui-core:components/base/input, ui:components/NavBar

## ui:components/Entity/EntityHeader
엔티티 상세 페이지 상단 헤더. EntityHeader 컴포넌트가 엔티티 이름, 경로, 아이콘과 동작 버튼을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityHeader.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/TitleBreadcrumb, ui:components/DataProducts/DataProductsDetailsPage, ui:components/Domain/DomainDetails, ui:components/Entity/EntityHeaderTitle

## ui:components/Entity/EntityHeaderTitle
엔티티 헤더의 제목 영역. EntityHeaderTitle 이 EntityHeaderTitleProps 로 아이콘, 이름, 표시 이름을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityHeaderTitle.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:enums, ui-core:components/base/badges

## ui:components/Entity/EntityHoverCardBody
UI 엔터티 호버 카드 본문. EntityHoverCardBody 가 마우스를 올린 엔터티를 읽어 ContextCard 로 보여 주고, getEntityHoverCardIcon 이 아이콘을 고른다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/context-card, ui:components/common/PopOverCard, ui-core:components/base/badges, ui:components/Entity/EntityHoverCardDetails

## ui:components/Entity/EntityHoverCardDetails
UI 엔터티 호버 카드의 상세 영역. EntityHoverCardDetails 가 칩이 가리키는 항목의 한 페이지를 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/tag, ui-core:components/application/context-card, ui-core:components/base/progress-indicators, ui:utils/entity/hover-card

## ui:components/Entity/EntityInfoDrawer
UI 리니지 정보 드로어. EdgeInfoDrawer 가 리니지 엣지의 개요를 보여 주고, buildEdgeOverviewData 가 개요 데이터를 만들며, 엔터티와 엣지 정보 타입을 정의한다.
- 파일 3개
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, schema:api/lineage

## ui:components/Entity/EntityLineage
엔티티 리니지 캔버스. CustomNodeV1 이 노드를, CanvasEdgeRenderer 가 엣지를, CustomControls 가 조작 버튼을 그리며 LineageConfigModal 과 LineageTimeFilter 가 깊이와 시간 범위 설정을 받는다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(CanvasButtonPopover.component.tsx, CanvasEdgeRenderer.component.tsx, CustomControls.component.tsx, CustomNode.utils.tsx, CustomNodeV1.component.tsx, LineageNodeLabelV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:hooks, ui-core:components/base/buttons

## ui:components/Entity/EntityLineage/AppPipelineModel
리니지 엣지에 파이프라인을 연결하는 모달. AddPipeLineModal 이 엣지에 붙일 파이프라인을 선택해 추가한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddPipeLineModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:enums, schema:entity

## ui:components/Entity/EntityLineage/ArchitectureLayerLegend
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/toggle, ui-core:components/foundations

## ui:components/Entity/EntityLineage/ArchitectureLayerTag
리니지 노드가 속한 아키텍처 레이어를 레이어 색상의 태그로 보여주는 ArchitectureLayerTag 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/box, ui-core:components/foundations, ui:components/Entity/EntityLineage, ui:components/Entity/EntityLineage/ArchitectureLayerLegend

## ui:components/Entity/EntityLineage/LineageControlButtons
리니지 화면의 줌과 보기 제어 버튼 모음. LineageControlButtons 컴포넌트가 담당한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LineageControlButtons.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/Entity/EntityLineage/LineageLayers
리니지 화면의 레이어 선택 컨트롤. LineageLayers 가 LineageLayersProps 로 컬럼 레벨, 도메인 등 표시 레이어 전환을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageLayers.interface.ts, LineageLayers.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:api/lineage, ui:enums, ui:hooks/lineage

## ui:components/Entity/EntityLineage/LineageSearchSelect
리니지 화면의 노드 검색 선택 컴포넌트. LineageSearchSelect 가 입력어에 맞는 옵션을 고르고 getVisibleOptions 가 보일 옵션을 정한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LineageSearchSelect.tsx, LineageSearchSelect.utils.ts); 새 이름: getNodeOptionSubtitle
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, ui:interface

## ui:components/Entity/EntityLineage/LoadMoreNode
리니지 그래프에서 숨겨진 노드를 더 불러오는 LoadMoreNode 컴포넌트. 노드 목록 끝에 '더 보기' 형태로 표시된다.
- 파일 1개
- 이어진 모듈: ui:utils

## ui:components/Entity/EntityLineage/NodeChildren
리니지 노드 안의 컬럼 목록을 보여주는 NodeChildren 과 VirtualColumnList. 컬럼을 가상 스크롤로 그리고 EntityChildren 타입을 정의한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(NodeChildren.component.tsx, NodeChildren.interface.ts, VirtualColumnList.component.tsx); 없어진 이름: EntityChildrenItem, EntityChildren, Flatten
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Entity/EntityLineage, ui:interface

## ui:components/Entity/EntityLineage/TestSuiteSummaryWidget
리니지 노드에서 테스트 스위트의 데이터 품질 테스트 결과를 요약해 보여주는 TestSuiteSummaryWidget 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TestSuiteSummaryWidget.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Entity/EntityLineage, schema:tests, ui-core:components/base/skeleton

## ui:components/Entity/EntityPageTitle
엔티티 페이지 제목 컴포넌트 EntityPageTitle. 엔티티 상세 화면 상단의 제목을 그린다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui-core:components/base/box, ui-core:components/foundations, ui:components/Classifications/ClassificationDetails

## ui:components/Entity/EntityRightPanel
엔티티 상세의 오른쪽 패널 EntityRightPanel 과 세로 탭 내비게이션. 스키마, 리니지, 커스텀 속성 탭 집합 상수를 정의한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(EntityRightPanel.tsx, EntityRightPanelVerticalNav.constants.ts, EntityRightPanelVerticalNav.tsx); 새 이름: COLUMN_DETAIL_CUSTOM_PROPERTIES_TABS_SET
- 이어진 모듈: ui-core:icons, ui:enums, ui:utils, ui:components/Database/ColumnDetailPanel

## ui:components/Entity/EntityStatusBadge
엔티티 상태 배지 EntityStatusBadge. 엔티티의 현재 상태를 표시하고 EntityStatusDecision 이 상태를 누가, 언제, 어떤 워크플로로 정했는지 툴팁으로 보여 준다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, schema:entity/data, ui:utils, schema:governance/workflows

## ui:components/Entity/EntityVersionTimeLine
엔티티 버전 이력을 타임라인으로 나열하는 EntityVersionTimeLine 과 개별 버전 버튼 VersionButton. 버전 선택을 처리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:utils, schema:type, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Entity/EntityVersionTimeLine/BulkImportVersionSummary
벌크 임포트로 생긴 버전 변경 내역을 요약해 보여주는 BulkImportVersionSummary 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils/CSV, schema:type, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/Entity/Task/LifecycleApprovalCard
수명주기(lifecycle) 승인 태스크 카드(LifecycleApprovalCard). getLifecycleMove 로 승인이 자산을 옮기려는 다음 단계를 보여 준다.
- 파일 2개
- 이어진 모듈: schema:governance/workflows/elements/nodes/userTask, ui:components/Entity/Task/TaskTab, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/Entity/Task/MetadataCompletionTask
메타데이터 완성 태스크 카드(MetadataCompletionTask). 수명주기 단계에 필요한 필수 필드 목록과 안내 문구, 처리 payload 를 만든다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MetadataCompletionTask.tsx, MetadataCompletionTask.utils.ts); 새 이름: isRevisionTask, isRevisionRequest, getTaskTypeMessageKey
- 이어진 모듈: ui:components/discovery/personal-space/InboxPage, schema:type, ui:components/Entity/Task/TaskTab, ui:rest

## ui:components/Entity/Task/TaskReviewVotes
다중 승인자 태스크의 TaskReviewVotes 컴포넌트. 이미 결정한 검토자를 보여 주어 임계값 전에도 집계된 표를 확인할 수 있게 한다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/tasks, ui-core:components/base/box, ui-core:components/foundations

## ui:components/Entity/Task/TaskTab
태스크 상세 탭(TaskTabNew). 담당자와 소유 여부, 편집 권한, 워크플로 태스크 처리 권한을 계산하고 TaskActionSplitButton 으로 승인과 거절 동작을 낸다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TaskTab.utils.ts, TaskTabNew.component.tsx); 새 이름: getTaskCreatorLink, isMostlyRewritten
- 이어진 모듈: ui:utils, ui-core:icons, ui:rest, schema:entity

## ui:components/Entity/Task/TaskTabIncidentManagerHeader
Task 탭에서 인시던트 매니저 헤더를 보여주는 화면 컴포넌트. TasktabIncidentManagerHeaderNewFromTask 가 Task 정보로 헤더를 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TasktabIncidentManagerHeaderNewFromTask.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, schema:tests, ui-core:components/application/owner, ui-core:components/application/progress-steps

## ui:components/Entity/VersionTable
엔티티 버전 비교 화면에서 컬럼 등 변경된 항목을 표로 보여주는 VersionTable 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(VersionTable.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/common/NextPrevious, ui:components/common/RichTextEditor

## ui:components/Entity/Voting
엔티티의 추천·비추천 투표 버튼과 개수를 보여주고 투표를 처리하는 Voting 컴포넌트. VotingProps 를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(Voting.component.tsx, voting.interface.ts); 없어진 이름: VotingDataProps
- 이어진 모듈: ui-core:icons, ui:interface/entity, schema:type, ui:components/DataAssets/DataAssetsHeader

## ui:components/MlModel/MlModelDetail
ML 모델 상세 화면. MlModelDetail 이 MlModelFeaturesList 로 피처 목록을, SourceList 로 피처 소스를 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(MlModelDetail.component.tsx, MlModelDetail.interface.ts, MlModelFeaturesList.tsx, SourceList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, schema:entity/data

## ui:components/MlModel/MlModelVersion
ML 모델의 버전 변경 이력을 비교해 보여 주는 MlModelVersion 컴포넌트와 MlModelVersionProp 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MlModelVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, ui:components/common/TabsLabel

## ui:components/Pipeline/Execution
파이프라인 실행 이력 탭 Execution 컴포넌트. 목록 보기와 트리 보기를 전환한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Execution.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:entity/data, ui-core:components/application/filter-select

## ui:components/Pipeline/Execution/ListView
파이프라인 실행 이력의 목록 보기 탭. ListViewTab 이 실행 상태 표와 선택 열을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ListViewTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/Table, schema:entity/data, ui-core:components/base/buttons

## ui:components/Pipeline/Execution/TreeView
파이프라인 실행 이력을 트리 형태로 보여주는 TreeViewTab 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TreeViewTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, ui-core:, ui-core:components/base/box

## ui:components/Pipeline/PipelineDetails
파이프라인 상세 페이지 PipelineDetails 컴포넌트. props 타입은 PipeLineDetailsProp.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(PipelineDetails.component.tsx, PipelineDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, schema:entity/data

## ui:components/Pipeline/PipelineTaskTab
파이프라인 상세의 태스크 탭 PipelineTaskTab. 파이프라인 태스크 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineTaskTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:components/common/Table

## ui:components/Pipeline/PipelineVersion
파이프라인 버전 비교 화면 PipelineVersion 컴포넌트. props 타입은 PipelineVersionProp.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/Table

## ui:components/Pipeline/TasksDAGView
파이프라인 상세의 태스크 DAG 화면. TasksDAGView 가 React Flow 로 태스크 흐름도를 그린다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Pipeline/PipelineTaskTab, ui:components/Pipeline/TasksDAGView/TaskNode

## ui:components/Pipeline/TasksDAGView/TaskNode
파이프라인 태스크 DAG 의 노드. TaskNode 가 태스크 이름과 실행 상태 점(TASK_STATUS_DOT_CLASS)을 그린다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/box, ui:components/Pipeline/TasksDAGView, ui:enums

## ui:components/SearchIndexVersion
검색 인덱스 버전 비교 화면 SearchIndexVersion 컴포넌트. props 타입은 SearchIndexVersionProps.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexVersion.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/Suggestions/SuggestionsAlert
변경 제안(Suggestion)이 있을 때 안내와 수락/거절 동작을 보여주는 SuggestionsAlert 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SuggestionsAlert.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:types, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/Suggestions/SuggestionsProvider
제안(Suggestion) 데이터를 불러와 SuggestionsContext 로 하위에 공급하고 수락/거절 동작을 처리하는 SuggestionsProvider. useSuggestionsContext 로 쓴다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SuggestionsProvider.interface.ts, SuggestionsProvider.tsx); 없어진 이름: SuggestionAction
- 이어진 모듈: ui:enums, schema:entity, ui:hooks, ui:types

## ui:components/Suggestions/SuggestionsSlider
여러 제안(Suggestion)을 슬라이더 형태로 넘겨보며 보여주는 SuggestionsSlider 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SuggestionsSlider.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Topic/TopicDetails
토픽(Topic) 상세 페이지를 구성하는 TopicDetails 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TopicDetails.component.tsx, TopicDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:icons

## ui:components/Topic/TopicSchema
토픽(메시징) 스키마 필드 화면 TopicSchema. 필드 목록을 보여 주고 FIELD_SORT_ORDERS 로 정렬하며 스키마 보기 유형(SchemaViewType)을 고른다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TopicSchema.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:components/common/Table

## ui:components/Topic/TopicVersion
토픽의 변경 이력 버전을 비교해 보여주는 TopicVersion 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TopicVersion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/common/EntityDescription
엔티티 설명을 보여 주고 편집하는 Description 컴포넌트와 DescriptionProps. 설명 편집 모달과 연결된다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(Description.interface.ts, Description.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:constants, schema:entity/data

## ui:components/common/EntityDescription/EntityAttachmentProvider
엔티티 첨부 파일 컨텍스트를 제공하는 EntityAttachmentProvider 와 useEntityAttachment 훅. EntityAttachmentType 을 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityAttachmentProvider.tsx); 이름은 그대로
- 이어진 모듈: ui:components/BlockEditor, ui:components/APIEndpoint/APIEndpointSchema, ui:components/BlockEditor/Extensions/File, ui:components/BlockEditor/Extensions/image

## ui:components/discovery/database/ConstraintIcon
데이터베이스 컬럼의 제약 조건(키 등) 아이콘을 그리는 ConstraintIcon.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ConstraintIcon.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, ui-core:components/base/tooltip, ui:utils

## ui:components/discovery/database/DataTypeBadge
컬럼 데이터 타입(DataType)을 색으로 구분해 보여 주는 DataTypeBadge.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui:components/discovery/knowledge-graph, ui:utils

## ui:components/discovery/entity
엔티티 상세와 버전 라우트를 맡는 앱 모듈. EntityDetailPage 가 :entityType 경로 값에 맞는 상세 컴포넌트를 찾아 그리고 entityModule 과 ENTITY_ROUTES 가 라우트를 등록한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityDetailPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:utils, ui:components/Settings/Applications/plugins, ui:components/platform/ai-shell

## ui:context/RuleEnforcementProvider
엔티티 규칙을 불러와 데이터 자산이 규칙을 만족하는지 검사하는 RuleEnforcementProvider 와 useRuleEnforcementProvider 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RuleEnforcementProvider.interface.ts); 없어진 이름: EntityRule
- 이어진 모듈: ui:utils, ui:enums, ui:components/AppRouter, ui:components/Customization/GenericProvider

## ui:pages/APICollectionPage
API 컬렉션 상세 페이지와 버전 페이지, 컬렉션에 속한 API 엔드포인트 목록 탭(APIEndpointsTab)을 보여준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(APICollectionPage.tsx, APICollectionVersionPage.tsx, APIEndpointsTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:rest

## ui:pages/APIEndpointPage
API 엔드포인트 엔티티의 상세 페이지(APIEndpointPage).
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(APIEndpointPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/AddQueryPage
테이블에 SQL 쿼리를 추가하는 AddQueryPage 화면.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddQueryPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:constants, ui:rest

## ui:pages/AlertDetailsPage
알림(Alert) 상세 페이지 AlertDetailsPage. 설정, 최근 이벤트 등 탭과 AlertDetailsPageProps 를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AlertDetailsPage.interface.ts, AlertDetailsPage.tsx); 없어진 이름: AlertDetailsPermissions
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui:components/AppRouter, ui:pages/AlertDetailsPage/components, ui:pages/AlertDetailsPage/hooks

## ui:pages/AlertDetailsPage/components
알림 상세 화면의 본문을 그리는 AlertDetailsContent 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDetailsContent.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:enums, ui:pages/AlertDetailsPage, schema:events

## ui:pages/AlertDetailsPage/hooks
알림 상세 페이지의 상태와 동작을 묶은 useAlertDetailsPage 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useAlertDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:pages/AlertDetailsPage, ui:components/Alerts/AlertDetails/AlertConfigDetails, ui:components/Alerts/AlertDetails/AlertDiagnosticInfo

## ui:pages/BotDetailsPage
봇(Bot) 상세 페이지. 봇 토큰, 설명, 연결된 사용자 정보를 보여주고 수정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BotDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui:enums, ui:hooks, ui:rest

## ui:pages/ChartDetailsPage
차트(Chart) 엔티티 상세 페이지 ChartDetailsPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChartDetailsPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/ContainerPage
스토리지 컨테이너 엔티티의 상세 페이지 ContainerPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContainerPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, schema:entity/data

## ui:pages/CustomizeDetailsPage
페르소나별 상세 페이지 커스터마이징 화면. CustomizeDetailsPage 가 PageTypeToEntityTypeMap 으로 페이지 유형을 엔티티 유형에 대응시킨다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomizeDetailPage.interface.ts, CustomizeDetailsPage.tsx); 새 이름: getEntityTypeFromPageType
- 이어진 모듈: ui:utils/CustomizePage, schema:system/ui, ui:components/Customization/CustomizeTabWidget, ui:components/discovery/personal-space/Profile/tabs/personas/customize

## ui:pages/DashboardDetailsPage
대시보드 상세 페이지. DashboardDetailsPage.component.tsx 가 대시보드와 그에 속한 차트(ChartType) 정보를 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DashboardDetailsPage.component.tsx); 없어진 이름: ChartType
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/DataModelPage
데이터 모델 상세 페이지. DataModelPage.component.tsx 가 데이터 모델 엔티티의 정보와 탭을 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataModelPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/DatabaseDetailsPage
데이터베이스 상세 페이지. DatabaseDetailsPage.tsx 가 데이터베이스 엔티티의 정보와 하위 스키마 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DatabaseDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui-core:icons

## ui:pages/DatabaseSchemaPage
데이터베이스 스키마 상세 페이지. DatabaseSchemaPage.component.tsx 와 SchemaTablesTab 이 스키마 정보와 소속 테이블 목록을 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DatabaseSchemaPage.component.tsx, SchemaTablesTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:enums

## ui:pages/DatabaseSchemaVersionPage
데이터베이스 스키마의 버전 이력 페이지. DatabaseSchemaVersionPage.tsx 가 스키마 버전별 변경 내용을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DatabaseSchemaVersionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:pages/DatabaseVersionPage
데이터베이스의 버전 이력 페이지. DatabaseVersionPage.tsx 가 데이터베이스 버전별 변경 내용을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DatabaseVersionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:enums, schema:entity

## ui:pages/DirectoryDetailsPage
디렉터리 엔티티 상세 페이지. DirectoryDetailsPage.tsx 가 디렉터리의 정보와 탭을 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DirectoryDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:components/common/EmptyPlaceholder

## ui:pages/EntityVersionPage
엔티티 버전 이력 페이지. EntityVersionPage.component.tsx 가 엔티티 유형별 VersionData 를 불러와 버전 간 차이를 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityVersionPage.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:rest, ui:utils, schema:type

## ui:pages/FileDetailsPage
파일 엔티티 상세 페이지. FileDetailsPage.tsx 가 파일의 정보와 탭을 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FileDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:components/common/EmptyPlaceholder

## ui:pages/MlModelPage
ML 모델 상세 페이지. MlModelPage.component.tsx 가 ML 모델 엔티티의 정보와 탭을 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MlModelPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/PipelineDetails
파이프라인 상세 페이지. PipelineDetailsPage.component.tsx 가 파이프라인 엔티티의 정보와 탭을 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineDetailsPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/QueryPage
테이블에 연결된 쿼리(Query)의 상세를 보여 주는 QueryPage.component. 쿼리 내용과 메타데이터를 한 화면에 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QueryPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:components/common/TitleBreadcrumb, ui:enums

## ui:pages/SearchIndexDetailsPage
검색 인덱스(SearchIndex) 엔티티 상세 화면 SearchIndexDetailsPage. 필드, 샘플 데이터, 버전, 팔로우 같은 탭과 헤더를 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, ui-core:icons

## ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTab
검색 인덱스 상세 화면의 필드 탭 SearchIndexFieldsTab. 검색 인덱스의 필드 목록을 SearchIndexFieldsTable 로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexFieldsTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/AppRouter, ui:components/Customization/GenericProvider

## ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable
검색 인덱스 필드를 트리 표로 보여 주는 SearchIndexFieldsTable. 필드 이름, 타입, 설명, 태그 셀을 렌더링한다(SearchIndexFieldsTableProps).
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexFieldsTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, schema:entity/data

## ui:pages/ServiceDetailsPage
서비스 상세 페이지. ServiceDetailsPage 가 탭과 서비스 정보를 구성하고, ServiceMainTabContent 가 서비스 하위 항목(데이터베이스 등) 목록 패널을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ServiceDetailsPage.tsx, ServiceMainTabContent.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:entity/services, ui:constants

## ui:pages/ServiceVersionPage
서비스의 이전 버전을 비교해 보여 주는 ServiceVersionPage 와 ServiceVersionMainTabContent. 버전 간 변경된 자산 목록을 표시한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ServiceVersionMainTabContent.interface.ts, ServiceVersionMainTabContent.tsx, ServiceVersionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:type, ui:enums

## ui:pages/SpreadsheetDetailsPage
드라이브 서비스의 스프레드시트(Spreadsheet) 상세 화면 SpreadsheetDetailsPage. 시트 정보와 하위 워크시트를 탭으로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SpreadsheetDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:components/common/EmptyPlaceholder

## ui:pages/StoredProcedure
저장 프로시저(StoredProcedure) 상세 화면 StoredProcedurePage 와 코드를 보여 주는 StoredProcedureTab. 프로시저 정의와 메타데이터를 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(StoredProcedurePage.tsx, StoredProcedureTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:enums, ui-core:icons

## ui:pages/TableDetailsPageV1
테이블 상세 페이지 TableDetailsPageV1. 테이블 정보와 탭, 컬럼, 프로파일러, 리니지, 계약 등 자산 상세 화면을 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableDetailsPageV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, ui:rest, ui:components/DataQuality/DataQualityIndicator

## ui:pages/TableDetailsPageV1/FrequentlyJoinedTables
테이블 상세 화면에서 자주 함께 조인되는 테이블을 보여 주는 FrequentlyJoinedTables.component. 조인된 테이블 목록과 링크를 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FrequentlyJoinedTables.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/data, ui-core:components/base/buttons

## ui:pages/TableDetailsPageV1/PartitionedKeys
테이블의 파티션 키 목록을 보여 주는 PartitionedKeys.component. 파티션 컬럼 이름을 테이블 상세 화면에 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PartitionedKeys.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/Table, schema:entity/data, ui:components/Customization/GenericProvider, ui:components/Entity/EntityRightPanel

## ui:pages/TableDetailsPageV1/Sharding
테이블 상세 페이지의 샤딩 정보 영역. TableShardingWidget 이 테이블의 샤딩 구성을 위젯으로 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:components/base/box, ui-core:components/foundations

## ui:pages/TableDetailsPageV1/TableAliases
테이블 상세 페이지에서 테이블 별칭을 보여 주고 편집하는 TableAliases 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/common/Table, ui:utils, schema:entity/data, ui:components/Customization/GenericProvider

## ui:pages/TableDetailsPageV1/TableConstraints
테이블 상세의 제약 조건 표시. TableConstraints 가 기본키와 외래키 제약을 나열하고 ForeignKeyConstraint 가 외래키 참조를 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableConstraints.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/data, ui-core:components/base/tooltip

## ui:pages/TableDetailsPageV1/TableConstraints/TableConstraintsModal
테이블 제약 조건 편집 모달. TableConstraintsModal.component 에서 기본키, 유니크, 정렬, 외래키 제약을 편집하고 utils 의 toConstraintFormValues 가 저장값을 폼 값으로 바꾼다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableConstraintsModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:components/base/buttons, ui-core:icons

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

## ui:pages/TopicDetails
토픽(Topic) 상세 화면 TopicDetailsPage.component. 스키마, 샘플 데이터, 리니지, 설정 탭을 구성하고 수정과 팔로우를 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TopicDetailsPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:enums, ui:hooks

## ui:pages/WorksheetDetailsPage
드라이브 서비스의 워크시트(Worksheet) 상세 화면 WorksheetDetailsPage. 컬럼과 메타데이터를 탭으로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorksheetDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, ui:components/common/EmptyPlaceholder

## ui:pages/entity/tasks/TaskDetailsPage
작업 상세 페이지 TaskDetailsPage. 단일 작업의 내용과 상태, 승인 처리를 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/page-layout, ui-core:components/base/card, ui:components/AppRouter, ui:components/common/DocumentTitle
