# openmetadata-ui/src/main/resources/ui/src/hoc

고차 컴포넌트 모음. LimitWrapper(사용 한도 제한), withActivePersonaHeader, withLanguageHeader(UI 언어 헤더), withDomainFilter, withLoader, withPageLayout.

## LimitWrapper.tsx
- 이 파일을 씀 (38): ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:components/Chart/ChartDetails/ ChartDetails.component.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:components/Database/Profiler/DataObservability/TabFilters/ TabFilters.tsx; ui:components/DriveService/Directory/ DirectoryDetails.tsx; ui:components/DriveService/File/ FileDetails.tsx; ui:components/DriveService/Spreadsheet/ SpreadsheetDetails.tsx; ui:components/DriveService/Worksheet/ WorksheetDetails.tsx; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx; ui:components/Pipeline/PipelineDetails/ PipelineDetails.component.tsx; ui:components/Settings/Bot/BotListV1/ BotListV1.component.tsx; ui:components/Settings/Services/ Services.tsx; ui:components/Settings/Services/Ingestion/ AddIngestionButton.component.tsx; ui:components/Topic/TopicDetails/ TopicDetails.component.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsList.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx; ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ConnectionsPage.tsx; ui:components/observability/Alerts/ AlertsPage.tsx; ui:pages/Application/ ApplicationPage.tsx; ui:pages/ContainerPage/ ContainerPage.tsx; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/GlobalSettingPage/GlobalSettingCategory/ GlobalSettingCategoryPage.tsx; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx; ui:pages/MyDataPage/ MyDataPage.component.tsx; ui:pages/NotificationListPage/ NotificationListPage.tsx; ui:pages/ObservabilityAlertsPage/components/ ObservabilityAlertsHeader.tsx; ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx; ui:pages/StoredProcedure/ StoredProcedurePage.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:pages/UserListPage/ UserListPageV1.tsx; ui:utils/ DatabaseSchemaDropdownOptions.tsx, TableDropdownOptions.tsx, TestCaseUtils.tsx; ui:utils/Database/ DatabaseDropdownOptions.tsx
- 이 파일이 씀 (4): ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:context/LimitsProvider/ useLimitsStore.ts; ui:utils/ EntityNameUtils.ts

## withActivePersonaHeader.ts
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ AuthProvider.tsx
- 이 파일이 씀 (1): ui:hooks/ useApplicationStore.ts

## withDomainFilter.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ AuthProvider.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:enums/ search.enum.ts; ui:hooks/ useDomainStore.ts; ui:hooks/product-tour/ useProductTourStore.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts; ui:utils/ LocationUtils.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityReportBatchRequest.json

## withLanguageHeader.ts
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ AuthProvider.tsx

## withLoader.tsx
- 이 파일을 씀 (1): ui:components/Database/SampleDataTable/ SampleDataTable.component.tsx
- 이 파일이 씀 (1): ui:components/common/Loader/ Loader.tsx

## withPageLayout.tsx
- 이 파일을 씀 (26): ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/Configuration/EditLoginConfiguration/ EditLoginConfigurationPage.tsx; ui:pages/Configuration/EditUrlConfiguration/ EditUrlConfigurationPage.tsx; ui:pages/DataInsightPage/ DataInsightPage.component.tsx; ui:pages/DataQuality/ DataQualityPage.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EditEmailConfigPage/ EditEmailConfigPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx; ui:pages/ExplorePage/ ExplorePageV1.component.tsx; ui:pages/ForbiddenPage/ ForbiddenPage.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx; ui:pages/KPIPage/ AddKPIPage.tsx, EditKPIPage.tsx; ui:pages/LineageConfigPage/ LineageConfigPage.tsx; ui:pages/PoliciesPage/AddPolicyPage/ AddPolicyPage.tsx; ui:pages/RolesPage/AddRolePage/ AddRolePage.tsx; ui:pages/TagsPage/ TagsPage.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx; ui:pages/TestSuiteIngestionPage/ TestSuiteIngestionPage.tsx
- 이 파일이 씀 (1): ui:components/PageLayoutV1/ PageLayoutV1.tsx
