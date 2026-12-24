# openmetadata-ui/src/main/resources/ui/src/interface

공용 TypeScript 인터페이스. 리니지, 검색 소스, 지식 센터, 워크플로 빌더, 데이터 인사이트, 쿼리 필터, 스토어, 사이드바 타입을 정의한다.

## API.interface.ts
- 이 파일을 씀 (43): ui:rest/ KpiAPI.ts, SearchIndexAPI.ts, apiCollectionsAPI.ts, apiEndpointsAPI.ts, applicationAPI.ts, applicationMarketPlaceAPI.ts, assetAPI.ts, botsAPI.ts, chartAPI.ts, chartsAPI.ts, contextMemoryAPI.ts, contractAPI.ts, dashboardAPI.ts, dataModelsAPI.ts, dataProductAPI.ts, dataQualityDimensionAPI.ts, databaseAPI.ts, domainAPI.ts, glossaryAPI.ts, incidentManagerAPI.ts, ingestionPipelineAPI.ts, knowledgeCenterAPI.ts, learningResourceAPI.ts, metricGroupsAPI.ts, metricsAPI.ts, mlModelAPI.ts, notificationtemplateAPI.ts, observabilityAPI.ts, ontologyAPI.ts, pipelineAPI.ts, queryAPI.ts, serviceAPI.ts, storageAPI.ts, storedProceduresAPI.ts, suggestionsAPI.ts, tableAPI.ts, tagAPI.ts, teamsAPI.ts, testAPI.ts, topicsAPI.ts, userAPI.ts; ui:utils/ ContextCenterPureUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 쓰는 스키마 (1): schema:type/ include.json

## EntityVersion.interface.ts
- 이 파일을 씀 (6): ui:utils/ EntityDiffPureUtils.ts, EntityDiffUtils.tsx, EntityVersionUtilsPure.ts, PipelineVersionUtils.ts, SchemaVersionUtils.ts, SearchIndexVersionUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## FormUtils.interface.ts
- 이 파일을 씀 (2): ui:components/common/Form/ Form.interface.ts, FormItemLabel.tsx
- 이 파일이 씀 (1): ui:enums/ form.enum.ts

## IngestionPipelineLogs.interface.ts
- 이 파일을 씀 (3): ui:rest/ ingestionPipelineAPI.ts; ui:utils/ IngestionLogsUtils.ts; ui:utils/IngestionLogs/ LogsUtils.ts

## WorkflowBuilder.interface.ts
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ CustomNodes.tsx; ui:utils/ NodeUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## WorkflowTypes.interface.ts
- 이 파일을 씀 (3): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ UserApprovalForm.tsx; ui:utils/ WorkflowNodeConfigUtils.ts, WorkflowSerializer.ts
- 쓰는 스키마 (4): schema:governance/workflows/elements/ edge.json, nodeSubType.json, nodeType.json; schema:governance/workflows/elements/nodes/userTask/ userApprovalTask.json

## app-module.interface.ts
- 이 파일을 씀 (3): ui:components/governance/ai-registry/ aiRegistry.module.ts; ui:components/platform/ai-shell/ AppModule.types.ts; ui:interface/ app-plugin.interface.ts
- 이 파일이 씀 (4): ui-core:components/base/badges/ badge-types.ts; ui:enums/ permissions.enum.ts; ui:interface/ app-plugin.interface.ts; ui:utils/ ExtensionPointRegistry.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## app-plugin.interface.ts
- 이 파일을 씀 (2): ui:components/Settings/Applications/plugins/ AppPlugin.ts; ui:interface/ app-module.interface.ts
- 이 파일이 씀 (3): ui:interface/ app-module.interface.ts, sidebar.interface.ts; ui:utils/ ExtensionPointRegistry.ts
- 쓰는 스키마 (2): schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## auth.interface.ts
- 이 파일을 씀 (3): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ ExtensionPointTypes.ts
- 쓰는 스키마 (1): schema:configuration/ authenticationConfiguration.json

## codemirror.interface.ts
- 이 파일을 씀 (5): ui:components/Database/SchemaEditor/ CodeEditor.tsx, SchemaEditor.interface.ts, SchemaEditor.tsx; ui:hooks/ useCodeMirrorEditor.ts; ui:utils/ CodeMirror.utils.ts
- 이 파일이 씀 (1): ui:enums/ codemirror.enum.ts

## customization.interface.ts
- 이 파일을 씀 (25): ui:components/Customization/CustomizeTabWidget/ CustomizeTabWidget.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx, CommonWidgets.types.ts; ui:components/DataAssets/CommonWidgets/widgets/ LeftPanelWidget.tsx; ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal/ AddDetailsPageWidgetModal.tsx; ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx, useTopicsView.ts; ui:components/MyData/Widgets/ContextCenterWidget/ ContextCenterWidget.tsx; ui:components/MyData/Widgets/CuratedAssetsSummaryWidget/ CuratedAssetsSummaryWidget.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx; ui:components/MyData/Widgets/KpiProgressWidget/ KpiProgressWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx; ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusWidget.tsx; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.tsx; ui:components/MyData/Widgets/TeamActivityWidget/ TeamActivityWidget.tsx; ui:components/MyData/Widgets/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ MarketplaceEditor.tsx; ui:components/integration/ConnectionServiceDetailsPage/ DataAssetsTab.constants.ts; ui:hooks/platform/ useLeftPanelCrossDrop.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/CustomizePage/ GridLayoutDragUtils.ts

## data-insight.interface.ts
- 이 파일을 씀 (22): ui:components/DataInsight/ DailyActiveUsersChart.tsx, DataInsightSummary.tsx, KPIChart.tsx, KPILatestResultsV1.tsx, PageViewsByEntitiesChart.tsx, TopActiveUsers.tsx, TopViewEntities.tsx; ui:components/DataInsight/DataInsightProvider/ DataInsight.interface.ts, DataInsightProvider.tsx; ui:constants/ DataInsight.constants.ts, LeftSidebar.constants.ts; ui:interface/ search.interface.ts; ui:pages/DataInsightPage/ DataInsightClassBase.ts, DataInsightPage.component.tsx; ui:pages/DataInsightPage/DataInsightHeader/ DataInsightHeader.component.tsx; ui:pages/DataInsightPage/DataInsightLeftPanel/ DataInsightLeftPanel.tsx; ui:rest/ DataInsightAPI.ts; ui:utils/ DataInsightChartUtils.tsx, DataInsightPureUtils.ts, DataInsightUtils.tsx, EntityGovernanceBreadcrumbUtils.ts; ui:utils/DataQuality/ CustomDQTooltip.component.tsx
- 이 파일이 씀 (3): ui:enums/ DataInsight.enum.ts; ui:interface/ search.interface.ts; ui:utils/KPI/ KPIUtils.ts
- 쓰는 스키마 (4): schema:analytics/ reportData.json; schema:dataInsight/ dataInsightChart.json, dataInsightChartResult.json; schema:dataInsight/kpi/ kpi.json

## feed.interface.ts
- 이 파일을 씀 (24): ui:components/ActivityFeed/ActivityFeedPanel/ ActivityFeedPanel.interface.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:constants/ entity.constants.ts; ui:hooks/ useEntityFeedCounts.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx; ui:utils/ ChartDetailsClassBase.ts, ContainerDetailsClassBase.ts, DashboardDataModelClassBase.ts, DashboardDetailsClassBase.ts, DataProductUtils.tsx, DatabaseSchemaClassBase.ts, FeedUtilsPure.ts, PipelineClassBase.ts, SearchIndexDetailsClassBase.ts, StoredProcedureClassBase.ts, TableClassBase.ts; ui:utils/APICollection/ APICollectionClassBase.ts; ui:utils/APIEndpoints/ APIEndpointClassBase.ts; ui:utils/Database/ DatabaseClassBase.ts; ui:utils/Domain/ DomainClassBase.ts; ui:utils/Glossary/ GlossaryTermClassBase.ts; ui:utils/MetricEntityUtils/ MetricDetailsClassBase.ts; ui:utils/MlModel/ MlModelClassBase.ts

## inbox.interface.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:hooks/ usePersonalSpaceStore.ts

## knowledge-center.interface.ts
- 이 파일을 씀 (35): ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx, ArticleDetailHeader.interface.ts; ui:components/ContextCenter/ArticleVersionHeader/ ArticleVersionHeader.component.tsx; ui:components/ContextCenter/ContextCenterLayout/ ContextCenterLayout.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.interface.ts; ui:components/KnowledgeCenter/ArticleStatusBadge/ ArticleStatusBadge.interface.ts; ui:components/KnowledgeCenter/BookMarkWidget/ BookMarkWidget.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailRightPanel/ KnowledgePageDetailRightPanel.tsx; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/KnowledgeCenter/KnowledgePageListRightPanel/ KnowledgePageListRightPanel.tsx; ui:components/KnowledgeCenter/KnowledgePageSummary/ KnowledgePageSummary.tsx; ui:components/KnowledgeCenter/KnowledgePageVersion/ KnowledgePageVersion.tsx; ui:components/KnowledgeCenter/KnowledgePages/ KnowledgePages.tsx; ui:components/KnowledgeCenter/KnowledgePagesHierarchy/ KnowledgePagesHierarchy.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/KnowledgeCenter/RelatedDataAssets/ RelatedDataAssets.tsx; ui:components/MyData/Widgets/ContextCenterWidget/ ContextCenterWidget.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts; ui:components/platform/ai-shell/Sidebar/ ContextCenterSubNavSections.tsx; ui:constants/ KnowledgeCenter.constant.ts; ui:interface/ search.interface.ts; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/KnowledgeCenterFilterPage/ KnowledgeCenterFilterPage.tsx; ui:pages/KnowledgePageVersionPage/ KnowledgePageVersionPage.tsx; ui:rest/ knowledgeCenterAPI.ts; ui:utils/ ContextCenterPureUtils.ts, KnowledgeComponentUtils.tsx, KnowledgePagePureUtils.ts, KnowledgePageUtils.tsx, SearchClassBase.ts, ServiceUtilClassBase.ts; ui:utils/discovery/context-center/ memoryExtraction.utils.ts
- 이 파일이 씀 (1): ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json, page.json; schema:type/ tagLabel.json, votes.json

## lineage.interface.ts
- 이 파일을 씀 (41): ui:components/DataQuality/IncidentManager/ useTestCase.store.ts; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx, CustomNode.utils.tsx, EntityLineage.interface.ts, LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx, LineageSearchSelect.utils.ts; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.component.tsx, NodeChildren.interface.ts, VirtualColumnList.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.interface.ts; ui:components/Lineage/ Lineage.interface.ts; ui:components/Lineage/AddLineagePopover/ AddLineagePopover.interface.ts, AddLineagePopover.tsx, AddLineagePopover.utils.ts; ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/Lineage/ Lineage.tsx, LineageHandlersContext.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx, LineageMapEdit.utils.ts; ui:components/Lineage/LineageOverlays/ LineageOverlays.tsx; ui:components/LineageTable/ LineageTable.interface.ts, LineageTable.tsx, useLineageTableState.ts; ui:components/common/LineageSection/ LineageSection.tsx; ui:hooks/ useLineageStore.ts; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:rest/ lineageAPI.ts, miscAPI.ts; ui:utils/ CanvasUtils.ts, EntityLineageEdgeUtils.ts, EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts; ui:utils/Lineage/ LineagePureUtils.ts, LineageQuery.utils.ts, LineageUtils.tsx, edgeDetailsUpdate.utils.ts, nodeDetailsUpdate.utils.ts; ui:utils/Lineage/handlers/ edgeMutations.ts
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:interface/ search.interface.ts
- 쓰는 스키마 (11): schema:api/data/ createContainer.json; schema:api/lineage/ esLineageData.json, lineageDirection.json; schema:configuration/ lineageSettings.json; schema:entity/ type.json; schema:entity/data/ mlmodel.json, searchIndex.json, table.json, topic.json; schema:type/ apiSchema.json, entityLineage.json

## queryFilter.interface.ts
- 이 파일을 씀 (16): ui:components/Explore/ ExploreQuickFilters.tsx; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.component.tsx; ui:components/ExploreV1/ ExploreV1.component.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/common/QueryBuilder/ QueryBuilder.tsx, QueryBuilder.types.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.utils.ts; ui:hooks/ useCuratedAssets.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts; ui:utils/ QueryBuilderPureUtils.ts; ui:utils/Lineage/ LineageQuery.utils.ts; ui:utils/queryBuilder/ count.ts, formatters.ts, tree.ts, url.ts

## quickFilter.interface.ts
- 이 파일을 씀 (12): ui:components/Explore/ ExplorePage.interface.ts; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts, GlobalSearchFilterBar.tsx, GlobalSearchPanel.tsx; ui:constants/ ContextCenter.constants.ts; ui:hooks/ useLineageStore.ts, useQuickFilterLabels.ts; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx; ui:utils/ AdvancedSearchPureUtils.ts
- 이 파일이 씀 (1): ui:enums/ search.enum.ts

## search.interface.ts
- 이 파일을 씀 (59): ui:components/AppBar/ Suggestions.tsx; ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataAssets/DataAssetSelectList/ useAsyncDataAssetOptions.ts; ui:components/DataAssets/DataAssetsVersionHeader/ DataAssetsVersionHeader.tsx; ui:components/DataProduct/hooks/ useDataProductListingData.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TableDiffFields.tsx, TestCaseFormBody.tsx, TestCaseFormDrawer.tsx, TestCaseFormV1.interface.ts; ui:components/Explore/ ExplorePage.interface.ts, ExploreQuickFilters.interface.ts; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.interface.ts, ExploreSearchCard.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/IncidentManager/ useIncidentFilterOptions.ts; ui:components/Lineage/ Lineage.interface.ts; ui:components/MyData/Widgets/CuratedAssetsSummaryWidget/ CuratedAssetRows.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/Settings/Services/ Services.tsx; ui:components/common/atoms/compositions/ useListingData.tsx; ui:components/common/atoms/data/ useDataFetching.tsx; ui:components/common/atoms/domain/compositions/ useDomainListing.tsx; ui:components/common/atoms/domain/ui/ useDataProductFilters.tsx, useDomainFilters.tsx; ui:components/common/atoms/filters/ useQuickFiltersWithComponent.tsx; ui:components/common/atoms/shared/ types.ts; ui:components/discovery/personal-space/UserAssets/ UserAssetCard.tsx, UserAssetCardList.tsx, UserAssets.utils.ts, useUserAssetsList.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts, useAssetSummaryStats.ts, useGlobalSearchResults.tsx; ui:context/GlobalSearchProvider/GlobalSearchSuggestions/ GlobalSearchSuggestions.interface.ts; ui:interface/ data-insight.interface.ts, lineage.interface.ts, source.interface.ts; ui:pages/ExplorePage/ ExplorePageV1.component.tsx; ui:rest/ lineageAPI.ts, miscAPI.ts, searchAPI.ts; ui:utils/ APIUtils.ts, EntityBreadcrumbIconUtils.tsx, EntityBreadcrumbPureUtils.ts, EntityDisplayUtils.tsx, EntityGovernanceBreadcrumbUtils.ts, EntityLinkUtils.ts, ExplorePureUtils.ts, ExploreUtils.tsx, IngestionConfigUtils.ts, SearchClassBase.ts, SearchUtils.tsx, ServiceUtilClassBase.ts, TagsPureUtils.ts, TaskEntityFetchUtils.ts; ui:utils/Alerts/ AlertsUtil.tsx; ui:utils/DataQuality/ DataQualityPureUtils.ts; ui:utils/Lineage/ LineagePureUtils.ts, LineageQuery.utils.ts
- 이 파일이 씀 (6): ui:components/SearchedData/ SearchedData.interface.ts; ui:enums/ DataInsight.enum.ts, search.enum.ts; ui:interface/ data-insight.interface.ts, knowledge-center.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts
- 쓰는 스키마 (54): schema:entity/ type.json; schema:entity/ai/ aiApplication.json, aiSkill.json, llmModel.json, mcpExecution.json, mcpServer.json, promptTemplate.json; schema:entity/classification/ tag.json; schema:entity/data/ apiCollection.json, apiEndpoint.json, chart.json, container.json, contextFile.json, dashboard.json, dashboardDataModel.json, dataContract.json, database.json, databaseSchema.json, directory.json, file.json, glossary.json, glossaryTerm.json, metric.json, mlmodel.json, pipeline.json, query.json, searchIndex.json, spreadsheet.json, storedProcedure.json, table.json, topic.json, worksheet.json; schema:entity/domains/ dataProduct.json, domain.json; schema:entity/services/ apiService.json, dashboardService.json, databaseService.json, driveService.json, llmService.json, mcpService.json, messagingService.json, metadataService.json, mlmodelService.json, pipelineService.json, searchService.json, storageService.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:entity/teams/ team.json, user.json; schema:tests/ testCase.json, testCaseResolutionStatus.json, testSuite.json; schema:type/ tagLabel.json, usageDetails.json

## service.interface.ts
- 이 파일을 씀 (42): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts; ui:components/DataAssets/DataAssetsVersionHeader/ DataAssetsVersionHeader.interface.ts; ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx; ui:components/ServiceInsights/ ServiceInsightsTab.interface.ts; ui:components/Settings/Services/ Services.tsx; ui:components/Settings/Services/AddIngestion/ AddIngestion.component.tsx; ui:components/Settings/Services/Ingestion/ AddIngestionButton.interface.ts, ingestion.interface.ts; ui:components/Settings/Services/Ingestion/IngestionWorkflowForm/ IngestionWorkflowForm.tsx; ui:components/Settings/Services/Ingestion/MetadataAgentsWidget/ MetadataAgentsWidget.interface.ts; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.interface.ts, ConnectionConfigForm.tsx, EmbeddedConnectionConfigForm.tsx, FiltersConfigForm.interface.ts, FiltersConfigForm.tsx, FiltersConfigForm.utils.ts; ui:components/Settings/Services/ServiceConnectionDetails/ ServiceConnectionDetails.component.tsx; ui:components/common/TestConnection/ TestConnection.interface.ts, TestConnection.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx, DataAssetsTab.tsx, ServiceAgentsTab.tsx, useServiceAgents.ts; ui:components/integration/ServiceConnectionView/ ServiceConnectionView.tsx; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx, AddServicePage.interface.ts; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx, ServiceMainTabContent.tsx; ui:pages/ServiceVersionPage/ ServiceVersionMainTabContent.interface.ts, ServiceVersionPage.tsx; ui:rest/ serviceAPI.ts; ui:utils/ EntityUtilClassBase.ts, EntityVersionUtils.interface.ts, ExtensionPointTypes.ts, IngestionConfigUtils.ts, ServiceConnectionUtils.ts, ServiceUtilClassBase.ts, ServiceUtils.tsx
- 이 파일이 씀 (2): ui:enums/ service.enum.ts; ui:hooks/ useFieldFocusManagement.ts
- 쓰는 스키마 (14): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/ type.json; schema:entity/services/ apiService.json, dashboardService.json, databaseService.json, driveService.json, messagingService.json, metadataService.json, mlmodelService.json, pipelineService.json, searchService.json, securityService.json, storageService.json; schema:type/ paging.json

## sidebar.interface.ts
- 이 파일을 씀 (6): ui:components/MyData/LeftSidebar/ LeftSidebar.component.tsx, LeftSidebar.interface.ts; ui:interface/ app-plugin.interface.ts; ui:pages/SettingsNavigationPage/ SettingsNavigationPage.tsx; ui:utils/ SettingsNavigationPageUtils.tsx; ui:utils/CustomizaNavigation/ CustomizeNavigation.ts

## source.interface.ts
- 이 파일을 씀 (3): ui:components/Lineage/LineageOverlays/ LineageOverlays.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:hooks/ useLineageStore.ts
- 이 파일이 씀 (1): ui:interface/ search.interface.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json; schema:type/ tagLabel.json

## store.interface.ts
- 이 파일을 씀 (3): ui:hooks/ useApplicationStore.ts, useApprovalEnforcedEntityTypesStore.ts, useDomainStore.ts
- 이 파일이 씀 (3): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:components/common/InlineAlert/ InlineAlert.interface.ts; ui:interface/discovery/ explore.interface.ts
- 쓰는 스키마 (10): schema:api/configuration/ appConfiguration.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, lineageSettings.json, loginConfiguration.json, logoConfiguration.json, searchSettings.json, uiThemePreference.json; schema:entity/ type.json; schema:entity/teams/ user.json

## table.interface.ts
- 이 파일을 씀 (1): ui:hooks/ useTreeTagFilter.ts

## tree.interface.ts
- 이 파일을 씀 (2): ui:components/Pipeline/Execution/TreeView/ TreeViewTab.component.tsx; ui:utils/ executionUtils.tsx

## workflow-builder-components.interface.ts
- 이 파일을 씀 (20): ui:components/WorkflowDefinitions/WorkflowBuilder/ ConnectionConditionModal.tsx, CustomControls.tsx, EmptyCanvasMessage.tsx, NodeConfigSidebar.tsx, NodeFormSidebar.tsx, WorkflowCanvas.tsx, WorkflowControls.tsx, WorkflowHeader.tsx, WorkflowSidebar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ DataAssetFiltersSection.tsx, DataAssetFormSection.tsx, MetadataFormSection.tsx, TriggerConfigSection.tsx, WorkflowConfigFormV1.tsx; ui:hooks/ useWorkflowActions.ts, useWorkflowState.ts; ui:services/ WorkflowValidationService.ts; ui:utils/ NodeUtils.ts, WorkflowConfigUtils.ts, WorkflowSerializationUtils.ts
- 이 파일이 씀 (2): ui:rest/ metadataTypeAPI.ts; ui:utils/ WorkflowClassBase.ts
- 쓰는 스키마 (3): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeSubType.json; schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## workflow-store.interface.ts
- 이 파일을 씀 (1): ui:hooks/ useWorkflowStore.ts
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/nodes/startEvent/ startEvent.json
