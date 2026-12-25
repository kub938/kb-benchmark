# openmetadata-ui/src/main/resources/ui/src/hooks

앱 전반의 React 훅 모음. useAppMode, useApplicationStore, useCuratedAssets, useDomainOverview, useDataEstate, useFqn, useWorkflow* 등을 둔다.

## authHooks.ts
- 이 파일을 씀 (62): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/AppRouter/ AdminProtectedRoute.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/SearchSettings/EntitySeachSettings/ EntitySearchSettings.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:components/Settings/Bot/BotListV1/ BotListV1.component.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsHeadingLabel.component.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/Settings/Users/UserProfilePersona/ UserProfilePersona.component.tsx; ui:components/Settings/Users/UsersProfile/UserProfileRoles/ UserProfileRoles.component.tsx; ui:components/Settings/Users/UsersProfile/UserProfileTeams/ UserProfileTeams.component.tsx; ui:components/SparqlQueryConsole/ SparqlQueryConsole.component.tsx; ui:components/common/RolesCard/ RolesCard.component.tsx; ui:components/discovery/personal-space/PersonalSpaceGate/ PersonalSpaceGate.tsx; ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx, ProfileDetailsPanel.tsx; ui:components/discovery/personal-space/Profile/components/ DefaultPersonaRow.tsx, DomainsRow.tsx, PersonaRow.tsx, RolesRow.tsx, TeamsRow.tsx; ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesSection.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlLanding.tsx, AccessControlPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, ApplicationsList.tsx, ApplicationsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotAddForm.tsx, BotDetailPanel.tsx, BotsListPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersLanding.tsx, MembersPanel.tsx, MembersTeamDetail.tsx, MembersTeamInfoWidgets.tsx, MembersUserColumns.tsx, MembersUserDetailBanners.tsx, MembersUsersPanel.tsx, useMembersUserDetailAccess.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationLanding.tsx, NotificationPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchEntityCards.tsx, SearchSettingsView.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/BotDetailsPage/ BotDetailsPage.tsx; ui:pages/ContextCenterPage/ContextCenterAIContextPage/ ContextCenterAIContextDetailPage.tsx, ContextCenterAIContextPage.tsx; ui:pages/EmailConfigSettingsPage/ EmailConfigSettingsPage.component.tsx; ui:pages/GlobalSettingPage/ GlobalSettingPage.tsx; ui:pages/GlobalSettingPage/GlobalSettingCategory/ GlobalSettingCategoryPage.tsx; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx; ui:pages/OnlineUsersPage/ OnlineUsersPage.tsx; ui:pages/Persona/PersonaListPage/ PersonaPage.tsx; ui:pages/SearchSettingsPage/ SearchSettingsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServicesPage/ ServicesPage.tsx; ui:pages/UserListPage/ UserListPageV1.tsx; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (1): ui:hooks/ useApplicationStore.ts

## useActiveAnnouncements.ts
- 이 파일을 씀 (4): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:rest/ announcementsAPI.ts; ui:utils/ EntityPureUtils.ts, ToastUtils.ts

## useAlertCapabilities.ts
- 이 파일을 씀 (3): ui:components/Alerts/AlertSourcePicker/ AlertSourcePicker.interface.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationSourceSelect.tsx; ui:hooks/ useAlertSelection.ts
- 이 파일이 씀 (1): ui:rest/ alertsAPI.ts
- 쓰는 스키마 (2): schema:events/api/ alertCapabilities.json, alertCapabilitiesRequest.json

## useAlertSelection.ts
- 이 파일을 씀 (11): ui:components/Alerts/ ClassicAlertRuleSection.tsx; ui:components/Alerts/AlertDetails/AlertConfigDetails/ AlertConfigDetails.tsx; ui:components/Alerts/AlertFormSourceItem/ AlertFormSourceItem.tsx; ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/ DestinationSelectItem.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx, NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertAiFormFields.interface.ts; ui:hooks/observability/alerts/ useAlertResources.ts; ui:interface/observability/ alertForm.interface.ts; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx
- 이 파일이 씀 (3): ui:hooks/ useAlertCapabilities.ts; ui:utils/Alerts/ AlertSelectionUtil.ts, AlertSourceSearch.ts
- 쓰는 스키마 (1): schema:events/api/ alertCapabilitiesRequest.json

## useAppConfigurations.ts
- 이 파일을 씀 (2): ui:components/AppContainer/ AppContainer.tsx; ui:components/platform/ai-shell/ AppShell.tsx
- 이 파일이 씀 (7): ui:context/LimitsProvider/ useLimitsStore.ts; ui:hooks/ useApplicationStore.ts, useLineageStore.ts, useSearchStore.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:rest/ limitsAPI.ts, settingConfigAPI.ts
- 쓰는 스키마 (2): schema:configuration/ lineageSettings.json; schema:settings/ settings.json

## useAppMode.ts
- 이 파일을 씀 (58): ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/AppModeSwitcher/ AppModeSwitcher.tsx; ui:components/AppRouter/ AppRouter.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/ContextCenter/ArticleVersionHeader/ ArticleVersionHeader.component.tsx; ui:components/ContextCenter/ContextCenterHeader/ ContextCenterHeader.component.tsx; ui:components/ContextCenter/ContextCenterLayout/ ContextCenterLayout.tsx, useContextCenterPageLayout.ts; ui:components/DataProduct/ DataProductListPage.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:components/Database/TableDataCardBody/ TableDataCardBody.tsx; ui:components/DomainListing/ DomainListPage.tsx; ui:components/ExploreV1/ ExploreV1.component.tsx; ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/MyData/CustomizableComponents/CustomizablePageHeader/ CustomizablePageHeader.tsx; ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx; ui:components/MyData/WelcomeScreen/ WelcomeScreen.component.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:components/OntologyExplorer/ OntologyControlButtons.tsx, OntologyDataGraph.tsx, OntologyDataGraphChrome.tsx, RelationshipTypePicker.component.tsx; ui:components/activity-feed/ActivityFeed/ ActivityFeedTabLabel.tsx; ui:components/activity-feed/ConversationDrawer/ ThreadLinkDrawer.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:components/discovery/personal-space/InboxPage/ InboxPage.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx; ui:components/governance/marketplace/MarketplaceDataProductsPage/ MarketplaceDataProductsPage.tsx; ui:components/governance/marketplace/MarketplaceDomainsPage/ MarketplaceDomainsPage.tsx; ui:components/governance/marketplace/MarketplaceOverviewPage/ MarketplaceOverviewPage.tsx; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx; ui:pages/ContextCenterPage/ContextCenterAIContextPage/ ContextCenterAIContextDetailPage.tsx, ContextCenterAIContextPage.tsx; ui:pages/ContextCenterPage/ContextCenterArchivePage/ ContextCenterArchivePage.tsx; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx; ui:pages/ExplorePage/ ExplorePageV1.component.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:pages/TagPage/ TagPage.tsx; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx; ui:pages/WorkflowDefinitions/WorkflowsPage/ WorkflowsPage.tsx; ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx, AIRegistryPage.tsx; ui:pages/governance/ontology/OntologyExplorerPage/ OntologyExplorerPage.tsx; ui:pages/platform/settings/SystemAnnouncementFormPage/ SystemAnnouncementFormPage.tsx; ui:pages/platform/settings/SystemAnnouncementsPage/ SystemAnnouncementsPage.tsx; ui:utils/ ObservabilityRouterClassBase.ts, SettingsModalLinkUtils.ts
- 이 파일이 씀 (2): ui:constants/ appMode.constants.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts
- 쓰는 스키마 (4): schema:api/configuration/ appConfiguration.json; schema:entity/docStore/ document.json; schema:system/ui/ uiCustomization.json; schema:type/ personaPreferences.json

## useApplicationConfig.ts
- 이 파일을 씀 (1): ui:/ AppRoot.tsx
- 이 파일이 씀 (3): ui:hooks/ useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ThemeUtils.ts

## useApplicationStore.ts
- 이 파일을 씀 (235): ui:/ AppRoot.tsx; ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx, useFeedActions.ts, useFeedLists.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, useActivityFeedTabLists.ts; ui:components/ActivityFeed/FeedEditor/ FeedEditor.tsx; ui:components/ActivityFeed/Reactions/ Emoji.tsx, Reactions.tsx; ui:components/ActivityFeed/Shared/ ActivityFeedActions.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/AppContainer/ AppContainer.tsx; ui:components/AppRouter/ AppRouter.tsx, AuthenticatedApp.tsx, AuthenticatedRoutes.tsx, SettingsRouter.tsx, UnAuthenticatedAppRouter.tsx; ui:components/Auth/AppAuthenticators/ BasicAuthAuthenticator.tsx, GenericAuthenticator.tsx, OidcAuthenticator.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx, OktaAuthProvider.tsx; ui:components/Chart/ChartDetails/ ChartDetails.component.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/ContextCenter/ContextCenterLayout/ ContextCenterLayout.tsx; ui:components/ContextCenter/ExtractedMemoriesCard/ ExtractedMemoriesCard.component.tsx; ui:components/Customization/CustomizeTabWidget/ CustomizeTabWidget.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataMarketplace/MarketplaceGreetingBanner/ MarketplaceGreetingBanner.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal/ AddSqlQueryFormModal.component.tsx; ui:components/Database/SampleDataTable/ SampleDataTable.component.tsx; ui:components/Database/SampleDataWithMessages/ SampleDataWithMessages.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Database/TableQueries/QueryCardExtraOption/ QueryCardExtraOption.component.tsx; ui:components/Domain/DomainDetailPage/ DomainDetailPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/DomainListing/components/ DomainTreeView.tsx; ui:components/DriveService/Directory/ DirectoryDetails.tsx; ui:components/DriveService/File/ FileDetails.tsx; ui:components/DriveService/Spreadsheet/ SpreadsheetDetails.tsx; ui:components/DriveService/Worksheet/ WorksheetDetails.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/GlobalSearchBar/ GlobalSearchBar.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:components/Glossary/hooks/ useGlossaryCreateDrawer.tsx; ui:components/KnowledgeCenter/BookMarkWidget/ BookMarkWidget.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Metric/AddMetric/ AddMetricForm.tsx, useMetricCreateDrawer.tsx; ui:components/Metric/MetricDefinitionCard/ MetricDefinitionCard.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx; ui:components/Modals/DeployIngestionLoaderModal/ DeployIngestionLoaderModal.tsx; ui:components/Modals/WhatsNewModal/WhatsNewAlert/ WhatsNewAlert.component.tsx; ui:components/MyData/GithubStarCard/ GithubStarCard.component.tsx; ui:components/MyData/HeaderTheme/ HeaderTheme.tsx; ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx, CriticalAnnouncements.tsx, HomeLandingPage.tsx, HomeLandingPageHeader.tsx; ui:components/MyData/Persona/AddEditPersona/ AddEditPersona.component.tsx; ui:components/MyData/WelcomeScreen/ WelcomeScreen.component.tsx; ui:components/MyData/Widgets/ContextCenterWidget/ ContextCenterWidget.tsx; ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ useMyTasksPath.ts; ui:components/MyData/Widgets/TeamActivityWidget/ useTeamActivityPath.ts; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx; ui:components/NavBar/ NavBar.tsx; ui:components/NotificationBox/ NotificationBox.component.tsx; ui:components/PendingChanges/ ChangeRequestsIndicator.component.tsx; ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChangesModal.component.tsx; ui:components/Pipeline/PipelineDetails/ PipelineDetails.component.tsx; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/SearchSettings/EntitySeachSettings/ EntitySearchSettings.tsx; ui:components/SearchedData/SearchEmptyState/ SearchEmptyState.tsx; ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx; ui:components/ServiceInsights/TotalDataAssetsWidget/ TotalDataAssetsWidget.tsx; ui:components/Settings/Applications/AppInstallVerifyCard/ AppInstallVerifyCard.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Services/AddIngestion/ AddIngestion.component.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.tsx; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.tsx, EmbeddedConnectionConfigForm.tsx, FiltersConfigForm.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsHeadingLabel.component.tsx, TeamsInfo.component.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/Settings/Users/UserProfileIcon/ UserProfileIcon.component.tsx; ui:components/Settings/Users/UserProfilePersona/ UserProfilePersona.component.tsx; ui:components/SettingsSso/ useSsoConfiguration.ts; ui:components/Topic/TopicDetails/ TopicDetails.component.tsx; ui:components/WebAnalytics/ WebAnalyticsProvider.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:components/common/CommentComposer/ CommentComposer.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx, useEntityDelete.ts; ui:components/common/EntitySummaryDetails/ EntitySummaryDetails.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/TableDataCardV2/ TableDataCardV2.tsx; ui:components/common/UserSelectableList/ UserSelectableList.component.tsx; ui:components/common/atoms/navigation/ usePageHeader.tsx; ui:components/discovery/explore/ExploreHeader/ ExploreSearchCard.tsx; ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/discovery/personal-space/InboxIconButton/ InboxIconButton.tsx; ui:components/discovery/personal-space/InboxPage/ useCurrentUserIds.ts, useFeedDeleteAccess.ts, useInboxActivity.ts, useInboxCounts.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityFeedItem.tsx, ActivityThread.tsx, TaskCommentRow.tsx, TaskDetailPanel.tsx, TaskDetailSummary.tsx; ui:components/discovery/personal-space/MyData/ MyData.tsx; ui:components/discovery/personal-space/PersonalSpaceGate/ PersonalSpaceGate.tsx; ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx, ProfilePage.tsx; ui:components/discovery/personal-space/Profile/components/ DefaultPersonaRow.tsx; ui:components/discovery/personal-space/Profile/tabs/ PermissionsTab.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppInstall.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersCreateUserForm.tsx, MembersTeamDetail.tsx, useMembersUserDetailAccess.ts, useMembersUserDetailHeader.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LineageSettingsForm.tsx, MetricSettings.tsx, PlatformSettingsPanel.tsx, TableSchemaSettingsForm.tsx, ThemeSettings.tsx, ThemeSettingsForm.tsx, TimeFormatSettingsForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostForm.tsx, SearchSettingsView.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssetsEmpty.tsx; ui:components/governance/glossary/GlossaryReview/ GlossaryTermAiDraftNotice.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx, ServiceFollowButton.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulkStatusModal.tsx; ui:components/platform/ai-shell/AiModeIntroVideo/ AiModeIntroVideo.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx, useGlobalSearchResults.tsx; ui:components/platform/ai-shell/Sidebar/ ContextCenterSubNavSections.tsx, SidebarBrand.tsx, useCustomizedMainNav.ts; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:hoc/ withActivePersonaHeader.ts; ui:hooks/ authHooks.ts, useAppConfigurations.ts, useApplicationConfig.ts, useCustomPages.ts, useFirstLoginWelcome.ts, useLifecycleRequests.ts, useMarketplaceRecentSearches.ts, useSwitchActiveDomain.ts, useThemeCssVariables.ts, useUnreadInboxActivity.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:hooks/discovery/context-center/ useMemoryActionPermissions.ts, useMemoryExtraction.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts, useViewedUserFirstName.ts; ui:hooks/lineage/ useArchitectureLayers.ts; ui:hooks/observability/alerts/ useAlertFormData.ts; ui:hooks/platform/ usePersonaDocument.ts; ui:hooks/popover/ useEntityPopoverData.ts; ui:hooks/user-profile/ useUserProfile.ts; ui:pages/APIEndpointPage/ APIEndpointPage.tsx; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/AppearanceConfigSettingsPage/ AppearanceConfigSettingsPage.tsx; ui:pages/ChartDetailsPage/ ChartDetailsPage.component.tsx; ui:pages/ContainerPage/ ContainerPage.tsx; ui:pages/ContextCenterPage/ContextCenterArchivePage/ ContextCenterArchivePage.tsx; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx; ui:pages/CreateUserPage/ CreateUserPage.component.tsx; ui:pages/CustomizablePage/ CustomizablePage.tsx; ui:pages/DashboardDetailsPage/ DashboardDetailsPage.component.tsx; ui:pages/DataMarketplacePage/ DataMarketplacePage.component.tsx; ui:pages/DataModelPage/ DataModelPage.component.tsx; ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx; ui:pages/DirectoryDetailsPage/ DirectoryDetailsPage.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx; ui:pages/ExplorePage/ ExplorePageV1.component.tsx; ui:pages/FileDetailsPage/ FileDetailsPage.tsx; ui:pages/GlobalSettingPage/ GlobalSettingPage.tsx; ui:pages/GlobalSettingPage/GlobalSettingCategory/ GlobalSettingCategoryPage.tsx; ui:pages/LineageConfigPage/ LineageConfigPage.tsx; ui:pages/LoginPage/ SignInPage.tsx; ui:pages/MetricsPage/MetricDetailsPage/ MetricDetailsPage.tsx; ui:pages/MlModelPage/ MlModelPage.component.tsx; ui:pages/Persona/PersonaDetailsPage/ PersonaDetailsPage.tsx; ui:pages/PipelineDetails/ PipelineDetailsPage.component.tsx; ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx; ui:pages/SearchSettingsPage/ SearchSettingsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/Settings/DefaultTimeFormatPage/ DefaultTimeFormatPage.tsx; ui:pages/SignUp/ BasicSignup.component.tsx, SignUpPage.tsx; ui:pages/SpreadsheetDetailsPage/ SpreadsheetDetailsPage.tsx; ui:pages/StoredProcedure/ StoredProcedurePage.tsx; ui:pages/SwaggerPage/ SwaggerPage.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:pages/TeamsPage/ TeamsPage.tsx; ui:pages/TopicDetails/ TopicDetailsPage.component.tsx; ui:pages/UserPage/ UserPage.component.tsx; ui:pages/WorksheetDetailsPage/ WorksheetDetailsPage.tsx; ui:pages/governance/ai-registry/ RegistrySocialActions.tsx; ui:utils/ KnowledgePageUtils.tsx, RecentActivityUtils.ts, TableTabsUtils.tsx; ui:utils/Lineage/ architectureLayerCanvas.utils.ts; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 이 파일이 씀 (13): ui:constants/ router.constants.ts; ui:hooks/ useDomainStore.ts; ui:interface/ auth.interface.ts, store.interface.ts; ui:utils/ AuthProvider.util.ts, DomainRestrictionUtils.ts, HistoryUtils.ts, PersonaSessionUtils.ts, SwMessenger.ts, SwTokenStorageUtils.ts, ThemeUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts
- 쓰는 스키마 (5): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, uiThemePreference.json; schema:entity/ type.json; schema:entity/teams/ user.json

## useApprovalEnforcedEntityTypesStore.ts
- 이 파일을 씀 (2): ui:components/PendingChanges/ ChangeRequestsIndicator.component.tsx; ui:hooks/ useWorkflowActions.ts
- 이 파일이 씀 (2): ui:interface/ store.interface.ts; ui:rest/ metadataTypeAPI.ts

## useArticleDraftStore.ts
- 이 파일을 씀 (4): ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/KnowledgeCenter/KnowledgePagesHierarchy/ KnowledgePagesHierarchy.tsx

## useAuthenticatedFile.ts
- 이 파일을 씀 (1): ui:components/BlockEditor/Extensions/image/ ImageClassBase.ts
- 이 파일이 씀 (3): ui:rest/ assetAPI.ts; ui:utils/ ToastUtils.ts, UploadAttachmentUtils.ts

## useAuthenticatedImage.ts
- 이 파일을 씀 (1): ui:components/BlockEditor/Extensions/image/ ImageClassBase.ts
- 이 파일이 씀 (2): ui:rest/ assetAPI.ts; ui:utils/ UploadAttachmentUtils.ts

## useAutosizeTextArea.ts
- 이 파일을 씀 (1): ui:components/KnowledgeCenter/TitleComponent/ TitleComponent.tsx

## useCanvasEdgeRenderer.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx
- 이 파일이 씀 (11): ui:context/UntitledUIThemeProvider/ theme-provider.interface.ts; ui:hooks/ useLineageStore.ts; ui:utils/ CanvasButtonUtils.ts, CanvasUtils.ts, EdgeMidpointUtils.ts, EdgeStyleUtils.ts, EntityLineageEdgeUtils.ts, EntityNameUtils.ts; ui:utils/Lineage/ CanvasHitTest.utils.ts, architectureLayerCanvas.utils.ts, architectureLayerLayout.utils.ts

## useCanvasMouseEvents.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx
- 이 파일이 씀 (1): ui:utils/ CanvasButtonUtils.ts

## useChangeSummary.ts
- 이 파일을 씀 (4): ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ useTestCaseResultTab.tsx; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (1): ui:rest/ changeSummaryAPI.ts

## useClipBoard.ts
- 이 파일을 씀 (4): ui:components/SettingsSso/SSOConfigurationForm/ SsoConfigurationFormArrayFieldTemplate.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/Form/JSONSchema/JSONSchemaTemplate/ WorkflowArrayFieldTemplate.tsx; ui:components/common/FormBuilderV1/fields/ CoreArrayField.tsx

## useCloseOnNavigation.ts
- 이 파일을 씀 (3): ui:components/ActivityFeed/ActivityFeedDrawer/ ActivityFeedDrawer.tsx; ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/activity-feed/ConversationDrawer/ ConversationDrawer.tsx

## useCodeMirrorEditor.ts
- 이 파일을 씀 (2): ui:components/Database/SchemaEditor/ CodeEditor.tsx, SchemaEditor.tsx
- 이 파일이 씀 (3): ui:interface/ codemirror.interface.ts; ui:utils/ CodeMirror.utils.ts, SchemaEditor.utils.ts

## useColumnSearch.ts
- 이 파일을 씀 (9): ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/Container/ContainerDataModel/ ContainerDataModel.tsx; ui:components/Dashboard/DashboardChartTable/ DashboardChartTable.tsx; ui:components/DriveService/Directory/DirectoryChildrenTable/ DirectoryChildrenTable.tsx; ui:components/DriveService/File/FileColumnsTable/ FileColumnsTable.tsx; ui:components/DriveService/Spreadsheet/WorkflowsTable/ WorkflowsTable.tsx; ui:components/DriveService/Worksheet/WorksheetColumnsTable/ WorksheetColumnsTable.tsx; ui:components/MlModel/MlModelDetail/ MlModelFeaturesList.tsx; ui:components/Pipeline/PipelineTaskTab/ PipelineTaskTab.tsx
- 이 파일이 씀 (3): ui:hooks/ useTableFilters.ts; ui:utils/ EntitySearchUtils.tsx, TablePureUtils.ts

## useCommentFormatBar.ts
- 이 파일을 씀 (1): ui:components/common/CommentComposer/ CommentComposer.tsx
- 이 파일이 씀 (2): ui:constants/ CommentComposer.constants.ts; ui:utils/ CommentComposerUtils.ts

## useCuratedAssets.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/CuratedAssetsSummaryWidget/ CuratedAssetRows.tsx, CuratedAssetsSummaryWidget.tsx
- 이 파일이 씀 (8): ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/ queryFilter.interface.ts; ui:rest/ miscAPI.ts, searchAPI.ts; ui:utils/ CuratedAssetsPureUtils.ts, ExplorePureUtils.ts, curatedRule.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useCursorPagedList.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsList.tsx, MarketplaceList.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:hooks/paging/ usePageSizeState.ts; ui:utils/ CursorPaging.utils.ts, PaginationUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ paging.json

## useCustomPages.ts
- 이 파일을 씀 (27): ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:components/Chart/ChartDetails/ ChartDetails.component.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.component.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/DriveService/Directory/ DirectoryDetails.tsx; ui:components/DriveService/File/ FileDetails.tsx; ui:components/DriveService/Spreadsheet/ SpreadsheetDetails.tsx; ui:components/DriveService/Worksheet/ WorksheetDetails.tsx; ui:components/Glossary/ GlossaryV1.component.tsx; ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx; ui:components/Pipeline/PipelineDetails/ PipelineDetails.component.tsx; ui:components/Topic/TopicDetails/ TopicDetails.component.tsx; ui:hooks/ useSidebarItems.ts; ui:pages/APICollectionPage/ APICollectionPage.tsx; ui:pages/ContainerPage/ ContainerPage.tsx; ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx; ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx; ui:pages/StoredProcedure/ StoredProcedurePage.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:pages/TagPage/ TagPage.tsx
- 이 파일이 씀 (3): ui:hooks/ useApplicationStore.ts; ui:rest/queries/ docStoreQuery.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (2): schema:system/ui/ page.json, uiCustomization.json

## useDataEstate.ts
- 이 파일을 씀 (4): ui:components/MyData/Widgets/Common/TopicWidget/ ConnectorBreakdown.tsx; ui:components/MyData/Widgets/DataEstateWidget/ DataEstateWidget.tsx; ui:hooks/ usePipelineStatus.ts, useTotalDataAssets.ts
- 이 파일이 씀 (8): ui:constants/ constants.ts; ui:enums/ DataInsight.enum.ts, entity.enum.ts, search.enum.ts; ui:rest/ DataInsightAPI.ts, miscAPI.ts; ui:utils/ DataAssetServiceUtils.tsx, ExplorePureUtils.ts

## useDataProducts.ts
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:enums/ search.enum.ts; ui:hooks/ useDomainOverview.ts; ui:rest/ dataProductAPI.ts, miscAPI.ts; ui:utils/ ExplorePureUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## useDataQualityDimensions.ts
- 이 파일을 씀 (2): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx
- 이 파일이 씀 (2): ui:constants/ constants.ts; ui:rest/ dataQualityDimensionAPI.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## useDataQualitySummary.ts
- 이 파일을 씀 (1): ui:components/MyData/Widgets/DataQualityWidget/ DataQualityWidget.tsx
- 이 파일이 씀 (4): ui:enums/ common.enum.ts; ui:rest/ testAPI.ts; ui:utils/ FeedUtilsPure.ts, dataQualityFilters.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useDomainOverview.ts
- 이 파일을 씀 (3): ui:components/MyData/Widgets/DataProductsOverviewWidget/ DataProductsOverviewWidget.tsx; ui:components/MyData/Widgets/DomainsOverviewWidget/ DomainsOverviewWidget.tsx; ui:hooks/ useDataProducts.ts
- 이 파일이 씀 (7): ui:constants/ constants.ts; ui:enums/ common.enum.ts, search.enum.ts; ui:rest/ domainAPI.ts, searchAPI.ts; ui:utils/ EntityNameUtils.ts, Fqn.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/domains/ domain.json

## useDomainStore.ts
- 이 파일을 씀 (36): ui:components/ActivityFeed/ActivityFeedProvider/ useFeedLists.ts; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/ContextCenter/UploadDocumentModal/ UploadDocumentModal.component.tsx; ui:components/DataProduct/hooks/ useDataProductCreateDrawer.tsx; ui:components/DomainListing/components/ DomainTreeView.tsx; ui:components/DomainListing/hooks/ useDomainListingData.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Explore/ExploreTree/ ExploreTree.tsx; ui:components/Glossary/hooks/ useGlossaryCreateDrawer.tsx; ui:components/IncidentManager/ useIncidentFilterOptions.ts, useIncidentList.ts; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/Metric/AddMetric/ useMetricCreateDrawer.tsx; ui:components/NavBar/ NavBar.tsx; ui:components/NotificationBox/ NotificationBox.component.tsx; ui:components/SearchedData/SearchEmptyState/ SearchEmptyState.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/common/DomainFilterChip/ DomainFilterChip.component.tsx; ui:components/common/DomainMismatchAlert/ DomainMismatchAlert.component.tsx; ui:components/common/DomainScopeControl/ DomainScopeControl.tsx; ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsView.tsx, useIncidentGroupBulkUpdate.ts, useIncidentGroupIncidents.ts, useIncidentGroups.ts; ui:hoc/ withDomainFilter.tsx; ui:hooks/ useApplicationStore.ts, useSwitchActiveDomain.ts; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx; ui:pages/TeamsPage/ AddTeamForm.tsx; ui:pages/governance/ai-registry/ AIRegistryPage.tsx, RegistryAssetSearch.tsx, RegistryFacet.tsx
- 이 파일이 씀 (2): ui:constants/ constants.ts; ui:interface/ store.interface.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## useDownloadProgressStore.ts
- 이 파일을 씀 (2): ui:hooks/ useEntityLogs.ts; ui:utils/IngestionLogs/ LogsUtils.ts

## useEditableSection.ts
- 이 파일을 씀 (4): ui:components/common/DataProductsSection/ DataProductsSection.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/common/TagsSection/ TagsSection.tsx; ui:components/common/TierSection/ TierSection.tsx

## useElementInView.ts
- 이 파일을 씀 (6): ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanelBody.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/activity-feed/ConversationDrawer/ ConversationDrawer.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx; ui:pages/KnowledgeCenterFilterPage/ KnowledgeCenterFilterPage.tsx

## useEntityApprovalTask.ts
- 이 파일이 씀 (1): ui:rest/ tasksAPI.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useEntityFeedCounts.ts
- 이 파일을 씀 (26): ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:components/Chart/ChartDetails/ ChartDetails.component.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/DriveService/Directory/ DirectoryDetails.tsx; ui:components/DriveService/File/ FileDetails.tsx; ui:components/DriveService/Spreadsheet/ SpreadsheetDetails.tsx; ui:components/DriveService/Worksheet/ WorksheetDetails.tsx; ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx; ui:components/Pipeline/PipelineDetails/ PipelineDetails.component.tsx; ui:components/Topic/TopicDetails/ TopicDetails.component.tsx; ui:pages/APICollectionPage/ APICollectionPage.tsx; ui:pages/ContainerPage/ ContainerPage.tsx; ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx; ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx; ui:pages/StoredProcedure/ StoredProcedurePage.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:pages/TagPage/ TagPage.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:interface/ feed.interface.ts; ui:utils/ FeedUtilsPure.ts, ToastUtils.ts

## useEntityFeedLink.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/activity-feed/ActivityFeed/ ActivityFeedTabLabel.tsx
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts; ui:hooks/ useFqn.ts; ui:utils/ EntityPureUtils.ts

## useEntityFields.ts
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ DataCompletenessForm.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:rest/ metadataTypeAPI.interface.ts, metadataTypeAPI.ts; ui:utils/ WorkflowConfigUtils.ts

## useEntityLogs.ts
- 이 파일을 씀 (1): ui:components/common/LogViewerModal/ LogsViewerModalContainer.tsx
- 이 파일이 씀 (15): ui:constants/ GlobalSettings.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useDownloadProgressStore.ts, useIngestionLogSource.ts, usePollingEffect.ts; ui:rest/ applicationAPI.ts, ingestionPipelineAPI.ts; ui:utils/ ContextCenterPureUtils.ts, EntityNameUtils.ts, SseStreamUtils.ts, ToastUtils.ts, logsPolling.ts; ui:utils/Export/ ExportUtils.ts; ui:utils/IngestionLogs/ LogsUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/applications/ app.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json

## useEntityRules.ts
- 이 파일을 씀 (23): ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/ContextCenter/DocumentsView/ DocumentGovernanceCard.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataContract/ContractDetailFormTab/ ContractDetailFormTab.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:components/Database/TableQueries/TableQueryRightPanel/ TableQueryRightPanel.component.tsx; ui:components/Entity/EntityRightPanel/ EntityRightPanel.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:components/Settings/Services/AddIngestion/IngestionOwnersField/ IngestionOwnersField.tsx; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsInfo.component.tsx; ui:components/common/DataProductsSection/ DataProductsSection.tsx; ui:components/common/DomainsSection/ DomainsSection.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/governance/ai-registry/ useRegistryReferences.ts; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:pages/TagsPage/ TagsForm.tsx; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (2): ui:context/RuleEnforcementProvider/ RuleEnforcementProvider.tsx; ui:enums/ entity.enum.ts

## useEntityTypeCustomProperties.ts
- 이 파일을 씀 (12): ui:components/DataAssets/EntityHeaderProperties/ useHeaderCustomProperties.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal/ AddCustomPropertiesWidgetTabContent.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesTabLayoutSection.tsx, CustomPropertiesWidgetSettingsForm.tsx, useCustomPropertiesWidgetItems.ts; ui:components/common/atoms/domain/ui/ useCustomizableListingColumns.tsx; ui:components/common/atoms/filters/ ListingCustomPropertyFilter.tsx; ui:hooks/discovery/personal-space/ useCustomPropertyEditor.ts
- 이 파일이 씀 (1): ui:rest/queries/ typeQuery.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## useExploreCache.ts
- 이 파일을 씀 (3): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:pages/ExplorePage/ ExplorePageV1.component.tsx; ui:utils/ ExploreUtils.tsx

## useFieldFocusManagement.ts
- 이 파일을 씀 (7): ui:components/Settings/Services/AddIngestion/ IngestionWorkflow.interface.ts; ui:interface/ service.interface.ts; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (1): ui:utils/ ServiceConnectionUtils.ts

## useFilePreviewContent.ts
- 이 파일을 씀 (1): ui:components/ContextCenter/DocumentsView/FilePreviewModal/ FilePreviewModal.tsx
- 이 파일이 씀 (2): ui:rest/ assetAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## useFirstLineEnd.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxPage/components/ TaskTitle.tsx

## useFirstLoginWelcome.ts
- 이 파일을 씀 (2): ui:components/MyData/WelcomeScreen/ WelcomeScreenGate.tsx; ui:pages/MyDataPage/ MyDataPage.component.tsx
- 이 파일이 씀 (5): ui:constants/ constants.ts; ui:context/RouteVisibilityProvider/ RouteVisibilityProvider.tsx; ui:hooks/ useApplicationStore.ts, useWelcomeStore.ts; ui:rest/ userAPI.ts

## useFormFieldDocs.ts
- 이 파일을 씀 (9): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestSuitePipelineFormDrawer.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ BrandUrlSettingsForm.tsx, EmailSettingsForm.tsx, LineageSettingsForm.tsx, LoginSettingsForm.tsx, ThemeSettingsForm.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx
- 이 파일이 씀 (1): ui:utils/DataQuality/ FormFieldDocs.ts

## useFqn.ts
- 이 파일을 씀 (139): ui:components/APIEndpoint/APIEndpointDetails/ APIEndpointDetails.tsx; ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/Alerts/AlertDetails/AlertDiagnosticInfo/ AlertDiagnosticInfoTab.tsx; ui:components/AppRouter/ EntityImportRouter.tsx; ui:components/BulkEditEntity/ BulkEditEntity.component.tsx; ui:components/Chart/ChartDetails/ ChartDetails.component.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/Container/ContainerChildren/ ContainerChildren.tsx; ui:components/Container/ContainerDataModel/ ContainerDataModel.tsx; ui:components/Container/ContainerWidget/ ContainerWidget.tsx; ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelDetails.component.tsx, DataModelsTable.tsx; ui:components/Dashboard/DataModel/DataModels/ModelTab/ ModelTab.component.tsx; ui:components/DataContract/ContractSchemaFormTab/ ContractScehmaFormTab.tsx; ui:components/DataContract/ContractTermOfService/ ContractTermsOfService.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/Database/Profiler/DataObservability/ DataObservabilityTab.tsx; ui:components/Database/Profiler/DataObservability/TabFilters/ TabFilters.tsx; ui:components/Database/Profiler/TableProfiler/ TableProfilerProvider.tsx; ui:components/Database/Profiler/TableProfiler/ColumnProfileTable/ ColumnProfileTable.tsx; ui:components/Database/Profiler/TableProfiler/TableProfilerChart/ TableProfilerChart.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Database/TableQueries/ QueryCard.tsx, TableQueries.tsx; ui:components/Database/TableQueries/QueryCardExtraOption/ QueryCardExtraOption.component.tsx; ui:components/Domain/DomainDetailPage/ DomainDetailPage.component.tsx; ui:components/Domain/DomainTabs/DataProductsTab/ DataProductsTab.component.tsx; ui:components/Domain/DomainVersion/ DomainVersion.component.tsx; ui:components/DriveService/Directory/ DirectoryDetails.tsx; ui:components/DriveService/Directory/DirectoryVersion/ DirectoryVersion.tsx; ui:components/DriveService/File/ FileDetails.tsx; ui:components/DriveService/Spreadsheet/ SpreadsheetDetails.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetVersion/ SpreadsheetVersion.tsx; ui:components/Entity/EntityLineage/ CustomControls.component.tsx; ui:components/Entity/EntityRightPanel/ EntityRightPanel.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx, MlModelFeaturesList.tsx; ui:components/MyData/CustomizableComponents/CustomizablePageHeader/ CustomizablePageHeader.tsx; ui:components/MyData/Widgets/CuratedAssetsWidget/AdvancedAssetsFilterField/ AdvancedAssetsFilterField.component.tsx; ui:components/Pipeline/PipelineTaskTab/ PipelineTaskTab.tsx; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:components/Settings/Applications/AppLiveIndexing/ AppLiveIndexing.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.component.tsx; ui:components/Settings/Persona/CustomizeUI/ CustomizeUI.tsx; ui:components/Settings/Services/AddIngestion/ AddIngestion.component.tsx; ui:components/Settings/Services/Ingestion/ Ingestion.component.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/Settings/Users/UserProfilePersona/ UserProfilePersona.component.tsx; ui:components/Suggestions/SuggestionsProvider/ SuggestionsProvider.tsx; ui:components/Topic/TopicDetails/ TopicDetails.component.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ WorkflowExecutionHistory.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/TestCaseStatusSummaryIndicator/ TestCaseStatusSummaryIndicator.component.tsx; ui:components/observability/Alerts/ AlertDetailsPage.tsx; ui:hooks/ useEntityFeedLink.ts; ui:hooks/observability/alerts/ useAlertDetailsData.ts, useAlertFormData.ts; ui:pages/APICollectionPage/ APICollectionPage.tsx, APICollectionVersionPage.tsx, APIEndpointsTab.tsx; ui:pages/APIEndpointPage/ APIEndpointPage.tsx; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/AddObservabilityPage/hooks/ useAlertFormAccess.ts; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/AppInstall/ AppInstall.component.tsx; ui:pages/BotDetailsPage/ BotDetailsPage.tsx; ui:pages/ChartDetailsPage/ ChartDetailsPage.component.tsx; ui:pages/ClassificationVersionPage/ ClassificationVersionPage.tsx; ui:pages/ContainerPage/ ContainerPage.tsx; ui:pages/ContextCenterPage/ContextCenterAIContextPage/ ContextCenterAIContextDetailPage.tsx; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/CustomizablePage/ CustomizablePage.tsx; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.tsx; ui:pages/DashboardDetailsPage/ DashboardDetailsPage.component.tsx; ui:pages/DataContractRedirectPage/ DataContractRedirectPage.tsx; ui:pages/DataModelPage/ DataModelPage.component.tsx; ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx, SchemaTablesTab.tsx; ui:pages/DatabaseSchemaVersionPage/ DatabaseSchemaVersionPage.tsx; ui:pages/DatabaseVersionPage/ DatabaseVersionPage.tsx; ui:pages/DirectoryDetailsPage/ DirectoryDetailsPage.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:pages/EntityVersionPage/ EntityVersionPage.component.tsx; ui:pages/FileDetailsPage/ FileDetailsPage.tsx; ui:pages/Glossary/GlossaryLeftPanel/ GlossaryLeftPanel.component.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx; ui:pages/KPIPage/ EditKPIPage.tsx; ui:pages/MetricsPage/MetricDetailsPage/ MetricDetailsPage.tsx; ui:pages/MlModelPage/ MlModelPage.component.tsx; ui:pages/Persona/PersonaDetailsPage/ PersonaDetailsPage.tsx; ui:pages/PipelineDetails/ PipelineDetailsPage.component.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:pages/PoliciesPage/PoliciesDetailPage/ AddRulePage.tsx, EditRulePage.tsx, PoliciesDetailPage.tsx; ui:pages/QueryPage/ QueryPage.component.tsx; ui:pages/RolesPage/RolesDetailPage/ RolesDetailPage.tsx; ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx; ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTab/ SearchIndexFieldsTab.tsx; ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable/ SearchIndexFieldsTable.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionMainTabContent.tsx, ServiceVersionPage.tsx; ui:pages/SpreadsheetDetailsPage/ SpreadsheetDetailsPage.tsx; ui:pages/StoredProcedure/ StoredProcedurePage.tsx, StoredProcedureTab.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:pages/TagPage/ TagPage.tsx; ui:pages/TagsPage/ TagsPage.tsx; ui:pages/TasksPage/RequestDescriptionPage/ RequestDescriptionPage.tsx; ui:pages/TasksPage/RequestTagPage/ RequestTagPage.tsx; ui:pages/TasksPage/UpdateDescriptionPage/ UpdateDescriptionPage.tsx; ui:pages/TasksPage/UpdateTagPage/ UpdateTagPage.tsx; ui:pages/TeamsPage/ TeamsPage.tsx; ui:pages/TeamsPage/ImportTeamsPage/ ImportTeamsPage.tsx; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx; ui:pages/TestSuiteIngestionRedirect/ TestSuiteIngestionRedirect.tsx; ui:pages/TopicDetails/ TopicDetailsPage.component.tsx; ui:pages/UserPage/ UserPage.component.tsx; ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx; ui:pages/WorksheetDetailsPage/ WorksheetDetailsPage.tsx; ui:pages/data-contract/DataContractVersionPage/ DataContractVersionPage.tsx
- 이 파일이 씀 (2): ui:utils/ EntityUtilClassBase.ts, useRequiredParams.ts

## useFqnDeepLink.ts
- 이 파일을 씀 (8): ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/Container/ContainerDataModel/ ContainerDataModel.tsx; ui:components/Dashboard/DataModel/DataModels/ModelTab/ ModelTab.component.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/MlModel/MlModelDetail/ MlModelFeaturesList.tsx; ui:components/Pipeline/PipelineTaskTab/ PipelineTaskTab.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable/ SearchIndexFieldsTable.tsx
- 이 파일이 씀 (1): ui:utils/ TablePureUtils.ts

## useGridEditController.ts
- 이 파일을 씀 (2): ui:components/Domain/AddDomainForm/ AddDomainFormExtensionFields.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx
- 이 파일이 씀 (1): ui:utils/CSV/ GridRowsUtils.ts

## useGridLayoutDirection.ts
- 이 파일을 씀 (9): ui:components/Customization/CustomizeTabWidget/ CustomizeTabWidget.tsx; ui:components/Customization/GenericTab/ GenericTab.tsx, LeftPanelContainer.tsx; ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage/ CustomiseGlossaryTermDetailPage.tsx; ui:components/MyData/CustomizableComponents/CustomizeMyData/ CustomizeMyData.tsx; ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ MarketplaceEditor.tsx; ui:pages/CustomizableDataMarketplacePage/ CustomizableDataMarketplacePage.tsx; ui:pages/CustomizeDetailsPage/ CustomizeDetailsPage.tsx
- 이 파일이 씀 (1): ui:utils/i18next/ i18nextUtil.ts

## useImage.assets.ts
- 이 파일을 씀 (1): ui:hooks/ useImage.ts

## useImage.ts
- 이 파일을 씀 (2): ui:components/ActivityFeed/Reactions/ Emoji.tsx, Reaction.tsx
- 이 파일이 씀 (1): ui:hooks/ useImage.assets.ts

## useIncidentHistory.ts
- 이 파일을 씀 (5): ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/Entity/Task/TaskTabIncidentManagerHeader/ TasktabIncidentManagerHeaderNewFromTask.tsx; ui:components/discovery/personal-space/InboxPage/ useTaskAboutEntity.ts
- 이 파일이 씀 (4): ui:constants/ constants.ts; ui:rest/ incidentManagerAPI.ts, tasksAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## useIngestionLogSource.ts
- 이 파일을 씀 (2): ui:components/ServiceAgents/hooks/ useAgentLogs.ts; ui:hooks/ useEntityLogs.ts
- 이 파일이 씀 (5): ui:hooks/ useLogStream.ts, usePaginatedLiveLog.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ IngestionLogsUtils.ts, SseStreamUtils.ts
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json, logStreamEvent.json

## useIsTextClamped.ts
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryTermBadges/ GlossaryTermBadges.tsx; ui:components/LineageTable/ LineageTableDescription.tsx; ui:components/discovery/personal-space/InboxPage/components/ ClampedText.tsx

## useKpiProgress.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/Common/TopicWidget/ KpiProgressRow.tsx; ui:components/MyData/Widgets/KpiProgressWidget/ KpiProgressWidget.tsx
- 이 파일이 씀 (3): ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:rest/ KpiAPI.ts
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json

## useLifecycleRequests.ts
- 이 파일을 씀 (7): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts, DataAssetsHeader.utils.ts; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Entity/EntityStatusBadge/ useLifecycleManageMenu.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx
- 이 파일이 씀 (6): ui:hooks/ useApplicationStore.ts; ui:rest/ metadataTypeAPI.ts, tasksAPI.ts; ui:utils/ EntityPureUtils.ts, FeedUtilsPure.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## useLineageEdgeColors.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx
- 이 파일이 씀 (3): ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:utils/ EdgeStyleUtils.ts; ui:utils/common/ cssColor.utils.ts

## useLineageStore.ts
- 이 파일을 씀 (29): ui:components/Entity/EntityLineage/ CanvasEdgeRenderer.component.tsx, CustomControls.component.tsx, CustomNode.utils.tsx, CustomNodeV1.component.tsx, LineageNodeLabelV1.tsx; ui:components/Entity/EntityLineage/ArchitectureLayerLegend/ ArchitectureLayerLegend.tsx; ui:components/Entity/EntityLineage/LineageControlButtons/ LineageControlButtons.tsx; ui:components/Entity/EntityLineage/LineageLayers/ LineageLayers.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Entity/EntityLineage/NodeChildren/ NodeChildren.component.tsx, VirtualColumnList.component.tsx; ui:components/Lineage/EntityLineageCanvas/ EntityLineageCanvas.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/Lineage/LineageExportButton/ LineageExportButton.tsx; ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:components/Lineage/LineageOverlays/ LineageOverlays.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:hooks/ useAppConfigurations.ts, useCanvasEdgeRenderer.ts; ui:hooks/lineage/ useArchitectureLayerBands.ts, useArchitectureLayers.ts; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:utils/ CanvasUtils.ts; ui:utils/Lineage/ architectureLayerCanvas.utils.ts; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts; ui:utils/Lineage/handlers/ columnInteractions.ts, edgeMutations.ts, exportHandler.ts, nodeMutations.ts
- 이 파일이 씀 (6): ui:constants/ Lineage.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/lineage/ types.ts; ui:interface/ lineage.interface.ts, quickFilter.interface.ts, source.interface.ts
- 쓰는 스키마 (2): schema:api/lineage/ lineageScene.json; schema:settings/ settings.json

## useLinkedTaskSelection.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedList/ TaskListV1.component.tsx
- 이 파일이 씀 (2): ui:rest/ tasksAPI.ts; ui:utils/ TaskListPureUtils.ts

## useLogStream.ts
- 이 파일을 씀 (2): ui:components/common/LogViewerModal/ useLogStream.ts; ui:hooks/ useIngestionLogSource.ts
- 이 파일이 씀 (4): ui:utils/ HistoryUtils.ts, SseStreamUtils.ts, StringUtils.ts, SwTokenStorageUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ logStreamEvent.json

## useLogsModal.tsx
- 이 파일을 씀 (3): ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActions.tsx; ui:components/common/LogViewerModal/ LogsViewerModalContainer.tsx
- 이 파일이 씀 (1): ui:components/common/LogViewerModal/ LogsViewerModalContainer.tsx

## useMapBasedNodesEdges.ts
- 이 파일을 씀 (1): ui:components/Lineage/Lineage/ Lineage.tsx
- 이 파일이 씀 (1): ui:utils/ EntityLineageEdgeUtils.ts

## useMarketplaceRecentSearches.ts
- 이 파일을 씀 (1): ui:components/DataMarketplace/MarketplaceSearchBar/ MarketplaceSearchBar.component.tsx
- 이 파일이 씀 (2): ui:hooks/ useApplicationStore.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts

## useMarketplaceStore.ts
- 이 파일을 씀 (15): ui:components/DataMarketplace/MarketplaceDataProductsWidget/ MarketplaceDataProductsWidget.component.tsx; ui:components/DataMarketplace/MarketplaceDomainsWidget/ MarketplaceDomainsWidget.component.tsx; ui:components/DataMarketplace/MarketplaceSearchResults/ MarketplaceSearchResults.component.tsx; ui:components/DataProduct/ DataProductListPage.tsx; ui:components/DataProduct/hooks/ useDataProductListingData.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx; ui:components/Domain/DomainDetailPage/ DomainDetailPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Domain/SubDomainsTable/hooks/ useSubdomainListingData.tsx; ui:components/DomainListing/ DomainListPage.tsx; ui:components/DomainListing/hooks/ useDomainListingData.tsx; ui:pages/CustomizableDataProductPage/ CustomizableDataProductPage.tsx; ui:utils/ RouterUtils.ts, TaskEntityFetchUtils.ts
- 이 파일이 씀 (1): ui:constants/ constants.ts

## useMetricHierarchy.ts
- 이 파일을 씀 (1): ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx
- 이 파일이 씀 (6): ui:constants/ Metric.constants.ts; ui:enums/ entity.enum.ts; ui:rest/ metricGroupsAPI.ts, metricsAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/MetricEntityUtils/ MetricHierarchyUtils.ts
- 쓰는 스키마 (3): schema:api/data/ metricHierarchyItem.json; schema:entity/data/ metricGroup.json; schema:type/ paging.json

## useMetricLinkedAssets.ts
- 이 파일을 씀 (1): ui:components/Metric/MetricDetails/ MetricDetails.tsx
- 이 파일이 씀 (2): ui:hooks/ useMetricObservabilitySummaries.ts; ui:rest/ metricTabsAPI.ts

## useMetricObservabilitySummaries.ts
- 이 파일을 씀 (3): ui:components/Metric/MetricListHealth/ MetricListHealth.tsx; ui:hooks/ useMetricLinkedAssets.ts; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx
- 이 파일이 씀 (1): ui:rest/ metricsAPI.ts
- 쓰는 스키마 (1): schema:api/data/ metricObservability.json

## useMyTasks.ts
- 이 파일을 씀 (4): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx, useBulkResolveTasks.ts; ui:components/discovery/personal-space/InboxPage/ useTaskQueue.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPage.tsx
- 이 파일이 씀 (2): ui:rest/ tasksAPI.ts; ui:utils/ myTaskBuckets.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useNameSort.ts
- 이 파일을 씀 (10): ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx; ui:components/Dashboard/DataModel/DataModels/ModelTab/ ModelTab.component.tsx; ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/DriveService/File/FilesTable/ FilesTable.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetsTable/ SpreadsheetsTable.tsx; ui:components/Pipeline/PipelineTaskTab/ PipelineTaskTab.tsx; ui:pages/APICollectionPage/ APIEndpointsTab.tsx; ui:pages/DatabaseSchemaPage/ SchemaTablesTab.tsx; ui:pages/ServiceDetailsPage/ ServiceMainTabContent.tsx; ui:pages/StoredProcedure/ StoredProcedureTab.tsx
- 이 파일이 씀 (2): ui:hooks/ useTableFilters.ts; ui:utils/ EntitySortUtils.ts

## useNlqSearchToggle.ts
- 이 파일을 씀 (5): ui:components/DataMarketplace/MarketplaceSearchBar/ MarketplaceSearchBar.component.tsx; ui:components/DataMarketplace/MarketplaceSearchInput/ MarketplaceSearchInput.component.tsx; ui:components/GlobalSearchBar/ GlobalSearchBar.tsx; ui:components/discovery/explore/ExploreHeader/ ExploreSearchCard.tsx; ui:components/platform/ai-shell/GlobalSearch/ useGlobalSearchNlq.ts
- 이 파일이 씀 (2): ui:hooks/ useSearchStore.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts

## useOwnedAndFollowed.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/Common/TopicWidget/ TrackedAssetList.tsx; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ searchAPI.ts; ui:utils/ SearchPureUtils.ts

## usePageScrollPane.ts
- 이 파일을 씀 (1): ui:components/activity-feed/ActivityFeed/ ActivityFeed.tsx

## usePaginatedLiveLog.ts
- 이 파일을 씀 (1): ui:hooks/ useIngestionLogSource.ts
- 이 파일이 씀 (2): ui:hooks/ usePollingEffect.ts; ui:utils/ ToastUtils.ts

## usePersonaUsersField.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaAddForm.tsx
- 이 파일이 씀 (10): ui-core:components/application/form-field/ form-field.types.ts; ui-core:components/base/avatar/ avatar.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ useSearchPicker.ts; ui:rest/ searchAPI.ts; ui:utils/ ColorUtils.ts, EntityNameUtils.ts, SearchPureUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## usePersonalSpaceStore.ts
- 이 파일을 씀 (15): ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.constants.ts, YoursAndFollowedWidget.tsx; ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/discovery/personal-space/InboxPage/ InboxContent.tsx; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx; ui:components/discovery/personal-space/MyData/ MyData.tsx; ui:components/discovery/personal-space/PersonaFullscreenPortal/ PersonaFullscreenPortal.tsx; ui:components/discovery/personal-space/PersonalSpaceModal/ PersonalSpaceModal.tsx; ui:components/discovery/personal-space/Profile/ ProfilePage.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx; ui:hooks/ useSettingsModalHost.ts, useUnreadInboxActivity.ts; ui:hooks/discovery/personal-space/ useUnsavedExitGuard.ts; ui:pages/platform/settings/SystemAnnouncementFormPage/ SystemAnnouncementFormPage.tsx
- 이 파일이 씀 (1): ui:interface/ inbox.interface.ts

## usePipelineStatus.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/PipelineStatusWidget/ PipelineStatusRow.tsx, PipelineStatusWidget.tsx
- 이 파일이 씀 (2): ui:hooks/ useDataEstate.ts; ui:rest/ pipelineAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ pipeline.json; schema:type/ pipelineSummary.json

## usePollingEffect.ts
- 이 파일을 씀 (2): ui:hooks/ useEntityLogs.ts, usePaginatedLiveLog.ts

## useProductTourStore.ts
- 이 파일을 씀 (5): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/MyData/WelcomeScreen/ WelcomeScreen.component.tsx; ui:components/ProductTour/ ProductTour.tsx, ProductTourModal.tsx; ui:constants/ Navbar.constants.ts

## usePubSub.ts
- 이 파일을 씀 (7): ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Suggestions/SuggestionsProvider/ SuggestionsProvider.tsx; ui:pages/DirectoryDetailsPage/ DirectoryDetailsPage.tsx; ui:pages/FileDetailsPage/ FileDetailsPage.tsx; ui:pages/SpreadsheetDetailsPage/ SpreadsheetDetailsPage.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:pages/WorksheetDetailsPage/ WorksheetDetailsPage.tsx

## useQuickFilterLabels.ts
- 이 파일을 씀 (2): ui:components/ExploreV1/ ExploreV1.component.tsx; ui:components/common/atoms/compositions/ useListingData.tsx
- 이 파일이 씀 (4): ui:enums/ search.enum.ts; ui:interface/ quickFilter.interface.ts; ui:utils/ AdvancedSearchPureUtils.ts, ExploreUtils.tsx

## useRailPager.ts
- 이 파일을 씀 (4): ui:components/MyData/HomeLandingPage/ AnnouncementsRail.tsx, CriticalAnnouncements.tsx, RailPager.constants.ts, RailPager.tsx

## useRoleSearch.ts
- 이 파일을 씀 (7): ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/Settings/Users/UsersProfile/UserProfileRoles/ UserProfileRoles.component.tsx; ui:components/common/RolesCard/ RolesCard.component.tsx; ui:components/discovery/personal-space/Profile/components/ RolesRow.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotDetailPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersCreateUserForm.tsx; ui:components/platform/settings/RoleNameSelect/ RoleNameSelect.tsx
- 이 파일이 씀 (3): ui:hooks/ useSearchPicker.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ role.json

## useRouterHref.ts
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedApp.tsx

## useRovingFocus.ts
- 이 파일을 씀 (1): ui:components/common/SelectableList/ SelectableList.component.tsx

## useScheduleDescriptionTexts.ts
- 이 파일을 씀 (2): ui:components/ServiceAgents/components/ AgentCard.component.tsx; ui:utils/ IngestionListTableUtils.tsx
- 이 파일이 씀 (1): ui:utils/date-time/ DateTimeUtils.ts

## useScrollToElement.ts
- 이 파일을 씀 (5): ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/Container/ContainerDataModel/ ContainerDataModel.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable/ SearchIndexFieldsTable.tsx

## useSearchPicker.ts
- 이 파일을 씀 (11): ui:components/Domain/AddDomainForm/ AddDomainFormExtensionFields.tsx; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/Metric/AddMetric/ useMetricOptions.ts; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskAssigneeSelect.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogFilters.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotDetailPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersCreateUserForm.tsx; ui:hooks/ usePersonaUsersField.tsx, useRoleSearch.ts
- 이 파일이 씀 (1): ui:hooks/common/ useDebouncedValue.ts

## useSearchStore.ts
- 이 파일을 씀 (6): ui:components/DataMarketplace/MarketplaceSearchResults/ useMarketplaceEntitySearch.ts; ui:components/Explore/ ExploreQuickFilters.tsx; ui:components/common/atoms/compositions/ useListingData.tsx; ui:hooks/ useAppConfigurations.ts, useNlqSearchToggle.ts; ui:pages/ExplorePage/ ExplorePageV1.component.tsx
- 이 파일이 씀 (1): ui:rest/ searchAPI.ts

## useSeedFirstFieldDoc.ts
- 이 파일을 씀 (2): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestSuitePipelineFormFields.tsx
- 이 파일이 씀 (1): ui-core:components/application/form-field/ field-doc-context.tsx

## useSettingsHash.ts
- 이 파일을 씀 (34): ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/discovery/personal-space/PersonaFullscreenPortal/ PersonaFullscreenPortal.tsx; ui:components/discovery/personal-space/PersonalSpaceModal/ PersonalSpaceModal.tsx; ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx, ProfilePage.tsx, ProfileTabPanel.tsx; ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesSection.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogsPanel.tsx, AccessControlPanel.tsx, AccessControlPoliciesPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx, AccessControlRolesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, ApplicationsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsListPanel.tsx, BotsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersOnlineUsersPanel.tsx, MembersPanel.tsx, MembersTeamDetail.tsx, MembersUserDetailBanners.tsx, MembersUsersPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx, NotificationAlertsPanel.tsx, NotificationPanel.tsx, NotificationRecentEvents.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasLanding.tsx, PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx; ui:components/platform/ai-shell/ AppShell.tsx; ui:hooks/ useSettingsModalHost.ts
- 이 파일이 씀 (3): ui:constants/ Profile.constants.ts, constants.ts; ui:hooks/paging/ useSavedPageSize.ts

## useSettingsLinkInterceptor.ts
- 이 파일을 씀 (1): ui:hooks/ useSettingsModalHost.ts
- 이 파일이 씀 (1): ui:utils/ SettingsModalLinkUtils.ts

## useSettingsModalHost.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/ AppShell.tsx
- 이 파일이 씀 (3): ui:hooks/ usePersonalSpaceStore.ts, useSettingsHash.ts, useSettingsLinkInterceptor.ts

## useSidebarItems.ts
- 이 파일을 씀 (1): ui:components/MyData/LeftSidebar/ LeftSidebar.component.tsx
- 이 파일이 씀 (3): ui:context/ApplicationsProvider/ ApplicationsContext.ts; ui:hooks/ useCustomPages.ts; ui:utils/CustomizaNavigation/ CustomizeNavigation.ts

## useSparqlQueryLibrary.ts
- 이 파일을 씀 (1): ui:components/SparqlQueryConsole/ SparqlQueryConsole.component.tsx
- 이 파일이 씀 (2): ui:rest/ rdfAPI.ts; ui:utils/ ToastUtils.ts

## useStagedPickerValue.ts
- 이 파일을 씀 (2): ui:pages/AuditLogsPage/ AuditLogsPage.tsx; ui:pages/KPIPage/ KPIFormFields.tsx

## useSwitchActiveDomain.ts
- 이 파일을 씀 (4): ui:components/NavBar/ NavBar.tsx; ui:components/common/DomainFilterChip/ DomainFilterChip.component.tsx; ui:components/common/DomainMismatchAlert/ DomainMismatchAlert.component.tsx; ui:components/common/DomainScopeControl/ DomainScopeControl.tsx
- 이 파일이 씀 (5): ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts; ui:rest/ userAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## useSyncedListData.ts
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TriggerConfigSection.tsx, TriggeringBotsSection.tsx
- 이 파일이 씀 (1): ui-core:components/base/select/ select.tsx

## useTableFilters.ts
- 이 파일을 씀 (23): ui:components/Dashboard/DashboardChartTable/ DashboardChartTable.tsx; ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx; ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/DriveService/File/FilesTable/ FilesTable.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetsTable/ SpreadsheetsTable.tsx; ui:components/Pipeline/Execution/ Execution.component.tsx; ui:components/Settings/Services/ Services.tsx; ui:components/Settings/Services/Ingestion/IngestionPipelineList/ IngestionPipelineList.component.tsx; ui:components/TestLibrary/TestDefinitionList/ useTestDefinitionFilters.ts; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx, useServiceDriveAssets.ts; ui:hooks/ useColumnSearch.ts, useNameSort.ts; ui:hooks/paging/ usePaging.ts; ui:pages/APICollectionPage/ APICollectionPage.tsx, APIEndpointsTab.tsx; ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx, SchemaTablesTab.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:pages/StoredProcedure/ StoredProcedureTab.tsx; ui:pages/UserListPage/ UserListPageV1.tsx
- 이 파일이 씀 (2): ui:hooks/LocationSearch/ useLocationSearch.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts

## useThemeCssVariables.ts
- 이 파일을 씀 (1): ui:/ AppRoot.tsx
- 이 파일이 씀 (3): ui:constants/ Appearance.constants.ts; ui:hooks/ useApplicationStore.ts; ui:styles/ colorPallet.ts

## useTotalDataAssets.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/TotalDataAssetsWidget/ AssetTypeRows.tsx, TotalDataAssetsWidget.tsx
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:enums/ DataInsight.enum.ts, search.enum.ts; ui:hooks/ useDataEstate.ts; ui:rest/ miscAPI.ts; ui:utils/ ExplorePureUtils.ts
- 쓰는 스키마 (1): schema:dataInsight/custom/ dataAssetType.json

## useTreeTagFilter.ts
- 이 파일을 씀 (9): ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/Container/ContainerDataModel/ ContainerDataModel.tsx; ui:components/Dashboard/DashboardChartTable/ DashboardChartTable.tsx; ui:components/Dashboard/DataModel/DataModels/ModelTab/ ModelTab.component.tsx; ui:components/DriveService/File/FileColumnsTable/ FileColumnsTable.tsx; ui:components/DriveService/Worksheet/WorksheetColumnsTable/ WorksheetColumnsTable.tsx; ui:components/Pipeline/PipelineTaskTab/ PipelineTaskTab.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable/ SearchIndexFieldsTable.tsx
- 이 파일이 씀 (3): ui:constants/ TableKeys.constants.ts; ui:interface/ table.interface.ts; ui:utils/TableTags/ TableTags.utils.tsx

## useUnreadInboxActivity.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/InboxIconButton/ InboxIconButton.tsx
- 이 파일이 씀 (5): ui:constants/ Inbox.constants.ts; ui:hooks/ useApplicationStore.ts, usePersonalSpaceStore.ts; ui:rest/ conversationsAPI.ts; ui:utils/tasks/ TaskMentions.utils.ts
- 쓰는 스키마 (1): schema:type/ conversationFilterType.json

## useVisitedTabs.ts
- 이 파일을 씀 (5): ui:components/ActivityFeed/ActivityThreadPanel/ ActivityThreadPanel.tsx; ui:components/DataContract/AddDataContract/ AddDataContract.tsx; ui:components/MyData/CustomizableComponents/AddWidgetModal/ AddWidgetModal.tsx; ui:pages/AlertDetailsPage/components/ AlertDetailsContent.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx

## useWelcomeStore.ts
- 이 파일을 씀 (1): ui:hooks/ useFirstLoginWelcome.ts

## useWorkflowActions.ts
- 이 파일을 씀 (1): ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (9): ui:contexts/ WorkflowModeContext.tsx; ui:hooks/ useApprovalEnforcedEntityTypesStore.ts, useWorkflowEdgeManagement.ts; ui:interface/ workflow-builder-components.interface.ts; ui:rest/ workflowDefinitionsAPI.ts; ui:services/ WorkflowValidationService.ts; ui:utils/ NodeUtils.ts, ToastUtils.ts, WorkflowRouterUtils.ts
- 쓰는 스키마 (1): schema:governance/workflows/elements/ nodeSubType.json

## useWorkflowEdgeManagement.ts
- 이 파일을 씀 (1): ui:hooks/ useWorkflowActions.ts
- 이 파일이 씀 (1): ui:utils/ WorkflowEdgeTheme.ts

## useWorkflowHistory.ts
- 이 파일을 씀 (1): ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx

## useWorkflowLogic.ts
- 이 파일을 씀 (1): ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx
- 이 파일이 씀 (7): ui:hooks/ useWorkflowState.ts, useWorkflowStore.ts; ui:rest/ workflowDefinitionsAPI.ts; ui:utils/ NodeUtils.ts, WorkflowClassBase.ts, WorkflowLayout.ts, WorkflowSerializer.ts
- 쓰는 스키마 (1): schema:governance/workflows/elements/ nodeType.json

## useWorkflowMode.ts
- 이 파일을 씀 (1): ui:contexts/ WorkflowModeContext.tsx
- 이 파일이 씀 (2): ui:utils/ WorkflowClassBase.ts, WorkflowConfigUtils.ts
- 쓰는 스키마 (1): schema:governance/workflows/ workflowDefinition.json

## useWorkflowNavigationBlock.ts
- 이 파일을 씀 (1): ui:pages/WorkflowDefinitions/WorkflowBuilder/ WorkflowBuilder.tsx

## useWorkflowState.ts
- 이 파일을 씀 (1): ui:hooks/ useWorkflowLogic.ts
- 이 파일이 씀 (1): ui:interface/ workflow-builder-components.interface.ts
- 쓰는 스키마 (2): schema:governance/workflows/ workflowDefinition.json; schema:governance/workflows/elements/ nodeType.json

## useWorkflowStore.ts
- 이 파일을 씀 (1): ui:hooks/ useWorkflowLogic.ts
- 이 파일이 씀 (1): ui:interface/ workflow-store.interface.ts
