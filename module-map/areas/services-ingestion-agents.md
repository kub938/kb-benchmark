# 영역: services-ingestion-agents

서비스 목록 화면 ServicesPage 와 서비스 상세 화면 ServiceDetailsPage. 서비스 종류별 목록과 상세를 보여 준다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ServiceAgents
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/ServiceAgents/components, ui:components/ServiceAgents/hooks, ui:components/ServiceAgents/components/shared, ui:components/ServiceAgents/utils

## ui:components/ServiceAgents/components
(설명 없음)
- 파일 9개
- 이어진 모듈: ui:components/ServiceAgents, ui:components/ServiceAgents/hooks, ui-core:components/base/box, ui:components/ServiceAgents/utils

## ui:components/ServiceAgents/components/shared
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/ServiceAgents/components, ui:components/ServiceAgents, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/ServiceAgents/hooks
(설명 없음)
- 파일 7개
- 이어진 모듈: ui:utils, ui:components/ServiceAgents/components, ui:components/ServiceAgents, schema:entity/services/ingestionPipelines

## ui:components/ServiceAgents/utils
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/ServiceAgents/components, ui:components/ServiceAgents/hooks, ui:components/ServiceAgents, ui:utils/date-time

## ui:components/ServiceInsights
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:rest, schema:governance/workflows, ui:constants

## ui:components/ServiceInsights/AgentsStatusWidget
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ServiceInsights, ui:enums, schema:governance/workflows

## ui:components/ServiceInsights/PlatformInsightsWidget
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, ui:components/ServiceInsights, ui:constants

## ui:components/ServiceInsights/TotalDataAssetsWidget
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui-core:components/foundations, ui:components/ServiceInsights, ui:enums

## ui:components/Settings/Applications/AppDetails
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/applications, ui:components/AppRouter, ui:components/Settings/Applications/AppLogo

## ui:components/Settings/Applications/AppInstallVerifyCard
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/applications/marketplace, ui:components/Settings/Applications/AppLogo, ui:components/common/BrandImage, ui:components/common/PopOverCard

## ui:components/Settings/Applications/AppLiveIndexing
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/common/StatusBadge, schema:entity/applications, schema:type, ui:components/Settings/Applications/AppDetails

## ui:components/Settings/Applications/AppLogo
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/AppInstallVerifyCard, ui:components/Settings/Applications/ApplicationCard, ui:components/Settings/Applications/MarketPlaceAppDetails

## ui:components/Settings/Applications/AppLogsViewer
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/applications, ui:utils/date-time, ui:components/Settings/Applications/AppRunsHistory

## ui:components/Settings/Applications/AppRunsHistory
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/applications, ui:utils, ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/AppSchedule

## ui:components/Settings/Applications/AppSchedule
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/applications, ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/AppRunsHistory, ui:components/Settings/Services/AddIngestion/Steps

## ui:components/Settings/Applications/ApplicationCard
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/Settings/Applications/AppLogo, ui:components/common/RichTextEditor, ui:pages/Application, ui:pages/MarketPlacePage

## ui:components/Settings/Applications/ApplicationConfiguration
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, schema:entity/applications, schema:entity/applications/marketplace, ui:components/common/FormBuilder

## ui:components/Settings/Applications/ApplicationsProvider
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/AppRouter, schema:entity, ui:components/Settings/Applications/AppDetails, ui:components/Settings/Applications/plugins

## ui:components/Settings/Applications/MarketPlaceAppDetails
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Settings/Applications/AppDetails, ui:rest, schema:entity/applications/marketplace

## ui:components/Settings/Applications/McpApplicationConfiguration
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/AppDetails, ui:enums, ui:utils, schema:configuration

## ui:components/Settings/Applications/plugins
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Settings/Applications/ApplicationsProvider, schema:entity/applications, schema:entity/applications/marketplace

## ui:components/Settings/Services
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/RichTextEditor, ui:enums

## ui:components/Settings/Services/AddIngestion
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, schema:api/services/ingestionPipelines, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/AddIngestion/IngestionNameCard
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/input, ui:components/Settings/Services/AddIngestion

## ui:components/Settings/Services/AddIngestion/IngestionObjectFieldTemplate
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:constants, ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/divider

## ui:components/Settings/Services/AddIngestion/Steps
(설명 없음)
- 파일 5개
- 이어진 모듈: ui:utils, ui:enums, ui:components/DataQuality/AddDataQualityTest/components, ui:constants

## ui:components/Settings/Services/AddService/ServiceFlowStepper
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Settings/Services/AddIngestion, ui:pages/AddServicePage, ui:pages/EditConnectionFormPage, ui:pages/EmbeddedAddServicePage

## ui:components/Settings/Services/AddService/ServiceNameCard
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/input, ui:components/common/RichTextEditor, ui:pages/AddServicePage

## ui:components/Settings/Services/AddService/Steps
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, ui:constants, ui:enums, ui:utils

## ui:components/Settings/Services/Ingestion
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, ui:components/ServiceAgents/components, ui:enums

## ui:components/Settings/Services/Ingestion/IngestionListTable
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:enums, schema:entity/services/ingestionPipelines, ui:context/AirflowStatusProvider

## ui:components/Settings/Services/Ingestion/IngestionListTable/IngestionStatusCount
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services/ingestionPipelines, ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Settings/Services/Ingestion/IngestionListTable, ui:utils

## ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:entity/policies/accessControl, ui:components/Settings/Services/Ingestion

## ui:components/Settings/Services/Ingestion/IngestionPipelineList
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:enums, ui:utils, ui:constants, schema:entity/services/ingestionPipelines

## ui:components/Settings/Services/Ingestion/IngestionRecentRun
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/applications, schema:entity/services/ingestionPipelines, ui:components/DataQuality/TestSuite/TestSuitePipelineTab, ui:components/Modals/IngestionRunDetailsModal

## ui:components/Settings/Services/Ingestion/IngestionStepper
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/common/EntityImport, ui:pages/AppInstall

## ui:components/Settings/Services/Ingestion/IngestionWorkflowForm
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/common/FormBuilderV1/widgets, ui:components/common/FormBuilderV1/templates, ui:utils, ui:components/common/Form/JSONSchema/JSONSchemaTemplate

## ui:components/Settings/Services/Ingestion/MetadataAgentsWidget
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/services/ingestionPipelines, schema:type, ui:components/AppRouter

## ui:components/Settings/Services/ServiceConfig
(설명 없음)
- 파일 12개
- 이어진 모듈: ui:utils, ui:interface, ui:components/common/Form/JSONSchema/JSONSchemaTemplate, ui:enums

## ui:components/Settings/Services/ServiceConnectionDetails
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:entity/services, ui:utils, ui:enums, ui:interface

## ui:components/common/AirflowMessageBanner
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Settings/Services/ServiceConfig, ui:components/Settings/Services/Ingestion, ui:components/Settings/Services/Ingestion/IngestionPipelineList, ui:components/common/ErrorWithPlaceholder

## ui:components/common/FormBuilderV1
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/common/FormBuilderV1/fields, ui:components/common/FormBuilderV1/widgets, ui:components/common/FormBuilderV1/templates, ui:components/Settings/Services/ServiceConfig

## ui:components/common/FormBuilderV1/fields
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:components/common/FormBuilderV1, ui-core:components/base/input, ui-core:, ui-core:components/base/box

## ui:components/common/FormBuilderV1/templates
(설명 없음)
- 파일 6개
- 이어진 모듈: ui:components/common/FormBuilderV1, ui:components/Settings/Services/Ingestion/IngestionWorkflowForm, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/common/FormBuilderV1/widgets
(설명 없음)
- 파일 7개
- 이어진 모듈: ui:components/common/FormBuilderV1, ui:components/Settings/Services/Ingestion/IngestionWorkflowForm, ui-core:components/base/input, ui-core:

## ui:components/common/LogViewerModal
(설명 없음)
- 파일 8개
- 이어진 모듈: ui:utils, ui:hooks, ui-core:components/base/tooltip, schema:entity/services/ingestionPipelines

## ui:components/common/ServiceDocPanel
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:utils/i18next, schema:entity/services/ingestionPipelines

## ui:components/common/TestConnection
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/automations, ui:components/Settings/Services/ServiceConfig, ui:constants

## ui:components/common/TestConnection/ConnectionStepCard
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:entity/automations, schema:entity/services/connections, ui:components/Modals/IngestionRunDetailsModal, ui:hooks

## ui:components/common/TestConnection/TestConnectionModal
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/automations, schema:entity/services/connections, ui-core:components/application/modals

## ui:context/AirflowStatusProvider
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services/ingestionPipelines, ui:components/Settings/Services/Ingestion/IngestionListTable, ui:components/Settings/Services/ServiceConfig, ui:components/AppRouter

## ui:pages/AddIngestionPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:components/Settings/Services/AddIngestion, ui:components/common/TitleBreadcrumb

## ui:pages/AddServicePage
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/Settings/Services/ServiceConfig, ui:rest, ui:constants

## ui:pages/AppInstall
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/Settings/Services/AddIngestion/Steps, ui:rest

## ui:pages/Application
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:components/common/NextPrevious

## ui:pages/EditConnectionFormPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Settings/Services/ServiceConfig, ui:enums, ui:hooks

## ui:pages/EditIngestionPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:components/Settings/Services/AddIngestion, ui:components/common/TitleBreadcrumb

## ui:pages/EmbeddedAddServicePage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Settings/Services/ServiceConfig, ui:constants, ui:hooks

## ui:pages/MarketPlacePage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/NextPrevious, schema:entity/applications/marketplace

## ui:pages/ServiceDetailsPage
서비스(Service) 상세 화면 ServiceDetailsPage 와 서비스 메인 탭 ServiceMainTabContent. ServicePageData 를 사용한다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:rest, schema:entity/data, schema:entity/services

## ui:pages/ServicesPage
서비스 목록 화면 ServicesPage. 데이터베이스, 대시보드 등 서비스 종류별 목록을 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/TitleBreadcrumb, ui:enums
