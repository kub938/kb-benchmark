# 영역: services-ingestion-agents

서비스 연결과 수집(ingestion) 에이전트의 실행 상태, 실행 단계, 로그를 보여 주는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ServiceAgents
서비스 에이전트 화면의 타입 정의 AgentsPage.interface. Agent, AgentRun, RunStep, LogLine, AgentStatus, RunStatus 등을 둔다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AgentsPage.interface.ts); 새 이름: RenderRunAction
- 이어진 모듈: ui:components/ServiceAgents/components, ui:components/ServiceAgents/hooks, ui:utils, ui:components/ServiceAgents/components/shared

## ui:components/ServiceAgents/components
서비스 에이전트 화면 컴포넌트. MetadataAgentsView, AgentCard, AgentGroup, RunHistoryDrawer, RunStepRow, DeploymentSummaryCard 등을 둔다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(AgentCard.component.tsx, AgentCardSkeleton.component.tsx, AgentGroup.component.tsx, AgentOverflowMenu.component.tsx, DeploymentSummaryCard.component.tsx, MetadataAgentsView.component.tsx 외 3개); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/ServiceAgents, ui:components/ServiceAgents/hooks, ui-core:components/base/box

## ui:components/ServiceAgents/components/shared
에이전트 화면에서 공유하는 작은 컴포넌트 Metric, ProgressBar, StatusPill.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(Metric.component.tsx, StatusPill.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/ServiceAgents/components, ui:components/ServiceAgents, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/ServiceAgents/hooks
서비스 에이전트 훅. useMetadataAgents(SSE 실시간 갱신), useAgentRuns, useAgentLogs, useAgentActions, useAgentPermissions, useServiceProgressStream 을 둔다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(useAgentActions.ts, useAgentLogs.ts, useAgentPermissions.ts, useAgentRuns.ts, useMetadataAgents.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/ServiceAgents/components, ui:components/ServiceAgents, schema:entity/services/ingestionPipelines

## ui:components/ServiceAgents/utils
서비스 에이전트 유틸. agents.utils 의 권한과 ETA 계산, agentsDataMapper 의 mapPipelineToAgent, mapPipelineStatusToRun, parseLogLines 변환을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(agents.utils.ts, agentsDataMapper.ts); 새 이름: isAgentActive, isDeployRequiredToRun, shouldShowDeployInsteadOfRun, shouldShowLastRunMetric, getFinishedSuffix, RECENT_RUNS_LIMIT; 없어진 이름: getLogTaskFieldForType
- 이어진 모듈: ui-core:icons, ui:components/ServiceAgents/components, ui:components/ServiceAgents/hooks, ui:components/ServiceAgents

## ui:components/ServiceInsights
서비스 인사이트 탭 ServiceInsightsTab. 에이전트 상태, 플랫폼 인사이트, 전체 자산 위젯을 모아 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceInsightsTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:governance/workflows, ui:constants

## ui:components/ServiceInsights/AgentsStatusWidget
서비스 인사이트의 AgentsStatusWidget. 서비스에 연결된 에이전트의 실행 상태 정보(AgentsInfo)를 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AgentsStatusWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/ServiceInsights, schema:governance/workflows, ui-core:components/application/accordion

## ui:components/ServiceInsights/PlatformInsightsWidget
서비스 인사이트의 PlatformInsightsWidget. ChartData 로 플랫폼 인사이트 지표를 차트로 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(PlatformInsightsWidget.interface.ts, PlatformInsightsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui-core:icons, ui:components/ServiceInsights

## ui:components/ServiceInsights/TotalDataAssetsWidget
서비스 인사이트의 TotalDataAssetsWidget. 서비스 전체 자산 수를 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TotalDataAssetsWidget.interface.ts, TotalDataAssetsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/base/card, ui-core:components/base/skeleton

## ui:components/Settings/Applications/AppDetails
애플리케이션 상세 화면. AppDetails 가 설정, 스케줄, 최근 실행, 라이브 인덱싱 탭을 그리고 ApplicationsClassBase 가 앱 로고와 스키마를 로드한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AppDetails.component.tsx, ApplicationsClassBase.assets.ts, ApplicationsClassBase.ts); 없어진 이름: appLogoLoaders
- 이어진 모듈: ui-core:icons, ui:utils, ui:components/discovery/personal-space/Profile/tabs/applications, schema:entity/applications

## ui:components/Settings/Applications/AppInstallVerifyCard
애플리케이션 설치 확인 카드. AppInstallVerifyCard 컴포넌트가 설치 전 앱 정보를 확인하는 단계를 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppInstallVerifyCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, schema:entity/applications/marketplace, ui-core:components/application/accordion

## ui:components/Settings/Applications/AppLiveIndexing
애플리케이션의 실시간 인덱싱(Live Indexing) 상태를 보여 주는 AppLiveIndexing 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppLiveIndexing.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/StatusBadge, ui:components/common/Table, ui:utils, schema:entity/applications

## ui:components/Settings/Applications/AppLogo
애플리케이션 로고를 그리는 AppLogo 컴포넌트. 앱 카드와 상세 화면에서 쓰인다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppLogo.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, ui-core:components/base/box, ui:components/Settings/Applications/AppInstallVerifyCard, ui:components/Settings/Applications/ApplicationCard

## ui:components/Settings/Applications/AppLogsViewer
앱 실행 로그 뷰어. AppLogsViewer 가 작업 통계와 엔티티별 재색인 통계를 보여 주고 ReindexFailures 가 재색인 실패 목록을 표시한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(AppLogsViewer.component.tsx, AppLogsViewer.interface.ts, ReindexFailures.component.tsx, ReindexFailures.interface.ts); 새 이름: ReindexFailureRecord
- 이어진 모듈: ui:components/common/Table, ui:utils, schema:entity/applications, ui-core:components/base/badges

## ui:components/Settings/Applications/AppRunsHistory
애플리케이션 실행 이력 표. AppRunsHistory 컴포넌트가 AppRunRecordWithId 목록을 조회해 상태와 실행 시간을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppRunsHistory.component.tsx, AppRunsHistory.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/applications, ui:components/Settings/Applications/AppSchedule, ui:utils, ui-core:icons

## ui:components/Settings/Applications/AppSchedule
애플리케이션 스케줄 선택 컴포넌트 AppSchedule. useAppScheduleOptions 가 제공할 실행 주기 옵션을 정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppSchedule.component.tsx, AppScheduleProps.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/applications, ui:components/Settings/Applications/AppRunsHistory, ui:components/Settings/Applications/AppDetails, ui:components/discovery/personal-space/Profile/tabs/applications

## ui:components/Settings/Applications/ApplicationCard
애플리케이션 목록에서 앱 하나를 카드로 보여 주는 ApplicationCard 컴포넌트. ApplicationCardProps 로 앱 정보를 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ApplicationCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/tooltip, ui-core:components/foundations

## ui:components/Settings/Applications/ApplicationConfiguration
애플리케이션 설정 폼. ApplicationConfiguration 컴포넌트가 앱의 설정 스키마로 폼을 그리고 값을 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ApplicationConfiguration.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, schema:entity/applications, schema:entity/applications/marketplace, ui:components/common/FormBuilderV1

## ui:components/Settings/Applications/ApplicationsProvider
설치된 애플리케이션 목록을 공유하는 컨텍스트. ApplicationsProvider 가 값을 제공하고 useApplicationsProvider 훅으로 읽는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ApplicationsProvider.interface.ts, ApplicationsProvider.tsx); 없어진 이름: ApplicationsContext, useApplicationsProvider
- 이어진 모듈: ui:components/AppRouter, ui:components/discovery/personal-space/Profile/tabs/members, schema:entity, ui:components/Settings/Applications/AppDetails

## ui:components/Settings/Applications/MarketPlaceAppDetails
애플리케이션 마켓플레이스 상세 화면(MarketPlaceAppDetails). 앱 정보 탭과 스크린샷(AppScreenshots)을 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MarketPlaceAppDetails.component.tsx, MarketPlaceAppDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Settings/Applications/McpApplicationConfiguration
MCP 애플리케이션 설정 화면. McpApplicationConfiguration 이 useMcpConfiguration 으로 기본 URL 과 허용 origin 을 읽고 저장한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(McpApplicationConfiguration.tsx, useMcpConfiguration.ts); 이름은 그대로
- 이어진 모듈: schema:configuration, ui:components/Settings/Applications/AppDetails, ui:utils, schema:settings

## ui:components/Settings/Applications/plugins
애플리케이션 플러그인 인터페이스. AppPlugin 과 PluginRouteProps 가 플러그인 경로와 사이드바 항목이 붙을 위치(RoutePosition)를 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppPlugin.ts); 없어진 이름: LeftSidebarItemExample, RoutePosition, PluginRouteProps, AppPlugin
- 이어진 모듈: ui:components/AppRouter, ui:components/Settings/Applications/ApplicationsProvider, ui:components/Settings/Applications/AppDetails, ui:components/discovery/context-center

## ui:components/Settings/Services
설정의 서비스 목록 화면 Services. 서비스 카테고리별 목록을 보여 주며 NO_URL_FILTERS 상수를 쓴다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:components/common/ListView

## ui:components/Settings/Services/AddIngestion
인제스천 파이프라인 추가와 편집 화면. AddIngestion 컴포넌트가 단계별로 워크플로 설정을 받고 AddIngestionHandle 로 외부에서 제어된다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddIngestion.component.tsx, IngestionWorkflow.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:hooks, schema:api/services/ingestionPipelines

## ui:components/Settings/Services/AddIngestion/IngestionNameCard
인제스천 파이프라인 이름 입력 카드. IngestionNameCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionNameCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui:components/Settings/Services/AddIngestion

## ui:components/Settings/Services/AddIngestion/IngestionObjectFieldTemplate
인제스천 워크플로 폼의 객체 필드 레이아웃. IngestionObjectFieldTemplate 이 RJSF 객체 속성을 접이식 영역으로 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionObjectFieldTemplate.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:constants, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Settings/Services/AddIngestion/IngestionOwnersField
수집(Ingestion) 추가 단계에서 소유자를 고르는 IngestionOwnersField 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionOwnersField.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui-core:icons, schema:entity, ui-core:components/application/owner

## ui:components/Settings/Services/AddIngestion/Steps
수집 스케줄 단계. ScheduleInterval 과 ScheduleSelectionCards 가 주기를 고르고 validateCronExpression 이 크론 표현식을 검증한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ScheduleInterval.tsx, ScheduleInterval.types.ts, ScheduleInterval.utils.ts, ScheduleIntervalStep.tsx, ScheduleSelectionCards.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/DataQuality/AddDataQualityTest/components, ui:constants, ui:utils

## ui:components/Settings/Services/AddService/ServiceFlowStepper
서비스 추가 단계 진행 표시. ServiceFlowStepper 컴포넌트가 서비스 생성 흐름의 현재 단계를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceFlowStepper.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/Settings/Services/AddIngestion, ui:pages/AddServicePage, ui:pages/EditConnectionFormPage

## ui:components/Settings/Services/AddService/ServiceNameCard
서비스 이름 입력 카드. ServiceNameCard 컴포넌트가 서비스 추가 단계에서 이름을 받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceNameCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/input, ui-core:icons, ui:components/common/RichTextEditor

## ui:components/Settings/Services/AddService/Steps
서비스 추가의 서비스 유형 선택 단계. SelectServiceType 컴포넌트가 SelectServiceTypeProps 로 유형 목록에서 하나를 고르게 한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SelectServiceType.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/services, ui:constants, ui-core:components/base/select

## ui:components/Settings/Services/Ingestion
서비스의 인제스천 탭. Ingestion 컴포넌트가 파이프라인 목록을 보여 주고 AddIngestionButton 이 파이프라인 유형별 추가 버튼을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AddIngestionButton.component.tsx, AddIngestionButton.interface.ts, Ingestion.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/services/ingestionPipelines, ui:components/ServiceAgents/components

## ui:components/Settings/Services/Ingestion/IngestionListTable
인제스천 파이프라인 표. IngestionListTable 컴포넌트가 ModifiedIngestionPipeline 목록의 상태, 스케줄, 동작 열을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IngestionListTable.interface.ts, IngestionListTable.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/Table, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionListTable/IngestionStatusCount
인제스천 목록 표의 실행 상태 개수 셀(IngestionStatusCount). 상태별 배지 색(STATUS_BADGE_COLOR)으로 개수를 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IngestionStatusCount.constants.ts, IngestionStatusCount.tsx); 새 이름: STATUS_TILE_CLASS; 없어진 이름: STATUS_BADGE_COLOR
- 이어진 모듈: schema:entity/services/ingestionPipelines, ui-core:components/base/box, ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Settings/Services/Ingestion/IngestionListTable

## ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions
인제스천 파이프라인 행의 동작 버튼. PipelineActions 와 PipelineActionsDropdown 이 실행, 편집, 삭제, 배포, 중지 동작을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(PipelineActions.interface.ts, PipelineActions.tsx, PipelineActionsDropdown.interface.ts, PipelineActionsDropdown.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/services/ingestionPipelines, ui:utils, schema:entity/policies/accessControl

## ui:components/Settings/Services/Ingestion/IngestionPipelineList
인제스천 파이프라인 목록 화면. IngestionPipelineList 컴포넌트가 이름 정렬, 검색, 페이지네이션으로 파이프라인을 조회한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionPipelineList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:utils, ui:constants, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionRecentRun
인제스천 파이프라인의 최근 실행 결과를 보여 주는 IngestionRecentRuns 컴포넌트. 실행 상태 배지와 상세 정보를 표시한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionRecentRuns.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/applications, schema:entity/services/ingestionPipelines, ui-core:components/application/hover-card, ui-core:components/base/badges

## ui:components/Settings/Services/Ingestion/IngestionStepper
인제스천 추가 흐름의 단계 표시기. IngestionStepper 컴포넌트가 현재 단계를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionStepper.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/progress-steps, ui:components/common/EntityImport, ui:pages/AppInstall

## ui:components/Settings/Services/Ingestion/IngestionWorkflowForm
인제스천 워크플로 설정 폼. IngestionWorkflowForm 이 파이프라인 스키마로 폼을 그리고 ProfileSampleConfigField 가 프로파일 샘플링 설정을 입력받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IngestionWorkflowForm.tsx, ProfileSampleConfigField.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/FormBuilderV1/widgets, ui:utils, ui:components/common/FormBuilderV1/templates, ui-core:components/base/buttons

## ui:components/Settings/Services/Ingestion/MetadataAgentsWidget
서비스의 메타데이터 에이전트 목록 위젯. MetadataAgentsWidget 컴포넌트가 에이전트 파이프라인을 요약해 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetadataAgentsWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:type, ui-core:components/base/card

## ui:components/Settings/Services/ServiceAttributes
서비스 상세의 속성 카드 ServiceAttributesCard. 편집 권한이 없으면 편집 버튼을 숨긴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceAttributesCard.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/services, ui-core:, ui-core:components/base/buttons, ui-core:components/base/input

## ui:components/Settings/Services/ServiceConfig
서비스 연결 설정과 필터 설정 폼. ConnectionConfigForm 이 연결 정보를 받고 FiltersConfigForm 이 FilterCondition 으로 필터 패턴 정규식을 만든다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui-core:icons, ui:utils, ui:interface, ui:components/common/Form/JSONSchema/JSONSchemaTemplate

## ui:components/Settings/Services/ServiceConnectionDetails
서비스 연결 상세 화면. ServiceConnectionDetails 컴포넌트가 서비스의 연결 설정 값을 읽기 전용으로 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceConnectionDetails.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/services, ui:utils, ui-core:components/base/box, ui-core:components/base/card

## ui:components/Settings/Services/ServiceSectionCard
서비스 상세의 섹션 카드 ServiceSectionCard. 제목 옆 오른쪽 위에 액션 영역을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceSectionCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/Settings/Services/ServiceAttributes, ui:pages/ServiceDetailsPage

## ui:components/common/AirflowMessageBanner
Airflow 에서 온 메시지를 배너로 보여주는 AirflowMessageBanner 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AirflowMessageBanner.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Services/ServiceConfig, ui-core:components/base/box, ui-core:icons, ui:components/Settings/Services/Ingestion

## ui:components/common/FormBuilderV1
새 디자인의 스키마 기반 폼 FormBuilderV1. FormBuilderV1Props 를 받고 getFormDisplayLabel 이 폼 라벨을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(FormBuilderV1.interface.ts, FormBuilderV1.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/FormBuilderV1/fields, ui:components/common/FormBuilderV1/widgets, ui:components/common/FormBuilderV1/templates, ui:components/Settings/Services/ServiceConfig

## ui:components/common/FormBuilderV1/fields
FormBuilderV1 의 JSON 스키마 폼 필드 컴포넌트. CoreArrayField, CoreBooleanField, CoreEnumMultiSelectField(All 옵션 포함), CoreOneOfField, LayoutGridField 가 있다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(CoreArrayField.tsx, CoreBooleanField.tsx, CoreOneOfField.tsx, LayoutGridField.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/FormBuilderV1, ui-core:, ui-core:components/base/input, ui-core:components/foundations

## ui:components/common/FormBuilderV1/templates
FormBuilderV1 의 react-jsonschema-form 템플릿. CoreFieldTemplate, CoreObjectFieldTemplate, CoreArrayFieldTemplate 등이 필드와 배열, 오류 표시를 그린다.
- 파일 8개
- 이어진 모듈: ui:components/common/FormBuilderV1, ui-core:icons, ui-core:components/base/buttons, ui:components/Settings/Services/Ingestion/IngestionWorkflowForm

## ui:components/common/FormBuilderV1/widgets
FormBuilderV1 의 core UI 입력 위젯. 체크박스, 날짜(YYYY-MM-DD), 입력, 비밀번호, 라디오, 셀렉트, 텍스트 영역 위젯과 getWidgetLabel, getWidgetHint 를 제공한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(CoreCheckboxWidget.tsx, CoreDateWidget.tsx, CoreInputWidget.tsx, CorePasswordWidget.tsx, CoreRadioWidget.tsx, CoreSelectWidget.tsx 외 2개); 새 이름: getWidgetAriaProps
- 이어진 모듈: ui:components/common/FormBuilderV1, ui-core:components/base/input, ui:components/Settings/Services/Ingestion/IngestionWorkflowForm, ui-core:

## ui:components/common/LogViewerModal
인제스천 실행 로그를 모달로 보여 주는 LogViewerModal. useLogStream 이 로그를 스트리밍하고 useLogAutoFollow 가 스크롤 자동 따라가기를 처리하며 LogsViewerModalContainer 가 로그를 가져온다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(LogViewerModal.component.tsx, LogViewerModal.interface.ts, LogViewerModal.utils.tsx, LogViewerToolbarToggle.component.tsx, useLogAutoFollow.ts, useLogStream.ts); 새 이름: countPrependedLines; 없어진 이름: UseLogStreamParams, UseLogStreamResult, withLogStreamCursor, getIngestionLogStreamUrl, useLogStream
- 이어진 모듈: ui-core:icons, ui:hooks, ui-core:components/base/buttons, ui:utils

## ui:components/common/ServiceDocPanel
서비스 연결 폼의 현재 필드에 해당하는 문서를 보여 주는 ServiceDocPanel. 활성 필드의 문서 위치로 패널 스크롤을 옮긴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServiceDocPanel.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:constants, ui:utils/i18next

## ui:components/common/TestConnection
서비스 연결 테스트 컴포넌트 TestConnection. 테스트 워크플로 상태(TestStatus)를 보여주고 lazy 로딩 버전도 둔다.
- 파일 3개
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/automations, ui-core:components/base/buttons

## ui:components/common/TestConnection/ConnectionStepCard
연결 테스트의 각 단계 이름과 성공·실패 상태를 카드로 보여주는 ConnectionStepCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ConnectionStepCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/automations, schema:entity/services/connections, ui-core:components/application/accordion

## ui:components/common/TestConnection/TestConnectionModal
연결 테스트 진행 상황을 모달로 보여주는 TestConnectionModal 컴포넌트. ConnectionStepState 와 TranslateFn 타입을 쓴다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TestConnectionModal.interface.ts, TestConnectionModal.tsx); 새 이름: RenderTestConnectionFailureAction
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/automations, schema:entity/services/connections

## ui:components/integration
Connections 앱 모듈. connectionsModule 과 CONNECTIONS_ROUTES 가 /service/<분류>/<fqn> URL 을 /connections 경로로 이어 주는 라우트를 등록한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(connections.module.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/integration/ConnectionServiceDetailsPage, ui:components/AppRouter

## ui:components/integration/ConnectionServiceDetailsPage
연결 서비스 상세 페이지 ConnectionServiceDetailsPage. 데이터 자산, 에이전트, 파일·스프레드시트 탭, AutoPilot 버튼, 팔로우 버튼, 자산 개수 훅을 둔다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConnectionServiceDetailsPage.tsx, ServiceAutoPilotButton.tsx, ServiceFollowButton.tsx, useServiceDriveAssets.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, ui:enums, ui:constants

## ui:components/integration/ConnectionServiceDetailsPage/DataAssetHeaderDetailsRow
연결 서비스 상세의 데이터 자산 헤더 상세 행. DataAssetHeaderDetailsRow 가 서비스 메타 정보를 한 줄로 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataAssetHeaderDetailsRow.interface.ts, DataAssetHeaderDetailsRow.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui-core:components/foundations, schema:entity

## ui:components/integration/ConnectionsLayout
Connections 화면의 공통 레이아웃. ConnectionsLayout 이 보조 내비게이션과 본문 영역을 배치한다.
- 파일 1개
- 이어진 모듈: ui:components/integration

## ui:components/integration/ConnectionsPage
Connections 목록 페이지. 카테고리별 카드와 목록 보기, 건강 상태 및 삭제 필터, 검색, 서비스 추가 액션을 두며 useConnectionsData, useServicesOverview 가 서비스 데이터를 조회한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(ConnectionsFilterButton.tsx, ConnectionsListView.tsx, ConnectionsPage.constants.ts, ConnectionsPage.tsx, ConnectionsSecondaryNav.tsx, ServiceConnectionCard.tsx 외 2개); 없어진 이름: GRID_PAGE_SIZE_OPTIONS, LIST_PAGE_SIZE_OPTIONS
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, schema:api/services

## ui:components/integration/ServiceConnectionView
서비스 연결 설정 보기. ServiceConnectionView 가 서비스의 연결 구성을 읽기 전용으로 보여준다.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Services/ServiceConnectionDetails, ui:components/common/Loader, ui:interface, ui:rest

## ui:components/integration/hooks
Connections 화면용 훅. useSlotInset 이 슬롯 영역의 안쪽 여백을 계산한다.
- 파일 1개
- 이어진 모듈: ui:components/integration/ConnectionServiceDetailsPage, ui:components/integration/ConnectionsPage

## ui:context/AirflowStatusProvider
Airflow 연결 상태를 조회해 하위 화면에 전달하는 AirflowStatusProvider 와 useAirflowStatus 훅.
- 파일 2개
- 이어진 모듈: schema:entity/services/ingestionPipelines, ui:components/DataQuality/AddDataQualityTest/components, ui:components/Settings/Services/Ingestion/IngestionListTable, ui:components/Settings/Services/ServiceConfig

## ui:pages/AddIngestionPage
서비스에 수집(Ingestion) 파이프라인을 추가하는 AddIngestionPage 화면.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddIngestionPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/Settings/Services/AddIngestion, ui:components/common/TitleBreadcrumb

## ui:pages/AddServicePage
새 데이터 서비스를 만드는 AddServicePage. 서비스 종류 선택, 이름 검증(useServiceNameValidation), 연결 설정 단계를 진행한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddServicePage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Settings/Services/ServiceConfig, ui:hooks, ui:rest

## ui:pages/AppInstall
마켓플레이스 애플리케이션을 설치하고 설정하는 AppInstall 화면.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AppInstall.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:rest, schema:entity

## ui:pages/Application
설치된 애플리케이션의 상세, 설정, 실행 이력을 보여주는 ApplicationPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ApplicationPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:components/common/NextPrevious

## ui:pages/EditConnectionFormPage
서비스 연결 설정 수정 페이지. EditConnectionFormPage.component.tsx 가 기존 서비스의 연결 정보를 폼으로 편집하고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditConnectionFormPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Settings/Services/ServiceConfig, ui:enums, ui:hooks

## ui:pages/EditIngestionPage
수집(Ingestion) 파이프라인 수정 페이지. EditIngestionPage.component.tsx 가 기존 수집 파이프라인 설정을 불러와 편집한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EditIngestionPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/Settings/Services/AddIngestion, ui:components/common/TitleBreadcrumb

## ui:pages/EmbeddedAddServicePage
임베디드 환경의 서비스 추가 페이지. EmbeddedAddServicePage.component.tsx 가 새 서비스를 등록하는 폼을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmbeddedAddServicePage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Settings/Services/ServiceConfig, ui:hooks, ui:constants

## ui:pages/MarketPlacePage
마켓플레이스 페이지. MarketPlacePage.tsx 가 마켓플레이스 항목 목록 화면을 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MarketPlacePage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/NextPrevious, schema:entity/applications/marketplace

## ui:pages/ServiceDetailsPage
서비스 상세 페이지. ServiceDetailsPage 가 탭과 서비스 정보를 구성하고, ServiceMainTabContent 가 서비스 하위 항목(데이터베이스 등) 목록 패널을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ServiceDetailsPage.tsx, ServiceMainTabContent.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:entity/services, ui:constants

## ui:pages/ServicesPage
서비스 종류별 서비스 목록을 보여 주는 ServicesPage. 서비스를 나열하고 새 서비스 추가와 삭제 동작을 연결한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ServicesPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:components/AppRouter, ui:components/common/TitleBreadcrumb, ui:utils
