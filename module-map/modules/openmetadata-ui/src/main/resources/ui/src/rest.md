# openmetadata-ui/src/main/resources/ui/src/rest

백엔드 REST 호출 모듈 모음. 엔티티별 API(tableAPI, glossaryAPI, tagAPI 등), 검색, KPI, 인증, 계약, 알림, 페르소나 호출과 axiosClient 를 둔다.

## DataInsightAPI.interface.ts
- 이 파일을 씀 (1): ui:rest/ DataInsightAPI.ts

## DataInsightAPI.ts
- 이 파일을 씀 (16): ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightChartCard.tsx, DataInsightSummary.tsx, KPIChart.tsx, PageViewsByEntitiesChart.tsx, TopActiveUsers.tsx, TopViewEntities.tsx; ui:components/MyData/Widgets/KPIWidget/ KPIWidget.component.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.component.tsx; ui:components/ServiceInsights/ ServiceInsightsTab.tsx; ui:pages/DataInsightPage/ DataInsight.interface.ts, DataInsightProvider.tsx; ui:rest/ KpiAPI.ts; ui:utils/ DataInsightUtils.tsx, ServiceInsightsTabPureUtils.ts, ServiceInsightsTabUtils.tsx
- 이 파일이 씀 (4): ui:enums/ DataInsight.enum.ts; ui:interface/ data-insight.interface.ts; ui:rest/ DataInsightAPI.interface.ts, axiosClient.ts
- 쓰는 스키마 (1): schema:dataInsight/ dataInsightChartResult.json
- API (2): service:resources/datainsight/ DataInsightChartResource.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java

## DocStoreAPI.ts
- 이 파일을 씀 (7): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/MyData/CustomizableComponents/AddWidgetModal/ AddWidgetModal.tsx; ui:components/MyData/CustomizableComponents/CustomiseHomeModal/ CustomiseHomeModal.tsx; ui:components/platform/ai-shell/Sidebar/ useCustomizedMainNav.ts; ui:pages/CustomizablePage/ CustomizablePage.tsx; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.tsx; ui:rest/queries/ docStoreQuery.ts
- 이 파일이 씀 (2): ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (2): schema:api/docStore/ createDocument.json; schema:entity/docStore/ document.json

## KpiAPI.ts
- 이 파일을 씀 (9): ui:components/DataInsight/ KPIChart.tsx; ui:components/MyData/Widgets/KPIWidget/ KPIWidget.component.tsx; ui:pages/DataInsightPage/ DataInsightProvider.tsx, KPIList.tsx; ui:pages/KPIPage/ AddKPIPage.tsx, EditKPIPage.tsx; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts
- 이 파일이 씀 (4): ui:interface/ API.interface.ts; ui:rest/ DataInsightAPI.ts, axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (2): schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/kpi/ kpi.json
- API (1): service:resources/kpi/ KpiResource.java

## LoginAPI.ts
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ GenericAuthenticator.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts

## PersonaAPI.ts
- 이 파일을 씀 (15): ui:components/ContextCenter/PersonaAIContext/ PersonaAIContext.component.tsx; ui:components/ContextCenter/PersonaAIContext/ContextPreviewModal/ ContextPreviewModal.component.tsx; ui:components/ContextCenter/PersonaAIContext/ContextRuleEditor/ ContextRuleEditor.component.tsx; ui:components/ContextCenter/PersonaAIContext/VersionHistoryDrawer/ VersionHistoryDrawer.component.tsx; ui:components/MyData/Persona/AddEditPersona/ AddEditPersona.component.tsx; ui:components/MyData/Persona/PersonaSelectableList/ PersonaSelectableList.component.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/discovery/personal-space/Profile/components/ PersonaRow.tsx; ui:pages/ContextCenterPage/ContextCenterAIContextPage/ ContextCenterAIContextDetailPage.tsx, ContextCenterAIContextPage.tsx; ui:pages/CustomizablePage/ CustomizablePage.tsx; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.tsx; ui:pages/Persona/PersonaDetailsPage/ PersonaDetailsPage.tsx; ui:pages/Persona/PersonaListPage/ PersonaPage.tsx; ui:utils/ EntityByFqnUtils.ts
- 이 파일이 씀 (2): ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/teams/ createPersona.json; schema:entity/teams/ persona.json; schema:type/ entityHistory.json, personaContextDefinition.json
- API (1): service:resources/teams/ PersonaResource.java

## SearchIndexAPI.ts
- 이 파일을 씀 (14): ui:components/Database/SampleDataWithMessages/ SampleDataWithMessages.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ searchIndexQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ searchIndex.json; schema:type/ entityHistory.json, include.json
- API (1): service:resources/searchindex/ SearchIndexResource.java

## WebAnalyticsAPI.ts
- 이 파일을 씀 (1): ui:utils/ WebAnalyticsUtils.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (1): schema:analytics/ webAnalyticEventData.json
- API (1): service:resources/analytics/ WebAnalyticEventResource.java

## activityAPI.ts
- 이 파일을 씀 (6): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx, ActivityFeedProviderContext.interface.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useInboxActivity.ts; ui:utils/ FeedUtilsPure.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (4): schema:api/feed/ createPost.json; schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json; schema:type/ reaction.json
- API (1): service:resources/activity/ ActivityResource.java

## alertsAPI.ts
- 이 파일을 씀 (16): ui:components/Alerts/AlertDetails/AlertConfigDetails/ AlertConfigDetails.tsx; ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.tsx; ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx, NotificationAlertDetail.tsx, NotificationAlertForm.tsx, NotificationAlertsPanel.tsx, NotificationRecentEvents.tsx; ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx, AlertAiRecentEventsTab.tsx; ui:hooks/observability/alerts/ useAlertDetailsData.ts; ui:pages/AddNotificationPage/ AddNotificationPage.tsx; ui:pages/AddObservabilityPage/hooks/ useAlertResources.ts; ui:pages/NotificationListPage/ NotificationListPage.tsx; ui:pages/ObservabilityAlertsPage/hooks/ useObservabilityAlerts.ts; ui:utils/ EntityByFqnUtils.ts
- 이 파일이 씀 (2): ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (6): schema:events/ eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json, testEventSubscriptionDestination.json, typedEvent.json; schema:type/ function.json
- API (1): service:resources/events/subscription/ EventSubscriptionResource.java

## announcementsAPI.ts
- 이 파일을 씀 (21): ui:components/Announcement/ Announcement.interface.ts, AnnouncementFeedCardBody.component.tsx, AnnouncementThreadBody.component.tsx, AnnouncementThreads.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataMarketplace/AnnouncementsWidgetV2/ AnnouncementItemV2.component.tsx, AnnouncementsWidgetV2.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Modals/AnnouncementModal/ AddAnnouncementModal.tsx, EditAnnouncementModal.tsx; ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader/ CustomiseLandingPageHeader.interface.ts, CustomiseLandingPageHeader.tsx; ui:components/MyData/RightSidebar/ AnnouncementsWidget.tsx; ui:components/MyData/Widgets/AnnouncementsWidgetV1/ AnnouncementsWidgetV1.component.tsx; ui:components/MyData/Widgets/AnnouncementsWidgetV1/AnnouncementCardV1/ AnnouncementCardV1.component.tsx; ui:components/common/AnnouncementsWidget/ AnnouncementItemV3.interface.ts, AnnouncementsWidgetV3Body.interface.ts; ui:components/common/EntityPageInfos/AnnouncementCard/ AnnouncementCard.tsx; ui:components/common/EntityPageInfos/AnnouncementDrawer/ AnnouncementDrawer.tsx; ui:pages/MyDataPage/ MyDataPage.component.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- API (1): service:resources/feeds/ AnnouncementResource.java

## apiBaseUrl.ts
- 이 파일을 씀 (1): ui:rest/ axiosClient.ts
- 이 파일이 씀 (1): ui:utils/ HistoryUtils.ts

## apiCollectionsAPI.ts
- 이 파일을 씀 (13): ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/APICollectionPage/ APICollectionPage.tsx, APICollectionVersionPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ apiCollectionQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (4): ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ apiCollection.json; schema:type/ entityHistory.json, include.json
- API (1): service:resources/apis/ APICollectionResource.java

## apiEndpointsAPI.ts
- 이 파일을 씀 (16): ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:components/DataContract/ContractSchemaFormTab/ ContractScehmaFormTab.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/APIEndpointSummary/ APIEndpointSummary.tsx; ui:pages/APICollectionPage/ APICollectionPage.tsx, APICollectionVersionPage.tsx, APIEndpointsTab.tsx; ui:pages/APIEndpointPage/ APIEndpointPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:rest/queries/ apiEndpointQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntitySummaryPanelUtilsV1.tsx, EntityUtilClassBase.ts, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:entity/data/ apiEndpoint.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): service:resources/apis/ APIEndpointResource.java

## applicationAPI.ts
- 이 파일을 씀 (21): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Modals/StopScheduleRun/ StopScheduleRunModal.tsx; ui:components/ServiceInsights/ ServiceInsightsTab.interface.ts, ServiceInsightsTab.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:components/Settings/Applications/AppLiveIndexing/ AppLiveIndexing.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.component.tsx; ui:components/Settings/Services/Ingestion/ ingestion.interface.ts; ui:hooks/ useEntityLogs.ts; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/AppInstall/ AppInstall.component.tsx; ui:pages/Application/ ApplicationPage.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:utils/ AgentsStatusWidgetUtils.tsx, EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts; ui:utils/IngestionLogs/ LogsUtils.ts
- 이 파일이 씀 (4): ui:interface/ API.interface.ts; ui:interface/platform/ application.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/applications/ app.json, appRunRecord.json, createAppRequest.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json
- API (1): service:resources/apps/ AppResource.java

## applicationMarketPlaceAPI.ts
- 이 파일을 씀 (4): ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.component.tsx; ui:pages/AppInstall/ AppInstall.component.tsx; ui:pages/MarketPlacePage/ MarketPlacePage.tsx; ui:utils/ EntityByFqnUtils.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (1): schema:entity/applications/marketplace/ appMarketPlaceDefinition.json
- API (1): service:resources/apps/ AppMarketPlaceResource.java

## assetAPI.ts
- 이 파일을 씀 (16): ui:components/BlockEditor/Extensions/image/ ImageClassBase.ts; ui:components/BlockEditor/Extensions/image/UploadFile/ UploadFileTab.tsx; ui:components/ContextCenter/CreateFolderModal/ CreateFolderModal.component.tsx; ui:components/ContextCenter/DashboardFoldersCard/ DashboardFoldersCard.component.tsx; ui:components/ContextCenter/DocumentsView/ DocumentFolderView.component.tsx, DocumentsView.component.tsx; ui:components/ContextCenter/UploadDocumentModal/ UploadDocumentModal.component.tsx; ui:components/KnowledgeCenter/AttachmentWidget/ AttachmentWidget.tsx; ui:components/platform/ai-shell/Sidebar/ useContextCenterBadges.ts; ui:hooks/ useAuthenticatedFile.ts, useAuthenticatedImage.ts, useFilePreviewContent.ts; ui:pages/ContextCenterPage/ContextCenterArchivePage/ ContextCenterArchivePage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx; ui:utils/ ContextCenterPureUtils.ts
- 이 파일이 씀 (3): ui:constants/ ContextCenter.constants.ts; ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (4): schema:attachments/ asset.json; schema:entity/data/ contextFile.json, folder.json; schema:type/ bulkOperationResult.json
- API (3): service:resources/attachments/ AttachmentResource.java; service:resources/drive/ ContextFileResource.java, FolderResource.java

## auditLogAPI.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogsPanel.tsx; ui:pages/AuditLogsPage/ AuditLogsPage.tsx
- 이 파일이 씀 (2): ui:rest/ axiosClient.ts; ui:types/ auditLogs.interface.ts
- API (1): service:resources/audit/ AuditLogResource.java

## auth-API.ts
- 이 파일을 씀 (7): ui:components/Auth/AppAuthenticators/ BasicAuthAuthenticator.tsx; ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, BasicAuthProvider.tsx; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx; ui:pages/SignUp/ account-activation-confirmation.component.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (6): schema:auth/ changePasswordRequest.json, loginRequest.json, logoutRequest.json, passwordResetRequest.json, registrationRequest.json, tokenRefreshRequest.json
- API (1): service:resources/teams/ UserResource.java

## axiosClient.ts
- 이 파일을 씀 (79): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/discovery/personal-space/Profile/components/ AccessTokenRow.tsx; ui:rest/ DataInsightAPI.ts, DocStoreAPI.ts, KpiAPI.ts, LoginAPI.ts, PersonaAPI.ts, SearchIndexAPI.ts, WebAnalyticsAPI.ts, activityAPI.ts, alertsAPI.ts, announcementsAPI.ts, apiCollectionsAPI.ts, apiEndpointsAPI.ts, applicationAPI.ts, applicationMarketPlaceAPI.ts, assetAPI.ts, auditLogAPI.ts, auth-API.ts, botsAPI.ts, changeSummaryAPI.ts, chartAPI.ts, chartsAPI.ts, columnAPI.ts, contextMemoryAPI.ts, contractAPI.ts, conversationsAPI.ts, csvAPI.ts, customMetricAPI.ts, dashboardAPI.ts, dataModelsAPI.ts, dataProductAPI.ts, dataQualityDimensionAPI.ts, databaseAPI.ts, domainAPI.ts, driveAPI.ts, glossaryAPI.ts, importExportAPI.ts, incidentManagerAPI.ts, index.ts, ingestionPipelineAPI.ts, intakeFormsAPI.ts, knowledgeCenterAPI.ts, learningResourceAPI.ts, limitsAPI.ts, lineageAPI.ts, mcpConfigAPI.ts, metadataTypeAPI.ts, metricGroupsAPI.ts, metricTabsAPI.ts, metricsAPI.ts, miscAPI.ts, mlModelAPI.ts, notificationtemplateAPI.ts, observabilityAPI.ts, ontologyAPI.ts, permissionAPI.ts, pipelineAPI.ts, queryAPI.ts, rdfAPI.ts, rolesAPIV1.ts, ruleEnforcementAPI.ts, searchAPI.ts, securityConfigAPI.ts, serviceAPI.ts, settingConfigAPI.ts, storageAPI.ts, storedProceduresAPI.ts, suggestionsAPI.ts, tableAPI.ts, tagAPI.ts, taskFormSchemasAPI.ts, tasksAPI.ts, teamsAPI.ts, testAPI.ts, topicsAPI.ts, userAPI.ts, workflowAPI.ts, workflowDefinitionsAPI.ts
- 이 파일이 씀 (2): ui:rest/ apiBaseUrl.ts, etagInterceptor.ts

## botsAPI.ts
- 이 파일을 씀 (4): ui:components/Settings/Bot/BotListV1/ BotListV1.component.tsx; ui:pages/BotDetailsPage/ BotDetailsPage.tsx; ui:pages/CreateUserPage/ CreateUserPage.component.tsx; ui:utils/ EntityByFqnUtils.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/ createBot.json; schema:entity/ bot.json; schema:type/ include.json, paging.json
- API (1): service:resources/bots/ BotResource.java

## changeSummaryAPI.ts
- 이 파일을 씀 (10): ui:components/Customization/GenericProvider/ GenericProvider.interface.ts; ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.interface.ts, useTestCaseResultTab.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.utils.ts; ui:components/common/DescriptionSection/ DescriptionSection.interface.ts; ui:components/common/DescriptionSourceBadge/ DescriptionSourceBadge.interface.ts; ui:components/common/EntityDescription/ Description.interface.ts; ui:hooks/ useChangeSummary.ts; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.interface.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (1): schema:type/ changeSummaryMap.json
- API (1): service:resources/ ChangeSummaryResource.java

## chartAPI.ts
- 이 파일을 씀 (2): ui:components/Dashboard/DashboardChartTable/ DashboardChartTable.tsx; ui:utils/ DashboardDetailsUtils.tsx
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:interface/entity/ chart.interface.ts; ui:rest/ axiosClient.ts
- API (1): service:resources/charts/ ChartResource.java

## chartsAPI.ts
- 이 파일을 씀 (9): ui:components/Chart/ChartDetails/ ChartDetails.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:pages/ChartDetailsPage/ ChartDetailsPage.component.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:rest/queries/ chartQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ chart.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (1): service:resources/charts/ ChartResource.java

## columnAPI.ts
- 이 파일을 씀 (2): ui:pages/ColumnBulkOperations/ColumnGrid/ ColumnGrid.component.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/hooks/ useColumnGridListingData.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (5): schema:api/data/ bulkColumnUpdatePreview.json, bulkColumnUpdateRequest.json, columnGridResponse.json, groupedColumnsResponse.json; schema:type/ csvImportResult.json
- API (1): service:resources/columns/ ColumnResource.java

## commonAPI.ts
- 이 파일을 씀 (1): ui:components/MyData/GithubStarCard/ GithubStarCard.component.tsx

## contextMemoryAPI.ts
- 이 파일을 씀 (6): ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx, CreateMemoryModal.utils.ts; ui:components/ContextCenter/ExtractedMemoriesCard/ ExtractedMemoriesCard.component.tsx; ui:components/platform/ai-shell/Sidebar/ useContextCenterBadges.ts; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:interface/common/ paging.interface.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (2): schema:api/context/ createContextMemory.json; schema:entity/context/ contextMemory.json
- API (1): service:resources/context/ ContextMemoryResource.java

## contractAPI.ts
- 이 파일을 씀 (10): ui:components/DataAssets/AssetHealthWidget/ useAssetHealth.ts; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataContract/AddDataContract/ AddDataContract.tsx; ui:components/DataContract/ContractDetailTab/ ContractDetail.tsx; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/DataContract/ContractTab/ ContractTab.tsx; ui:components/DataContract/ODCSImportModal/ ODCSImportModal.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:utils/ EntityByFqnUtils.ts; ui:utils/Alerts/ AlertsUtil.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:interface/ API.interface.ts; ui:interface/data-contract/ contract.interface.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (4): schema:api/data/ createDataContract.json; schema:entity/data/ dataContract.json; schema:entity/datacontract/ contractValidation.json, dataContractResult.json
- API (1): service:resources/data/ DataContractResource.java

## conversationsAPI.ts
- 이 파일을 씀 (9): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/NotificationBox/ NotificationBox.component.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, useInboxActivity.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityDetailDrawer.tsx; ui:hooks/ useUnreadInboxActivity.ts; ui:utils/ FeedUtilsPure.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (5): schema:api/feed/ createConversation.json, createPost.json; schema:entity/feed/ conversation.json; schema:type/ conversationFilterType.json, reaction.json
- API (1): service:resources/feeds/ ConversationResource.java

## csvAPI.ts
- 이 파일을 씀 (5): ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/common/EntityImport/CsvJobsTray/ CsvJobsTray.component.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:utils/CSV/ CSV.utils.tsx, EntityBulkEditConfigClassBase.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- API (6): service:resources/csv/ CsvAsyncJobResource.java, CsvDocumentationResource.java; service:resources/glossary/ GlossaryResource.java; service:resources/metrics/ MetricResource.java; service:resources/teams/ TeamResource.java, UserResource.java

## customMetricAPI.ts
- 이 파일을 씀 (2): ui:components/Database/Profiler/TableProfiler/CustomMetricGraphs/ CustomMetricGraphs.component.tsx; ui:pages/AddCustomMetricPage/ AddCustomMetricPage.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json
- API (1): service:resources/databases/ TableResource.java

## dashboardAPI.ts
- 이 파일을 씀 (15): ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/DashboardDetailsPage/ DashboardDetailsPage.component.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ dashboardQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ dashboard.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (2): service:resources/dashboards/ DashboardResource.java; service:resources/datamodels/ DashboardDataModelResource.java

## dataModelsAPI.ts
- 이 파일을 씀 (14): ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.component.tsx; ui:components/Dashboard/DataModel/DataModels/ModelTab/ ModelTab.component.tsx; ui:components/DataContract/ContractSchemaFormTab/ ContractScehmaFormTab.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/ColumnSummaryList/ ColumnsSummaryList.tsx; ui:pages/DataModelPage/ DataModelPage.component.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:rest/queries/ dashboardDataModelQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntitySummaryPanelUtilsV1.tsx, EntityUtilClassBase.ts, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ dashboardDataModel.json, table.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (2): service:resources/columns/ ColumnResource.java; service:resources/datamodels/ DashboardDataModelResource.java

## dataProductAPI.ts
- 이 파일을 씀 (20): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataMarketplace/MarketplaceDataProductsWidget/ MarketplaceDataProductsWidget.component.tsx; ui:components/DataProduct/hooks/ useDataProductCreateDrawer.tsx; ui:components/DataProducts/DataProductsContainer/ DataProductsContainer.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx; ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.component.tsx; ui:components/DataProducts/InputOutputPortsTab/PortsListView/ PortsListView.component.tsx; ui:components/DataProducts/ODPSImportModal/ ODPSImportModal.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/MyData/Widgets/DataProductsWidget/ DataProductsWidget.component.tsx; ui:components/common/DataProductsSection/ DataProductsSection.tsx; ui:rest/queries/ dataProductQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, TaskEntityFetchUtils.ts; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (10): ui:constants/ constants.ts; ui:enums/ Assets.enum.ts, search.enum.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts, searchAPI.ts; ui:utils/ APIUtils.ts, StringUtils.ts, elasticsearchQueryBuilder.ts
- 쓰는 스키마 (5): schema:api/domains/ createDataProduct.json, dataProductPortsView.json; schema:entity/domains/ dataProduct.json; schema:type/ entityHistory.json, paging.json
- API (1): service:resources/domains/ DataProductResource.java

## dataQualityDashboardAPI.ts
- 이 파일을 씀 (10): ui:components/DataQuality/ChartWidgets/DataAssetsCoveragePieChartWidget/ DataAssetsCoveragePieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/EntityHealthStatusPieChartWidget/ EntityHealthStatusPieChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTimeChartWidget/ IncidentTimeChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/IncidentTypeAreaChartWidget/ IncidentTypeAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/StatusByDimensionCardWidget/ StatusByDimensionCardWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget/ TestCaseStatusAreaChartWidget.component.tsx; ui:components/DataQuality/ChartWidgets/TestCaseStatusPieChartWidget/ TestCaseStatusPieChartWidget.component.tsx; ui:components/Database/Profiler/TableProfiler/ TableProfilerProvider.tsx; ui:pages/DataQuality/ DataQualityProvider.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx
- 이 파일이 씀 (6): ui:constants/ DataQualityDimension.constants.ts; ui:enums/ DataQuality.enum.ts; ui:interface/observability/ dataQuality.interface.ts; ui:rest/ dataQualityReportBatcher.ts, testAPI.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## dataQualityDimensionAPI.ts
- 이 파일을 씀 (3): ui:components/DataQuality/TestCases/ useTestCaseFilterOptions.tsx; ui:hooks/ useDataQualityDimensions.ts; ui:pages/DataQualitySettingsPage/ DataQualitySettingsPage.tsx
- 이 파일이 씀 (2): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (3): schema:api/tests/ createDataQualityDimension.json; schema:tests/ dataQualityDimension.json; schema:type/ paging.json
- API (1): service:resources/dqtests/ DataQualityDimensionResource.java

## dataQualityReportBatcher.ts
- 이 파일을 씀 (1): ui:rest/ dataQualityDashboardAPI.ts
- 이 파일이 씀 (1): ui:rest/ testAPI.ts
- 쓰는 스키마 (2): schema:tests/ dataQualityReport.json, dataQualityReportBatchRequest.json

## databaseAPI.ts
- 이 파일을 씀 (21): ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/Database/Profiler/ProfilerSettings/ ProfilerSettings.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx; ui:pages/DatabaseSchemaVersionPage/ DatabaseSchemaVersionPage.tsx; ui:pages/DatabaseVersionPage/ DatabaseVersionPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ databaseQuery.ts, databaseSchemaQuery.ts; ui:utils/ DatabaseSchemaDropdownOptions.tsx, EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/Database/ DatabaseDropdownOptions.tsx; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (6): schema:entity/ type.json; schema:entity/data/ database.json, databaseSchema.json; schema:type/ entityHistory.json, include.json, paging.json
- API (2): service:resources/databases/ DatabaseResource.java, DatabaseSchemaResource.java

## domainAPI.ts
- 이 파일을 씀 (20): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataMarketplace/MarketplaceDomainsWidget/ MarketplaceDomainsWidget.component.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx; ui:components/Domain/DomainDetailPage/ DomainDetailPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Domain/DomainVersion/ DomainVersion.component.tsx; ui:components/DomainListing/components/ DomainTreeView.tsx; ui:components/DomainListing/hooks/ useDomainCreateDrawer.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/MyData/Widgets/DomainsWidget/ DomainsWidget.tsx; ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/discovery/personal-space/Profile/components/ DomainsRow.tsx; ui:pages/TagsPage/ TagsForm.tsx; ui:rest/queries/ domainQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (7): ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:api/ bulkAssets.json; schema:api/domains/ createDomain.json; schema:entity/domains/ domain.json; schema:type/ bulkOperationResult.json, entityHistory.json
- API (2): service:resources/domains/ DomainResource.java; service:resources/search/ SearchResource.java

## driveAPI.interface.ts
- 이 파일을 씀 (2): ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:rest/ driveAPI.ts
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts
- 쓰는 스키마 (3): schema:entity/data/ file.json; schema:type/ include.json, paging.json

## driveAPI.ts
- 이 파일을 씀 (18): ui:components/DriveService/Directory/ DirectoryDetails.tsx; ui:components/DriveService/Directory/DirectoryVersion/ DirectoryVersion.tsx; ui:components/DriveService/File/ FileDetails.tsx; ui:components/DriveService/Spreadsheet/ SpreadsheetDetails.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetVersion/ SpreadsheetVersion.tsx; ui:components/DriveService/Worksheet/ WorksheetDetails.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:pages/DirectoryDetailsPage/ DirectoryDetailsPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/FileDetailsPage/ FileDetailsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:pages/SpreadsheetDetailsPage/ SpreadsheetDetailsPage.tsx; ui:pages/WorksheetDetailsPage/ WorksheetDetailsPage.tsx; ui:utils/ EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts, driveAPI.interface.ts
- 쓰는 스키마 (7): schema:entity/data/ directory.json, file.json, spreadsheet.json, worksheet.json; schema:type/ entityHistory.json, entityReference.json, include.json

## etagInterceptor.ts
- 이 파일을 씀 (2): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:rest/ axiosClient.ts

## glossaryAPI.ts
- 이 파일을 씀 (41): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary/ GlossaryTermSummary.component.tsx; ui:components/Glossary/ GlossaryV1.component.tsx, useGlossary.store.ts; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Glossary/GlossaryTermModal/ GlossaryTermModal.component.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx, GlossaryTermTab.utils.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx, GlossaryTermRealizedAssets.component.tsx, RelatedTerms.tsx; ui:components/Glossary/GlossaryUpdateConfirmationModal/ GlossaryUpdateConfirmationModal.tsx; ui:components/Glossary/GlossaryVersion/ GlossaryVersion.component.tsx; ui:components/Modals/ChangeParentHierarchy/ ChangeParentHierarchy.component.tsx; ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyConceptAttributes.component.tsx, OntologyConceptDataAssets.tsx, OntologyConceptDraftInspector.tsx, OntologyConceptRealization.component.tsx, OntologyEntityPanel.tsx, OntologyExplorer.tsx, OntologyImportExportModal.tsx, OntologyNodeRelationsContent.tsx, OntologyVisualQueryBuilder.tsx; ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts, useOntologyTermDetails.ts; ui:components/common/GlossaryTermPicker/ useGlossaryTreeData.tsx; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphOntology.ts; ui:pages/AddGlossary/ AddGlossaryPage.component.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx; ui:rest/queries/ glossaryQuery.ts, glossaryTermQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (9): ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/ API.interface.ts; ui:interface/entity/ csv.interface.ts, vote.interface.ts; ui:interface/governance/ glossary.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (16): schema:api/ addGlossaryToAssetsRequest.json; schema:api/data/ createGlossary.json, createGlossaryTerm.json, glossaryTermRelationGraph.json, ontologyDataGraph.json, ontologySummary.json, updateTermRelation.json; schema:api/tests/ moveGlossaryTermRequest.json; schema:configuration/ glossaryTermRelationSettings.json; schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ bulkOperationResult.json, changeEvent.json, entityHistory.json, relationshipTypeUsage.json, termRelation.json
- API (4): service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java; service:resources/search/ SearchResource.java; service:resources/system/ SystemResource.java

## importExportAPI.ts
- 이 파일을 씀 (4): ui:components/Glossary/ImportOntologyModal/ ImportOntologyModal.component.tsx; ui:components/OntologyExplorer/ OntologyImportExportModal.tsx; ui:utils/ OntologyImportUtils.ts; ui:utils/EntityImport/ EntityImportUtils.ts
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- API (3): service:resources/dqtests/ TestCaseResource.java; service:resources/glossary/ GlossaryResource.java, GlossaryTermResource.java

## incidentManagerAPI.ts
- 이 파일을 씀 (16): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataAssets/AssetHealthWidget/ useAssetHealth.ts; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/TestCaseStatus/ InlineTestCaseIncidentStatus.component.tsx; ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.tsx; ui:components/IncidentManager/ useIncidentActions.ts, useIncidentFilterOptions.ts, useIncidentFilters.ts, useIncidentList.ts, useIncidentManagerListPage.ts; ui:components/discovery/personal-space/MyData/ MyData.tsx; ui:components/observability/IncidentManager/IncidentGroups/ useIncidentGroups.ts; ui:utils/DataQuality/ IncidentManagerUtils.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts, tasksAPI.ts
- 쓰는 스키마 (5): schema:api/tests/ createTestCaseResolutionStatus.json; schema:entity/data/ table.json; schema:tests/ testCaseIncidentGroup.json, testCaseResolutionStatus.json; schema:type/ bulkOperationResult.json
- API (1): service:resources/dqtests/ TestCaseResolutionStatusResource.java

## index.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts

## ingestionPipelineAPI.ts
- 이 파일을 씀 (31): ui:components/DataAssets/AssetHealthWidget/ useAssetHealth.ts; ui:components/DataQuality/AddDataQualityTest/ TestSuiteIngestion.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestCaseFormDrawer.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/DataQuality/TestSuite/TestSuitePipelineTab/ TestSuitePipelineTab.component.tsx; ui:components/Database/Profiler/TableProfiler/QualityTab/ QualityTab.component.tsx; ui:components/Modals/KillIngestionPipelineModal/ KillIngestionPipelineModal.tsx; ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx; ui:components/ServiceAgents/hooks/ useAgentActions.ts, useAgentRuns.ts, useMetadataAgents.ts; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.tsx; ui:components/Settings/Services/Ingestion/IngestionPipelineList/ IngestionPipelineList.component.tsx; ui:components/Settings/Services/Ingestion/IngestionRecentRun/ IngestionRecentRuns.component.tsx; ui:components/Settings/Services/Ingestion/MetadataAgentsWidget/ MetadataAgentsWidget.tsx; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.tsx, EmbeddedConnectionConfigForm.tsx; ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.tsx; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:hooks/ useEntityLogs.ts, useIngestionLogSource.ts; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.utils.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/TestSuiteIngestionPage/ TestSuiteIngestionPage.tsx; ui:rest/queries/ testSuiteQuery.ts; ui:utils/ EntityByFqnUtils.ts; ui:utils/IngestionLogs/ LogsUtils.ts
- 이 파일이 씀 (5): ui:enums/ common.enum.ts; ui:interface/ API.interface.ts, IngestionPipelineLogs.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (6): schema:api/services/ingestionPipelines/ createIngestionPipeline.json, runIngestionPipelineForEntity.json; schema:entity/services/ingestionPipelines/ agentType.json, ingestionPipeline.json, pipelineServiceClientResponse.json; schema:type/ paging.json
- API (1): service:resources/services/ingestionpipelines/ IngestionPipelineResource.java

## intakeFormsAPI.ts
- 이 파일을 씀 (3): ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:pages/IntakeForms/ IntakeFormsPage.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (3): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json; schema:type/ paging.json
- API (1): service:resources/governance/ IntakeFormResource.java

## knowledgeCenterAPI.ts
- 이 파일을 씀 (20): ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/ContextCenter/ContextCenterLayout/ ContextCenterLayout.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/KnowledgeCenter/KnowledgeCenterWidget/ KnowledgeCenterWidget.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/KnowledgeCenter/KnowledgePageListRightPanel/ KnowledgePageListRightPanel.tsx; ui:components/KnowledgeCenter/KnowledgePages/ KnowledgePages.tsx; ui:components/KnowledgeCenter/KnowledgePagesHierarchy/ KnowledgePagesHierarchy.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/platform/ai-shell/Sidebar/ ContextCenterSubNavSections.tsx, useContextCenterBadges.ts; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/KnowledgeCenterFilterPage/ KnowledgeCenterFilterPage.tsx; ui:pages/KnowledgePageVersionPage/ KnowledgePageVersionPage.tsx; ui:utils/ ContextCenterPureUtils.ts, EntityByFqnUtils.ts, EntityUtilClassBase.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (4): ui:interface/ API.interface.ts, knowledge-center.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ entityHistory.json
- API (1): service:resources/knowledge/ KnowledgePageResource.java

## learningResourceAPI.ts
- 이 파일을 씀 (13): ui:components/Learning/LearningDrawer/ LearningDrawer.component.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/Learning/LearningResourceCard/ LearningResourceCard.interface.ts; ui:components/Learning/ResourcePlayer/ ArticleViewer.component.tsx, ResourcePlayerModal.component.tsx, ResourcePlayerModal.interface.ts, StorylaneTour.component.tsx, VideoPlayer.component.tsx; ui:pages/LearningResourcesPage/ LearningResourceForm.component.tsx, LearningResourceForm.interface.ts, LearningResourcesPage.tsx; ui:pages/LearningResourcesPage/hooks/ useLearningResourceActions.ts, useLearningResources.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- API (1): service:resources/learning/ LearningResourceResource.java

## limitsAPI.interface.ts
- 이 파일을 씀 (1): ui:rest/ limitsAPI.ts

## limitsAPI.ts
- 이 파일을 씀 (2): ui:components/AppContainer/ AppContainer.tsx; ui:context/LimitsProvider/ useLimitsStore.ts
- 이 파일이 씀 (3): ui:interface/platform/ limits.interface.ts; ui:rest/ axiosClient.ts, limitsAPI.interface.ts
- API (1): service:resources/limits/ LimitsResource.java

## lineageAPI.ts
- 이 파일을 씀 (10): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx, LineageMap.utils.ts; ui:components/LineageTable/ LineageTable.tsx; ui:components/common/LineageSection/ LineageSection.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:utils/Lineage/handlers/ exportHandler.ts
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (6): schema:api/lineage/ addLineage.json, hydrateLineageRequest.json, hydrateLineageResponse.json, lineageScene.json, searchLineageRequest.json; schema:type/ entityLineage.json
- API (1): service:resources/lineage/ LineageResource.java

## mcpConfigAPI.ts
- 이 파일을 씀 (1): ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (1): schema:configuration/ mcpConfiguration.json
- API (1): service:resources/system/ SystemResource.java

## metadataTypeAPI.interface.ts
- 이 파일을 씀 (4): ui:hooks/ useEntityFields.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ AdvancedSearchClassBase.ts, AdvancedSearchUtils.tsx
- 쓰는 스키마 (1): schema:entity/ type.json

## metadataTypeAPI.ts
- 이 파일을 씀 (21): ui:components/ContextCenter/PersonaAIContext/ContextRuleEditor/ RuleQueryBuilderField.component.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:components/Modals/ModalWithCustomProperty/ ModalWithCustomPropertyEditor.component.tsx; ui:components/SearchSettings/EntitySeachSettings/ EntitySearchSettings.tsx; ui:components/Settings/CustomProperty/ CustomPropertyTable.interface.ts; ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeConfigSidebar.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx; ui:hooks/ useEntityFields.ts; ui:pages/CustomPropertiesPageV1/ CustomPropertiesPageV1.tsx; ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx; ui:utils/ EntityByFqnUtils.ts; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:rest/ axiosClient.ts, metadataTypeAPI.interface.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:type/ customProperty.json, paging.json
- API (1): service:resources/types/ TypeResource.java

## metricGroupsAPI.ts
- 이 파일을 씀 (1): ui:hooks/ useMetricHierarchy.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:api/data/ createMetricGroup.json; schema:entity/ type.json; schema:entity/data/ metric.json, metricGroup.json; schema:type/ bulkOperationResult.json
- API (1): service:resources/metrics/ MetricGroupResource.java

## metricTabsAPI.ts
- 이 파일을 씀 (4): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:hooks/ useMetricLinkedAssets.ts, useMetricObservability.ts
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/data/ metricObservability.json; schema:entity/ type.json; schema:type/ bulkOperationResult.json, entityLineage.json
- API (2): service:resources/lineage/ LineageResource.java; service:resources/metrics/ MetricResource.java

## metricsAPI.ts
- 이 파일을 씀 (21): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/Metric/AddMetric/ useMetricCreateDrawer.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:components/Metric/MetricHierarchyCard/ useMetricHierarchyCard.ts; ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts; ui:components/common/CustomUnitSelect/ CustomUnitSelect.tsx; ui:hooks/ useMetricHierarchy.ts; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/MetricsPage/MetricDetailsPage/ MetricDetailsPage.tsx; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx; ui:rest/queries/ metricQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx, MetricBulkEditListing.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (9): schema:api/data/ createMetric.json, metricHierarchyContext.json, metricHierarchyItem.json, metricObservability.json; schema:entity/ type.json; schema:entity/data/ metric.json; schema:type/ bulkOperationResult.json, entityHistory.json, include.json
- API (1): service:resources/metrics/ MetricResource.java

## miscAPI.ts
- 이 파일을 씀 (27): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/BlockEditor/Extensions/mention/ mentionSuggestions.ts; ui:components/Classifications/ClassificationDetails/ useTagUsageCounts.ts; ui:components/DataMarketplace/MarketplaceDataProductsWidget/ MarketplaceDataProductsWidget.component.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ InlineTestCaseIncidentStatus.component.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/Explore/ExploreTree/ ExploreTree.tsx; ui:components/IncidentManager/ useIncidentFilterOptions.ts; ui:components/MyData/Widgets/DataAssetsWidget/ DataAssetsWidget.component.tsx; ui:components/MyData/Widgets/DataProductsWidget/ DataProductsWidget.component.tsx; ui:components/NavBar/ NavBar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ conditionBuilderValueFetchers.ts; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:components/common/ServiceDocPanel/ ServiceDocPanel.tsx; ui:components/common/atoms/actions/ useDelete.tsx; ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskAssigneeSelect.tsx; ui:context/AsyncDeleteProvider/ AsyncDeleteProvider.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx; ui:pages/OmHealth/ OmHealthPage.tsx; ui:utils/ AdvancedSearchClassBase.ts, EntityLineagePureUtils.ts, ExploreUtils.tsx, TaskAssigneeUtils.ts; ui:utils/DataQuality/ FormFieldDocs.ts; ui:utils/DeleteWidget/ DeleteWidgetUtils.ts
- 이 파일이 씀 (9): ui:constants/ char.constants.ts, constants.ts; ui:enums/ search.enum.ts; ui:interface/ lineage.interface.ts, search.interface.ts; ui:interface/discovery/ explore.interface.ts; ui:interface/entity/ asyncDelete.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:search/ aggregationRequest.json; schema:system/ validationResponse.json; schema:type/ paging.json
- API (5): service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java; service:resources/system/ ConfigResource.java, SystemResource.java; service:resources/version/ VersionResource.java

## mlModelAPI.ts
- 이 파일을 씀 (14): ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/MlModelPage/ MlModelPage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ mlModelQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ mlmodel.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (1): service:resources/mlmodels/ MlModelResource.java

## notificationtemplateAPI.ts
- 이 파일을 씀 (6): ui:components/Alerts/AlertDetails/AlertConfigDetails/ AlertConfigDetails.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx, NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertAiNotificationSection.component.tsx; ui:pages/AddNotificationPage/ AddNotificationPage.tsx; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertTemplates.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:api/events/ createNotificationTemplate.json, notificationTemplateRenderResponse.json, notificationTemplateSendRequest.json; schema:entity/events/ notificationTemplate.json; schema:type/ paging.json
- API (1): service:resources/events/ NotificationTemplateResource.java

## observabilityAPI.ts
- 이 파일을 씀 (10): ui:components/Alerts/AlertDetails/AlertConfigDetails/ AlertConfigDetails.tsx; ui:components/Alerts/AlertDetails/AlertDiagnosticInfo/ AlertDiagnosticInfoTab.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx, NotificationDiagnosticInfo.tsx; ui:components/observability/Alerts/ AlertAiDiagnosticTab.tsx, AlertDetailsPage.tsx, AlertsPage.tsx; ui:hooks/observability/alerts/ useAlertDetailsData.ts; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts, useAlertResources.ts
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:events/ eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json, eventsRecord.json; schema:type/ function.json
- API (1): service:resources/events/subscription/ EventSubscriptionResource.java

## ontologyAPI.ts
- 이 파일을 씀 (20): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx; ui:components/OntologyExplorer/ OntologyAiDomainPanel.tsx, OntologyAiMappingPanel.tsx, OntologyAiQueryPanel.tsx, OntologyAiRelationshipPanel.tsx, OntologyAxiomPanel.tsx, OntologyBulkAuthoring.tsx, OntologyDeleteImpactPanel.tsx, OntologyInferenceExplanationPanel.tsx, OntologyIriPreviewPanel.tsx, OntologyLibrary.tsx, OntologyPatternPanel.tsx, OntologyStructurePanel.tsx, OntologySubsetPanel.tsx, OntologyVisualQueryBuilder.tsx, RelationshipTypePicker.component.tsx; ui:components/OntologyExplorer/hooks/ useOntologyBulkJobs.ts, useOntologyEditLease.ts, useOntologyExplorer.ts; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (50): schema:api/configuration/rdf/ inferenceMaterializationResult.json, inferenceRuleList.json, inferenceRuleStatus.json; schema:api/data/ acquireOntologyEditLock.json, applyOntologyChangeSet.json, buildOntologySubset.json, createOntologyAxiom.json, createOntologyChangeSet.json, createRelationshipType.json, deleteOntologyResource.json, installOntologyPack.json, instantiateOntologyPattern.json, mergeOntologyStructure.json, ontologyBulkJob.json, ontologyBulkJobList.json, ontologyBulkRequest.json, ontologyBulkResultArtifact.json, ontologyBulkSubmission.json, ontologyBulkTemplate.json, ontologyChangeSetCommand.json, ontologyDeleteResult.json, ontologyDomainDraftRequest.json, ontologyDomainDraftResult.json, ontologyImpactReport.json, ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json, ontologyIriPreview.json, ontologyIriPreviewRequest.json, ontologyMappingSuggestionList.json, ontologyMappingSuggestionRequest.json, ontologyNaturalLanguageQueryRequest.json, ontologyNaturalLanguageQueryResult.json, ontologyPackInstallResult.json, ontologyPackList.json, ontologyPackManifest.json, ontologyPatternInstantiationResult.json, ontologyPatternList.json, ontologyProfileReport.json, ontologyRelationshipSuggestionList.json, ontologyRelationshipSuggestionRequest.json, ontologyStructuralDiff.json, ontologyStructuralDiffRequest.json, ontologyStructuralMergeResult.json, ontologySubsetResult.json, rdfEntityDiff.json, updateOntologyChangeSet.json; schema:entity/data/ ontologyAxiom.json, ontologyChangeSet.json, relationshipType.json; schema:type/ ontologyEditLock.json
- API (14): service:resources/ontology/ OntologyAiResource.java, OntologyAxiomResource.java, OntologyBulkResource.java, OntologyChangeSetResource.java, OntologyEditLockResource.java, OntologyImpactResource.java, OntologyModelingResource.java, OntologyPackResource.java, OntologyPatternResource.java, OntologyReasoningResource.java, OntologyStructureResource.java, OntologySubsetResource.java, RelationshipTypeResource.java; service:resources/rdf/ RdfResource.java

## permissionAPI.ts
- 이 파일을 씀 (15): ui:components/Settings/Users/AdminPermissionDebugger/ AdminPermissionDebugger.component.tsx; ui:components/Settings/Users/UsersProfile/UserPermissions/ UserPermissions.component.tsx; ui:components/discovery/personal-space/InboxPage/ useFeedDeleteAccess.ts; ui:components/discovery/personal-space/Profile/tabs/ PermissionsTab.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlDebuggerPanel.tsx, AccessControlUserPermissions.tsx; ui:components/discovery/personal-space/Profile/tabs/permissions/ DirectRolesSection.tsx, InheritedPermissionsSection.tsx, PermissionRuleRow.tsx, PolicyAccordion.tsx, RoleCard.tsx, TeamPermissionsSection.tsx; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/useEntityPermissions/ useBulkEntityPermissions.ts, useEntityPermissions.ts
- 이 파일이 씀 (3): ui:enums/ permissions.enum.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ paging.json
- API (1): service:resources/permissions/ PermissionsResource.java

## pipelineAPI.ts
- 이 파일을 씀 (15): ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Pipeline/Execution/ Execution.component.tsx; ui:components/Pipeline/PipelineDetails/ PipelineDetails.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/PipelineDetails/ PipelineDetailsPage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ pipelineQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (7): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts, testAPI.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ pipeline.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (1): service:resources/pipelines/ PipelineResource.java

## queryAPI.ts
- 이 파일을 씀 (9): ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal/ AddSqlQueryFormModal.component.tsx; ui:components/Database/TableQueries/ TableQueries.tsx; ui:components/Database/TableQueries/QueryCardExtraOption/ QueryCardExtraOption.component.tsx; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/QueryPage/ QueryPage.component.tsx; ui:rest/queries/ tableQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts
- 이 파일이 씀 (4): ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (2): schema:api/data/ createQuery.json; schema:entity/data/ query.json
- API (1): service:resources/query/ QueryResource.java

## rdfAPI.interface.ts
- 이 파일을 씀 (6): ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx; ui:constants/discovery/ knowledge-graph.constants.ts; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphData.ts; ui:interface/discovery/ knowledge-graph.interface.ts; ui:rest/ rdfAPI.ts
- 이 파일이 씀 (1): ui:types/ knowledgeGraph.types.ts

## rdfAPI.ts
- 이 파일을 씀 (14): ui:components/OntologyExplorer/ OntologyImportExportModal.tsx, OntologyInferenceExplanationPanel.tsx, OntologyQueryResults.tsx, OntologyStudioQueryConsole.tsx, OntologyVisualQueryBuilder.tsx; ui:components/OntologyExplorer/hooks/ useOntologyAiCapability.ts, useOntologyExplorer.ts; ui:components/OntologyExplorer/utils/ ontologyExportMerge.ts; ui:components/Settings/Applications/AppLogsViewer/ ReindexFailures.component.tsx; ui:components/SparqlQueryConsole/ SparqlQueryConsole.component.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx; ui:hooks/ useSparqlQueryLibrary.ts; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphData.ts; ui:pages/SparqlPlayground/ SparqlPlayground.interface.ts
- 이 파일이 씀 (2): ui:rest/ axiosClient.ts, rdfAPI.interface.ts
- 쓰는 스키마 (7): schema:api/rdf/ rdfReindexFailuresResponse.json, rdfStatus.json, savedSparqlQueries.json, sparqlQuery.json, sparqlResponse.json; schema:configuration/ sparqlQuerySettings.json; schema:settings/ settings.json
- API (4): service:resources/glossary/ GlossaryResource.java; service:resources/rdf/ RdfReindexResource.java, RdfResource.java; service:resources/system/ SystemResource.java

## rolesAPIV1.ts
- 이 파일을 씀 (26): ui:components/Settings/Bot/BotDetails/ BotDetails.component.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/Settings/Users/UsersProfile/UserProfileRoles/ UserProfileRoles.component.tsx; ui:components/SettingsSso/SSOConfigurationForm/ SsoRolesSelectField.tsx; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/LdapRoleMappingWidget/ LdapRoleMappingWidget.tsx; ui:components/discovery/personal-space/Profile/components/ RolesRow.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAddPolicyForm.tsx, AccessControlAddRoleForm.tsx, AccessControlPoliciesPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx, AccessControlRolesPanel.tsx, AccessControlRuleForm.tsx; ui:pages/PoliciesPage/AddPolicyPage/ AddPolicyPage.tsx; ui:pages/PoliciesPage/PoliciesDetailPage/ AddRulePage.tsx, EditRulePage.tsx, PoliciesDetailPage.tsx; ui:pages/PoliciesPage/PoliciesListPage/ PoliciesListPage.tsx; ui:pages/PoliciesPage/RuleForm/ RuleForm.tsx; ui:pages/RolesPage/AddAttributeModal/ AddAttributeModal.tsx; ui:pages/RolesPage/AddRolePage/ AddRolePage.tsx; ui:pages/RolesPage/RolesDetailPage/ RolesDetailPage.tsx; ui:pages/RolesPage/RolesListPage/ RolesListPage.tsx; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts
- 이 파일이 씀 (2): ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (7): schema:api/policies/ createPolicy.json; schema:api/teams/ createRole.json; schema:entity/policies/ policy.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ role.json; schema:type/ function.json, paging.json
- API (2): service:resources/policies/ PolicyResource.java; service:resources/teams/ RoleResource.java

## ruleEnforcementAPI.ts
- 이 파일을 씀 (1): ui:context/RuleEnforcementProvider/ RuleEnforcementProvider.tsx
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts; ui:interface/platform/ ruleEnforcement.interface.ts; ui:rest/ axiosClient.ts
- API (1): service:resources/system/ SystemResource.java

## searchAPI.ts
- 이 파일을 씀 (90): ui:components/Alerts/FQNListSelect/ FQNListSelect.component.tsx; ui:components/AppBar/ Suggestions.tsx; ui:components/AuditLog/ AuditLogFilters.component.tsx; ui:components/BlockEditor/Extensions/hashtag/ hashtagSuggestion.ts; ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx; ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.tsx; ui:components/DataAssets/DataAssetSelectList/ useAsyncDataAssetOptions.ts; ui:components/DataMarketplace/MarketplaceDomainsWidget/ MarketplaceDomainsWidget.component.tsx; ui:components/DataMarketplace/MarketplaceSearchBar/ MarketplaceSearchBar.component.tsx; ui:components/DataProducts/DataProductDomainWidget/ DataProductDomainWidget.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ ParameterForm.tsx, TableDiffFields.tsx, TestCaseFormBody.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx; ui:components/DataQuality/DataQualityDashboard/ useDataQualityDashboardFilters.ts; ui:components/DataQuality/TestCases/ useTestCaseFilterOptions.tsx; ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/Database/TableQueries/ TableQueries.tsx; ui:components/Database/TableQueries/QueryUsedByOtherTable/ QueryUsedByOtherTable.component.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx, AddDomainFormExtensionFields.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Domain/DomainTabs/DataProductsTab/ DataProductsTab.component.tsx; ui:components/DriveService/File/FilesTable/ FilesTable.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetsTable/ SpreadsheetsTable.tsx; ui:components/Entity/EntityLineage/ NodeSuggestions.component.tsx; ui:components/Entity/EntityLineage/AppPipelineModel/ AddPipeLineModal.tsx; ui:components/Explore/EntitySummaryPanel/TagsSummary/ TagsSummary.component.tsx; ui:components/Explore/ExploreTree/ ExploreTree.tsx; ui:components/ExploreV1/ ExploreV1.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/IncidentManager/ useIncidentFilterOptions.ts; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/Metric/AddMetric/ AddMetricForm.tsx; ui:components/Metric/RelatedMetrics/ RelatedMetricsForm.tsx; ui:components/MyData/MyDataWidget/ MyDataWidget.component.tsx; ui:components/MyData/RightSidebar/ FollowingWidget.tsx; ui:components/MyData/Widgets/CuratedAssetsWidget/ CuratedAssetsWidget.tsx; ui:components/MyData/Widgets/DomainsWidget/ DomainsWidget.tsx; ui:components/OntologyExplorer/ OntologyConceptRealization.component.tsx; ui:components/SearchSettings/SearchPreview/ SearchPreview.tsx; ui:components/ServiceInsights/ ServiceInsightsTab.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLogsViewer/ ReindexFailures.component.tsx; ui:components/Settings/Bot/BotListV1/ BotListV1.component.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.component.tsx; ui:components/Settings/Users/AdminPermissionDebugger/ AdminPermissionDebugger.component.tsx; ui:components/common/QueryCount/ QueryCount.component.tsx; ui:components/common/UserSelectableList/ UserSelectableList.component.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/common/atoms/data/ useDataFetching.tsx; ui:components/discovery/explore/ExploreHeader/ ExploreSearchCard.tsx; ui:components/discovery/personal-space/MyData/ MyData.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogFilters.tsx, AccessControlDebuggerPanel.tsx; ui:components/observability/Alerts/ AlertAiFormFieldsSearchUtils.ts; ui:hooks/ useSearchStore.ts; ui:pages/APICollectionPage/ APIEndpointsTab.tsx; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx; ui:pages/DataInsightPage/ DataInsightProvider.tsx; ui:pages/DatabaseSchemaPage/ SchemaTablesTab.tsx; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx; ui:pages/OnlineUsersPage/ OnlineUsersPage.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx, ServiceMainTabContent.tsx; ui:pages/StoredProcedure/ StoredProcedureTab.tsx; ui:pages/TableDetailsPageV1/TableConstraints/TableConstraintsModal/ TableConstraintsModal.component.tsx; ui:pages/TagPage/ TagPage.tsx; ui:pages/TagsPage/ TagsForm.tsx; ui:pages/TeamsPage/ TeamsPage.tsx; ui:pages/UserListPage/ UserListPageV1.tsx; ui:rest/ dataProductAPI.ts, serviceAPI.ts; ui:utils/ CuratedAssetsUtils.tsx, ExploreUtils.tsx, FeedUtils.tsx, JSONLogicSearchClassBase.ts, TagClassBase.ts, TagsUtils.tsx; ui:utils/Alerts/ AlertsUtil.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx; ui:utils/Query/ QueryUtils.ts; ui:utils/queryBuilder/ count.ts
- 이 파일이 씀 (5): ui:enums/ search.enum.ts; ui:interface/ search.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ APIUtils.ts, StringUtils.ts
- 쓰는 스키마 (1): schema:api/search/ previewSearchRequest.json
- API (3): service:resources/search/ SearchReindexResource.java, SearchResource.java; service:resources/system/ SystemResource.java

## securityConfigAPI.ts
- 이 파일을 씀 (5): ui:components/SettingsSso/ SettingsSso.tsx; ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.interface.ts, SSOConfigurationForm.tsx; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts, useSsoTestLogin.ts
- 이 파일이 씀 (2): ui:constants/ SSO.constant.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (2): schema:system/ securityValidationResponse.json, testLoginResult.json
- API (1): service:resources/system/ SystemResource.java

## serviceAPI.ts
- 이 파일을 씀 (19): ui:components/Settings/Services/ Services.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:components/integration/ConnectionsPage/ useServicesOverview.ts; ui:components/integration/ServiceConnectionView/ ServiceConnectionView.tsx; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx, useServiceNameValidation.ts; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:utils/ DatabaseServiceUtils.tsx, EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceUtils.tsx; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (9): ui:constants/ char.constants.ts, constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/ API.interface.ts, service.interface.ts; ui:rest/ axiosClient.ts, searchAPI.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/services/ servicesOverview.json; schema:entity/ type.json; schema:type/ entityHistory.json, include.json
- API (2): service:resources/services/ ServicesOverviewResource.java; service:resources/services/database/ DatabaseServiceResource.java

## settingConfigAPI.ts
- 이 파일을 씀 (18): ui:/ AppRoot.tsx; ui:components/AppContainer/ AppContainer.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/DataAssetRules/ DataAssetRules.component.tsx; ui:components/SearchSettings/EntitySeachSettings/ EntitySearchSettings.tsx; ui:components/Settings/Bot/BotDetails/ AuthMechanismForm.tsx; ui:components/Settings/Email/TestEmail/ TestEmail.component.tsx; ui:pages/AppearanceConfigSettingsPage/ AppearanceConfigSettingsPage.tsx; ui:pages/Configuration/EditLoginConfiguration/ EditLoginConfigurationPage.tsx; ui:pages/Configuration/EditUrlConfiguration/ EditUrlConfigurationPage.tsx; ui:pages/Configuration/LoginConfigurationDetails/ LoginConfigurationPage.tsx; ui:pages/Configuration/UrlConfiguration/ UrlConfigurationPage.tsx; ui:pages/EditEmailConfigPage/ EditEmailConfigPage.component.tsx; ui:pages/EmailConfigSettingsPage/ EmailConfigSettingsPage.component.tsx; ui:pages/LineageConfigPage/ LineageConfigPage.tsx; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationPage.tsx; ui:pages/SearchSettingsPage/ SearchSettingsPage.tsx; ui:pages/Settings/DefaultAppModePage/ DefaultAppModePage.tsx
- 이 파일이 씀 (2): ui:constants/ constants.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (7): schema:api/configuration/ appConfiguration.json; schema:configuration/ glossaryTermRelationSettings.json, lineageSettings.json, loginConfiguration.json, searchSettings.json, uiThemePreference.json; schema:settings/ settings.json
- API (1): service:resources/system/ SystemResource.java

## storageAPI.ts
- 이 파일을 씀 (17): ui:components/Container/ContainerChildren/ ContainerChildren.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Database/SampleDataTable/ SampleDataTable.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/ContainerPage/ ContainerPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:rest/queries/ containerQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntitySummaryPanelUtilsV1.tsx, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ container.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (1): service:resources/storages/ ContainerResource.java

## storedProceduresAPI.ts
- 이 파일을 씀 (11): ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/StoredProcedure/ StoredProcedurePage.tsx, StoredProcedureTab.tsx; ui:rest/queries/ storedProcedureQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:entity/data/ storedProcedure.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): service:resources/databases/ StoredProcedureResource.java

## suggestionsAPI.ts
- 이 파일을 씀 (1): ui:components/Suggestions/SuggestionsProvider/ SuggestionsProvider.tsx
- 이 파일이 씀 (6): ui:enums/ Suggestion.enum.ts; ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts, tasksAPI.ts; ui:types/ taskSuggestion.ts; ui:utils/ EntityLink.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json
- API (1): service:resources/tasks/ TaskResource.java

## tableAPI.ts
- 이 파일을 씀 (35): ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataContract/ContractSchemaFormTab/ ContractScehmaFormTab.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx; ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal/ AddSqlQueryFormModal.component.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Database/Profiler/TableProfiler/ SingleColumnProfile.tsx, TableProfilerProvider.tsx; ui:components/Database/Profiler/TableProfiler/ColumnProfileTable/ ColumnProfileTable.tsx; ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal/ ProfilerSettingsModal.tsx; ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx; ui:components/Database/SampleDataTable/ SampleDataTable.component.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/ColumnSummaryList/ ColumnsSummaryList.tsx; ui:components/common/EntityTitleSection/ EntityTitleSection.tsx; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphColumns.ts; ui:hooks/observability/data-quality/ useThresholdProfilerConfig.ts; ui:pages/AddCustomMetricPage/ AddCustomMetricPage.tsx; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx, SchemaTablesTab.tsx; ui:pages/DatabaseSchemaVersionPage/ DatabaseSchemaVersionPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/QueryPage/ QueryPage.component.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:rest/queries/ tableQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntitySummaryPanelUtilsV1.tsx, EntityUtilClassBase.ts, TableDropdownOptions.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (6): schema:api/data/ createTableProfile.json; schema:entity/data/ table.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (2): service:resources/columns/ ColumnResource.java; service:resources/databases/ TableResource.java

## tagAPI.ts
- 이 파일을 씀 (23): ui:components/Certification/ Certification.component.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataQuality/TestCases/ useTestCaseFilterOptions.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/KnowledgeCenter/KnowledgePageListRightPanel/ KnowledgePageListRightPanel.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ SetActionForm.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ conditionBuilderValueFetchers.ts; ui:components/common/TierCard/ TierCard.tsx; ui:components/platform/ai-shell/Sidebar/ ContextCenterSubNavSections.tsx; ui:pages/ClassificationVersionPage/ ClassificationVersionPage.tsx; ui:pages/DataInsightPage/ DataInsightProvider.tsx; ui:pages/TagPage/ TagPage.tsx; ui:pages/TagsPage/ TagsPage.tsx; ui:rest/queries/ tagQuery.ts; ui:utils/ AdvancedSearchUtils.tsx, EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, JSONLogicSearchClassBase.ts, TagsUtils.tsx; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (6): schema:api/ addTagToAssetsRequest.json; schema:api/classification/ createClassification.json, createTag.json; schema:entity/classification/ classification.json, tag.json; schema:type/ entityHistory.json
- API (2): service:resources/tags/ ClassificationResource.java, TagResource.java

## taskFormSchemasAPI.ts
- 이 파일을 씀 (13): ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/discovery/personal-space/InboxPage/ taskResolve.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:pages/TaskFormSettingsPage/ TaskFormSettingsPage.tsx; ui:pages/TaskFormSettingsPage/components/ TaskFormBuilderSection.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx; ui:pages/TasksPage/shared/ TaskPayloadSchemaFields.tsx; ui:utils/ TaskFormDesignerUtils.ts, TaskFormSchemaRegistry.ts, TaskFormSchemaUtils.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (1): schema:type/ include.json
- API (1): service:resources/feeds/ TaskFormSchemaResource.java

## tasksAPI.ts
- 이 파일을 씀 (47): ui:components/ActivityFeed/ActivityFeedList/ TaskListV1.component.tsx; ui:components/ActivityFeed/ActivityFeedPanel/ TaskPanelHeader.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx, ActivityFeedProviderContext.interface.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseStatus/ InlineTestCaseIncidentStatus.component.tsx; ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx; ui:components/Database/Profiler/TestSummary/ TestSummaryGraph.tsx; ui:components/Entity/Task/TaskTab/ TaskTab.interface.ts, TaskTabNew.component.tsx; ui:components/Entity/Task/TaskTabIncidentManagerHeader/ TasktabIncidentManagerHeaderNewFromTask.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:components/NotificationBox/ NotificationBox.component.tsx, NotificationFeedCard.interface.tsx; ui:components/discovery/personal-space/InboxIconButton/ InboxIconButton.tsx; ui:components/discovery/personal-space/InboxPage/ taskList.utils.ts, taskResolve.utils.ts, useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ TasksTab.tsx; ui:constants/ Task.constant.ts; ui:hooks/ useEntityApprovalTask.ts; ui:pages/TaskFormSettingsPage/ TaskFormSettingsPage.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx; ui:pages/TasksPage/shared/ DescriptionTaskFromTask.tsx, FeedbackApprovalTask.tsx, TagsTaskFromTask.tsx, TaskPayloadSchemaFields.tsx; ui:rest/ incidentManagerAPI.ts, suggestionsAPI.ts; ui:utils/ FeedUtilsPure.ts, ObservabilityRouterClassBase.ts, TaskActionUtils.ts, TaskFormSchemaRegistry.ts, TaskFormSchemaUtils.ts, TaskNavigationUtils.ts, TaskPayloadUtils.ts, TaskUtils.ts; ui:utils/DataQuality/ IncidentManagerUtils.ts
- 이 파일이 씀 (1): ui:rest/ axiosClient.ts
- 쓰는 스키마 (6): schema:api/tasks/ createTask.json, resolveTask.json, taskCount.json; schema:entity/tasks/ task.json; schema:type/ genericTaskPayload.json, include.json
- API (1): service:resources/tasks/ TaskResource.java

## teamsAPI.ts
- 이 파일을 씀 (19): ui:components/DataInsight/ DataInsightSummary.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx, TeamHierarchy.tsx; ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.component.tsx; ui:components/Settings/Team/TeamsSelectable/ TeamsSelectable.tsx, TeamsSelectableNew.tsx; ui:components/discovery/personal-space/Profile/components/ TeamsRow.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx; ui:hooks/popover/ useEntityPopoverData.ts; ui:pages/PoliciesPage/PoliciesDetailPage/ PoliciesDetailPage.tsx; ui:pages/RolesPage/RolesDetailPage/ RolesDetailPage.tsx; ui:pages/TeamsPage/ AddTeamForm.tsx, TeamsPage.tsx; ui:pages/TeamsPage/ImportTeamsPage/ ImportTeamsPage.tsx; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (4): ui:interface/ API.interface.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/teams/ createTeam.json; schema:entity/data/ table.json; schema:entity/teams/ team.json, teamHierarchy.json
- API (2): service:resources/teams/ TeamResource.java, UserResource.java

## testAPI.ts
- 이 파일을 씀 (48): ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataAssets/AssetHealthWidget/ useAssetHealth.ts; ui:components/DataContract/ContractQualityCard/ ContractQualityCard.component.tsx; ui:components/DataContract/ContractQualityFormTab/ ContractQualityFormTab.tsx; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/AddDataQualityTest/components/ AddTestSuitePipeline.tsx, TestCaseFormBody.tsx, TestCaseFormDrawer.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx, AddTestCaseList.interface.ts; ui:components/DataQuality/AddToBundleSuiteModal/ AddToBundleSuiteModal.component.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/DataQuality/IncidentManager/DimensionalityTab/ DimensionalityTab.tsx; ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData/ FailedTestCaseSampleData.component.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ useTestCaseResultTab.tsx; ui:components/DataQuality/TestCases/ useTestCaseList.ts; ui:components/DataQuality/TestSuite/TestSuiteList/ useTestSuitesData.ts; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Database/Profiler/DataObservability/ DataObservabilityTab.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:components/Database/Profiler/TableProfiler/ TableProfiler.interface.ts, TableProfilerProvider.tsx; ui:components/Database/Profiler/TableProfiler/QualityTab/ QualityTab.component.tsx; ui:components/Database/Profiler/TestSummary/ TestSummary.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Entity/EntityLineage/ LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.component.tsx; ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx; ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionData.ts, useTestDefinitionModals.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.constants.ts, TestSuiteDetailsPage.interface.ts, TestSuiteDetailsPage.utils.ts; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx; ui:pages/TestSuiteIngestionPage/ TestSuiteIngestionPage.tsx; ui:rest/ dataQualityDashboardAPI.ts, dataQualityReportBatcher.ts, pipelineAPI.ts; ui:rest/queries/ incidentManagerQuery.ts, testSuiteQuery.ts; ui:utils/ EntityByFqnUtils.ts, TestCaseUtils.tsx; ui:utils/DataQuality/ DataQualityPureUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx
- 이 파일이 씀 (7): ui:enums/ DataQuality.enum.ts, TestSuite.enum.ts, common.enum.ts; ui:interface/ API.interface.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (13): schema:api/tests/ bundleSuiteBulkAddRequest.json, createTestCase.json, createTestDefinition.json, createTestSuite.json; schema:tests/ dataQualityReport.json, dataQualityReportBatchRequest.json, dataQualityReportBatchResponse.json, testCase.json, testDefinition.json, testSuite.json; schema:type/ entityHistory.json, include.json, paging.json
- API (3): service:resources/dqtests/ TestCaseResource.java, TestDefinitionResource.java, TestSuiteResource.java

## topicsAPI.ts
- 이 파일을 씀 (16): ui:components/DataContract/ContractSchemaFormTab/ ContractScehmaFormTab.tsx; ui:components/Database/SampleDataWithMessages/ SampleDataWithMessages.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Topic/TopicDetails/ TopicDetails.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:pages/TopicDetails/ TopicDetailsPage.component.tsx; ui:rest/queries/ topicQuery.ts; ui:utils/ EntityByFqnUtils.ts, EntityPatchUtils.ts, EntityUtilClassBase.ts, ServiceMainTabContentUtils.tsx, TaskEntityFetchUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:interface/ API.interface.ts; ui:interface/entity/ vote.interface.ts; ui:interface/platform/ service.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ topic.json; schema:type/ entityHistory.json, entityReference.json, include.json, paging.json
- API (1): service:resources/topics/ TopicResource.java

## userAPI.ts
- 이 파일을 씀 (30): ui:components/ActivityFeed/FeedEditor/ FeedEditor.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/DataQuality/TestCaseStatusModal/ TestCaseStatusModal.component.tsx; ui:components/KnowledgeCenter/BookMarkWidget/ BookMarkWidget.tsx; ui:components/MyData/Persona/AddEditPersona/ AddEditPersona.component.tsx; ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.component.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx; ui:components/Settings/Users/UsersTab/ UsersTabs.component.tsx; ui:components/common/UserSelectableList/ UserSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/ ProfilePage.tsx; ui:components/discovery/personal-space/Profile/components/ AccessTokenRow.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlRoleDetail.tsx; ui:components/platform/ai-shell/Sidebar/ ContextCenterSubNavSections.tsx; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:hooks/popover/ useEntityPopoverData.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:pages/BotDetailsPage/ BotDetailsPage.tsx; ui:pages/CreateUserPage/ CreateUserPage.component.tsx; ui:pages/MyDataPage/ MyDataPage.component.tsx; ui:pages/OnlineUsersPage/ OnlineUsersPage.tsx; ui:pages/Persona/PersonaDetailsPage/ PersonaDetailsPage.tsx; ui:pages/RolesPage/RolesDetailPage/ RolesDetailPage.tsx; ui:pages/SignUp/ SignUpPage.tsx; ui:pages/TeamsPage/ TeamsPage.tsx; ui:pages/UserListPage/ UserListPageV1.tsx; ui:pages/UserPage/ UserPage.component.tsx; ui:utils/ EntityByFqnUtils.ts, UserDataUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (3): ui:interface/ API.interface.ts; ui:rest/ axiosClient.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:api/teams/ createUser.json, userPreferences.json; schema:auth/ personalAccessToken.json; schema:entity/teams/ user.json; schema:type/ include.json
- API (1): service:resources/teams/ UserResource.java

## workflowAPI.interface.ts
- 이 파일을 씀 (1): ui:rest/ workflowAPI.ts

## workflowAPI.ts
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab/ WorkflowHistory.component.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (3): ui:rest/ axiosClient.ts, workflowAPI.interface.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (5): schema:api/automations/ createWorkflow.json; schema:entity/automations/ workflow.json; schema:entity/services/connections/ testConnectionDefinition.json; schema:governance/workflows/ workflowInstance.json, workflowInstanceState.json
- API (3): service:resources/automations/ WorkflowResource.java; service:resources/governance/ WorkflowInstanceResource.java, WorkflowInstanceStateResource.java

## workflowDefinitionsAPI.ts
- 이 파일을 씀 (7): ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowExecutionHistory.tsx; ui:hooks/ useWorkflowActions.ts, useWorkflowLogic.ts; ui:pages/TaskFormSettingsPage/ TaskFormSettingsPage.tsx; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx; ui:pages/WorkflowDefinitions/WorkflowsPage/ WorkflowsPage.tsx; ui:services/ WorkflowValidationService.ts
- 이 파일이 씀 (2): ui:constants/ constants.ts; ui:rest/ axiosClient.ts
- 쓰는 스키마 (3): schema:api/governance/ createWorkflowDefinition.json; schema:governance/workflows/ workflowDefinition.json, workflowInstance.json
- API (2): service:resources/governance/ WorkflowDefinitionResource.java, WorkflowInstanceResource.java
