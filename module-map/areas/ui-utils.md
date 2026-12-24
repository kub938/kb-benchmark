# 영역: ui-utils

UI 전반에서 쓰는 공용 유틸 함수 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:utils
UI 공용 유틸리티. 엔티티·리니지·검색·피드·용어집·데이터 인사이트·인증 헬퍼와 각 페이지의 ClassBase 클래스를 둔다.
- 이 영역의 파일 342개 (폴더 전체 344개): APIServiceUtils.ts, APIUtils.ts, AdvancedSearchClassBase.ts, AdvancedSearchPureUtils.ts, AdvancedSearchUtils.tsx, AgentsProgressPureUtils.ts, AgentsStatusWidgetPureUtils.ts, AgentsStatusWidgetUtils.tsx, AlertsClassBase.interface.ts, AlertsClassBase.ts, AnnouncementsUtils.ts, ApplicationRoutesClassBase.ts, ApplicationUtils.tsx, AsyncUtils.ts, AuditLogUtils.ts, BlockEditorExtensionsClassBase.ts, BlockEditorFileUtils.ts, BlockEditorPureUtils.ts, BlockEditorUtils.ts, BootstrapRequestCache.ts, BotsUtils.tsx, BrowserNotificationUtils.ts, CanvasButtonUtils.ts, CanvasUtils.ts, ChartDetailsClassBase.ts, ChartDetailsUtils.tsx, ChartUtils.tsx, ClassificationPureUtils.ts, ClassificationUtils.tsx, CodeMirror.utils.ts, ColorUtils.ts, ColumnUpdateUtils.interface.ts, ColumnUpdateUtils.ts, CommentComposerUtils.ts, ConnectionsRouterClassBase.ts, ContainerDetailPureUtils.ts, ContainerDetailUtils.tsx, ContainerDetailsClassBase.ts, ContextCenterClassBase.ts, ContextCenterPureUtils.ts, ContextCenterQueryKeys.ts, CoreObjectFieldTemplateUtils.ts, CoverImageUploadUtils.tsx, CredentialFileField.utils.ts, CronExpressionUtils.ts, CronUtils.ts, CuratedAssetsPureUtils.ts, CuratedAssetsUtils.tsx, CursorPaging.utils.ts, CustomProperty.utils.ts, CustomizableLandingPagePureUtils.ts, CustomizableLandingPageUtils.tsx, CustomizeColumnUtils.tsx, CustomizeMyDataPageClassBase.ts, CustomizeMyDataPageImageUtils.ts, CustomizeMyDataPageWidgetUtils.tsx, DashboardDataModelClassBase.ts, DashboardDataModelUtils.tsx, DashboardDetailsClassBase.ts, DashboardDetailsUtils.tsx, DashboardServiceUtils.ts, DataAssetServiceUtils.tsx, DataAssetSummaryPanelPureUtils.ts, DataAssetSummaryPanelUtils.tsx, DataAssetsHeader.utils.tsx, DataAssetsVersionHeaderUtils.tsx, DataInsightChartUtils.tsx, DataInsightPureUtils.ts, DataInsightUtils.tsx, DataModelsUtils.ts, DataProductPureUtils.ts, DataProductUtils.tsx, DataQualityDimensionUtils.ts, DatabaseSchemaClassBase.ts, DatabaseSchemaDetailsUtils.tsx, DatabaseSchemaDropdownOptions.tsx, DatabaseSchemaTabsUtils.tsx, DatabaseServicePureUtils.ts, DatabaseServiceUtils.tsx, DatasetDetailsUtils.ts, DatePickerMenuUtils.tsx, DirectoryClassBase.ts, DirectoryDetailsUtils.tsx, DocumentationLinksClassBase.ts, DomainFilterUtils.ts, DomainRestrictionUtils.ts, DomainSyncUtils.ts, DomainUtils.tsx, DriveServiceUtils.ts, EdgeMidpointUtils.ts, EdgeStyleUtils.ts, EmailConfigUtils.ts, EntityBreadcrumbIconUtils.tsx, EntityBreadcrumbPureUtils.ts, EntityByFqnUtils.ts, EntityColumnUtils.tsx, EntityDataBreadcrumbUtils.ts, EntityDetailComponentUtils.tsx, EntityDiffPureUtils.ts, EntityDiffUtils.tsx, EntityDisplayPureUtils.tsx, EntityDisplayUtils.tsx, EntityGovernanceBreadcrumbUtils.ts, EntityHeaderProperties.utils.ts, EntityIconUtils.tsx, EntityLineageEdgeUtils.ts, EntityLineageLayoutUtils.ts, EntityLineageNodeUtils.ts, EntityLineagePureUtils.ts, EntityLink.ts, EntityLinkUtils.ts, EntityNameUtils.ts, EntityPermissionUtils.ts, EntityPureUtils.ts, EntityReferenceUtils.ts, EntityRightPanelClassBase.ts, EntitySearchUtils.tsx, EntityServiceBreadcrumbUtils.ts, EntityServiceIconUtils.tsx, EntitySortUtils.ts, EntityStatusUtils.ts, EntitySummaryPanelPureUtils.ts, EntitySummaryPanelPureUtilsV1.ts, EntitySummaryPanelUtils.tsx, EntitySummaryPanelUtilsV1.interface.ts, EntitySummaryPanelUtilsV1.tsx, EntityUpdateUtils.ts, EntityUtilClassBase.ts, EntityUtils.interface.ts, EntityValidationUtils.ts, EntityVersionClassBase.ts, EntityVersionUtils.interface.ts, EntityVersionUtils.tsx, EntityVersionUtilsPure.ts, EntityVoteUtils.ts, EnvironmentUtils.ts, ExplorePureUtils.ts, ExploreUtils.tsx, ExportUtilClassBase.ts, ExtensionPointRegistry.ts, ExtensionPointTypes.ts, FeedElementUtils.tsx, FeedUtils.tsx, FeedUtilsPure.ts, FileClassBase.ts, FileDetailsUtils.tsx, FilterQueryUtils.ts, FormDrawerUtils.ts, Fqn.ts, FqnUtils.ts, GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, GlossaryPureUtils.ts, GlossaryUtils.tsx, HistoryUtils.ts, IconUtils.tsx, IngestionConfigUtils.ts, IngestionListTableUtils.tsx, IngestionLogsUtils.ts, IngestionUtils.tsx, IngestionWorkflowUtils.ts, IntakeFormExtensionUtils.ts, IntakeFormUtils.ts, InteractiveTargetUtils.ts, JSONLogicSearchClassBase.ts, JSONSchemaFormUtils.ts, KeyboardUtil.ts, KnowledgeComponentUtils.tsx, KnowledgePagePureUtils.ts, KnowledgePageUtils.tsx, LandingPageWidgetIconUtils.interface.ts, LayoutUtils.ts, LazyTagComponents.tsx, LeftSidebarClassBase.ts, LeftSidebarUtils.ts, LinkClickUtils.ts, LocationUtils.ts, MessagingServiceUtils.ts, MetadataServiceUtils.ts, MlModelDetailsUtils.tsx, MlModelVersionUtils.ts, MlmodelServiceUtils.ts, NavbarUtilClassBase.ts, NavbarUtils.tsx, NavigatorUtils.ts, NodeIconUtils.tsx, NodeUtils.ts, NumberUtils.ts, ObjectUtils.ts, ObservabilityRouterClassBase.ts, ObservabilityUtils.tsx, OidcTokenStorage.ts, OktaCustomStorage.ts, OntologyExplorerClassBase.ts, OntologyImportUtils.ts, PaginationUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, PersonaAIContextUtils.ts, PersonaClassBase.ts, PersonaSessionUtils.ts, PipelineClassBase.ts, PipelineDetailsUtils.tsx, PipelineServiceUtils.ts, PipelineStatusUtils.ts, PipelineVersionUtils.ts, PlaywrightUtils.ts, ProductTourClassBase.ts, ProfileSampleConfigUtils.ts, ProfilerMetricsClassBase.ts, ProfilerUtils.ts, ProposedChangesUtils.ts, QueryBuilderOMConfig.tsx, QueryBuilderPureUtils.ts, QueryClassBase.ts, RecentActivityUtils.ts, RecordUtils.ts, RichTextStringUtils.ts, RouterPaths.ts, RouterUtils.ts, RuleEnforcementUtils.ts, SSOURLUtils.ts, SSOUtilClassBase.ts, SSOUtils.ts, SchemaEditor.utils.ts, SchemaVersionUtils.ts, ScrollUtils.ts, SearchClassBase.ts, SearchIndexDetailsClassBase.ts, SearchIndexUtils.tsx, SearchIndexVersionUtils.ts, SearchPureUtils.ts, SearchServiceUtils.ts, SearchSettingsClassBase.ts, SearchSettingsUtils.ts, SearchUtils.tsx, SecurityServiceUtils.ts, ServiceConnectionDetailsUtils.tsx, ServiceConnectionUtils.ts, ServiceIconUtils.ts, ServiceInsightsTabPureUtils.ts, ServiceInsightsTabUtils.tsx, ServiceInsightsWidgets.tsx, ServiceMainTabContentUtils.tsx, ServicePureUtils.ts, ServiceUtilClassBase.ts, ServiceUtils.tsx, SettingsHashUtils.ts, SettingsHistory.utils.ts, SettingsModalLinkUtils.ts, SettingsNavigationPageUtils.tsx, Skeleton.utils.ts, SpreadsheetClassBase.ts, SpreadsheetDetailsUtils.tsx, SseStreamUtils.ts, SsoTestLoginPopup.ts, StorageServiceUtils.ts, StoredProcedureClassBase.ts, StoredProceduresUtils.tsx, StringUtils.ts, SwMessenger.ts, SwTokenStorage.ts, SwTokenStorageUtils.ts, TableClassBase.ts, TableColumn.util.tsx, TableDropdownOptions.tsx, TableProfilerUtils.interface.ts, TableProfilerUtils.ts, TablePureUtils.ts, TableShardingUtils.ts, TableTabsUtils.tsx, TableUtils.interface.ts, TableUtils.tsx, TagClassBase.ts, TagsPureUtils.ts, TagsUtils.tsx, TaskActionUtils.ts, TaskAssigneeUtils.ts, TaskCommentUtils.ts, TaskEntityFetchUtils.ts, TaskFieldPathUtils.ts, TaskFieldUtils.ts, TaskFormDesignerUtils.ts, TaskFormSchemaRegistry.ts, TaskFormSchemaUtils.ts, TaskListPureUtils.ts, TaskNavigationUtils.ts, TaskPayloadUtils.ts, TaskUtils.ts, TeamUtils.ts, TestCaseUtils.tsx, TestConnectionModalUtils.tsx, TestConnectionUtils.ts, TestDefinitionUtils.ts, TestSuiteUtils.ts, ThemeUtils.ts, ToastUtils.ts, TooltipUtils.tsx, TopicClassBase.ts, TopicDetailsUtils.tsx, TreeSelect.utils.ts, UploadAttachmentUtils.ts, UserClassBase.ts, UserDataUtils.ts, UserRoleUtils.ts, Users.util.tsx, UsersPureUtils.ts, ViewportUtils.ts, WebAnalyticsSessionUtils.ts, WebAnalyticsUtils.ts, WhatsNewModal.util.ts, WorkflowApprovalOutcomeUtils.ts, WorkflowBuilderUtils.ts, WorkflowClassBase.ts, WorkflowConfigUtils.ts, WorkflowEdgeTheme.ts, WorkflowLayout.ts, WorkflowNodeConfigUtils.ts, WorkflowRouterUtils.ts, WorkflowSerializationUtils.ts, WorkflowSerializer.ts, WorkflowValidationUtils.ts, WorksheetClassBase.ts, WorksheetDetailsUtils.tsx, appModeSession.ts, curatedRule.ts, dataQualityFilters.ts, elasticsearchQueryBuilder.ts, executionUtils.tsx, extensionPoints.ts, formPureUtils.ts, formUtils.tsx, isPlaywrightBuild.ts, loadConnectionSchema.ts, logsPolling.ts, myTaskBuckets.ts, ownerRenderUtils.tsx, ownerUtils.ts, permissionPolicy.ts, queryCacheUtils.ts, sanitize.utils.ts, useRequiredParams.ts
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:enums, ui:constants, ui-core:icons, schema:entity/data

## ui:utils/APICollection
API 컬렉션 상세 페이지의 탭 목록과 위젯을 만든다. getApiCollectionDetailsPageTabs, getApiCollectionWidgetsFromKey 와 APICollectionClassBase 를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(APICollectionUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, schema:system/ui, ui:components/ActivityFeed/ActivityFeedTab, ui:components/common/CustomPropertyTable

## ui:utils/APIEndpoints
API 엔드포인트 상세 페이지의 탭과 위젯을 구성한다. getApiEndpointDetailsPageTabs, getApiEndpointWidgetsFromKey 와 extractApiEndpointFields 로 응답 필드를 뽑는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(APIEndpointUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, schema:entity/data, schema:system/ui, schema:type

## ui:utils/Alerts
알림(Alert) 폼 유틸리티. AlertSelectionUtil 이 소스별 선택 지원을 계산하고 AlertSourceSearch 가 이름 검색을 하며 AlertsUtil, ClassicAlertForm.utils 가 옵션과 폼 값을 만든다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AlertSelectionUtil.ts, AlertSourceSearch.ts, AlertsUtil.tsx, AlertsUtilPure.ts, ClassicAlertForm.utils.ts); 새 이름: shouldShowRuleSection, getAlertSourceChanges, getOptionsByFqns, formatEventCount, clearMaskedSecrets, withAuthType; 없어진 이름: SourceOfTheCatalog, getSourceOptionsFromResourceList, getAlertActionTypeDisplayName, getAlertSourceChanges
- 이어진 모듈: ui:utils, ui:components/observability/Alerts, ui-core:icons, ui:constants

## ui:utils/Assets
자산(Asset) 목록과 검색에 쓰는 유틸. getAPIfromSource 로 엔티티 유형별 API 를 고르고, getEntityFqnQueryFilter 로 FQN 기반 검색 필터를 만들며 아이콘을 렌더링한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AssetsUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:rest, schema:entity/data, ui:utils, ui:enums

## ui:utils/Auth/AuthCoordinator
인증 토큰 갱신을 조율하는 AuthCoordinator. CrossTabLock 으로 탭 간 잠금을, RefreshQueue, ProactiveTimer, ReauthGuard 로 갱신과 재인증을, VisibilityWatcher 로 탭 가시성을 다룬다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuthCoordinator.ts); 이름은 그대로
- 이어진 모듈: ui:components/Auth/AppAuthenticators, ui:components/Auth/AuthProviders, ui:utils, ui:hooks

## ui:utils/BrandData
브랜드 정보(로고, 제품명 등)를 제공하는 BrandClassBase 클래스. 화면에 표시할 브랜드 설정을 확장할 수 있게 둔 기본 클래스다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BrandClassBase.ts); 새 이름: WelcomeTheme
- 이어진 모듈: ui-core:icons, ui:components/MyData/WelcomeScreen, ui:components/AppModeSwitcher, ui:components/Modals/WhatsNewModal/WhatsNewAlert

## ui:utils/CSV
CSV 가져오기와 일괄 편집 유틸리티. 가져오기 결과 행 분류, 그리드 행 병합(mergeGridRows), 메트릭 일괄 편집 목록(fetchMetricBulkEditGrid), 컬럼 편집기 설정을 다룬다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CSV.utils.tsx, CSVPureUtils.ts, CSVUtilsClassBase.tsx); 새 이름: formatHyperlinkCell, FORMULA_LIKE, neutralizeFormula, restoreFormula, normalizeCsvLineBreaks
- 이어진 모듈: ui-core:icons, ui:utils, ui:rest, ui:constants

## ui:utils/CommonWidget
공통 위젯 설정을 관리하는 CommonWidgetClassBase 클래스와 인스턴스 commonWidgetClassBase. 상세 페이지 위젯이 공통으로 쓰는 구성을 제공한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/DataAssets/CommonWidgets, ui:components/KnowledgeCenter/KnowledgePages, ui:enums

## ui:utils/CustomizaNavigation
사이드바 내비게이션 커스터마이징 유틸. 플러그인 항목 병합(mergePluginSidebarItems), 트리 데이터 생성, 숨김 항목 키 계산과 필터링(filterHiddenNavigationItems)을 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeNavigation.ts); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/personas/customize, schema:system/ui, ui:components/MyData/LeftSidebar, ui:components/Settings/Applications/plugins

## ui:utils/CustomizeDetailPage
상세 페이지 커스터마이징 설정을 확장하는 CustomizeDetailPageClassBase 클래스. 페르소나별 상세 페이지 구성의 기본 동작을 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeDetailPageClassBase.ts); 이름은 그대로
- 이어진 모듈: ui:enums, ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal, ui:components/MyData/CustomizableComponents/AddWidgetModal, ui:components/MyData/CustomizableComponents/WidgetCard

## ui:utils/CustomizeGlossaryPage
글로서리 페이지 커스터마이징 화면의 기본 설정 클래스(CustomizeGlossaryPage). 글로서리 목록 페이지의 탭과 위젯 구성을 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CustomizeGlossaryPage.ts); 이름은 그대로
- 이어진 모듈: ui:enums, ui:pages/CustomizablePage, ui:utils, ui:utils/CustomizePage

## ui:utils/CustomizeGlossaryTerm
글로서리 용어 페이지 커스터마이징 설정. CustomizeGlossaryTermBaseClass 와 getGlossaryChildTermsForCustomization 으로 하위 용어를 불러온다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CustomizeGlossaryTermBaseClass.ts, CustomizeGlossaryTermPureUtils.ts); 이름은 그대로
- 이어진 모듈: ui:components/Glossary/GlossaryHeader, ui:components/Customization/GenericWidget, ui:enums, ui:components/AppRouter

## ui:utils/CustomizePage
커스터마이즈 페이지 유틸리티. 엔티티 탭과 위젯 기본 레이아웃(CustomizePageDispatchUtils), 그리드 드래그, 페르소나 문서 변환(PersonaPage.utils)을 다룬다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(CustomizePageDispatchUtils.ts, CustomizePagePureUtils.ts, CustomizePageWidgetUtils.ts, GridLayoutDragUtils.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:system/ui, ui:constants

## ui:utils/DataContract
데이터 계약 유틸. DataContractUtils 의 상태·SLA 판정과 YAML 내보내기, DataContractVersionUtils 의 버전 diff(getContractYamlDiff).
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataContractSemanticRuleUtils.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/data, ui-core:icons

## ui:utils/DataMarketplace
데이터 마켓플레이스 페이지 설정. DataMarketplaceClassBase 와 getDataMarketplaceWidgetsFromKey 로 키에 맞는 위젯을 반환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataMarketplaceClassBase.ts); 이름은 그대로
- 이어진 모듈: ui:enums, schema:entity/domains, ui:components/DataMarketplace/MarketplaceDataProductsWidget, ui:components/DataMarketplace/MarketplaceDomainsWidget

## ui:utils/DataProduct
데이터 프로덕트 상세 페이지 설정을 확장하는 DataProductClassBase 클래스. 탭과 위젯 구성의 기본 동작을 정의한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataProductClassBase.ts); 이름은 그대로
- 이어진 모듈: ui:constants, ui:enums, ui:utils/CustomizePage, schema:entity/domains

## ui:utils/DataQuality
데이터 품질 유틸리티. 테스트 케이스 필터와 패치 생성(DataQualityPureUtils), 인시던트 재오픈, 테스트 요약 차트 데이터, 툴팁, 폼 필드 문서 파싱을 제공한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(CustomDQTooltip.component.tsx, DataQualityPureUtils.ts, DataQualityUtils.tsx, FormFieldDocs.ts, IncidentManagerUtils.ts, TestSummaryGraphUtils.ts); 새 이름: getNotCoveredTablesQueryFilter, getDimensionIconClassName
- 이어진 모듈: ui:utils, ui-core:icons, schema:tests, ui:rest

## ui:utils/Database
데이터베이스 상세 페이지 유틸. getDatabasePageBaseTabs, getDatabaseWidgetsFromKey 로 탭과 위젯을 만들고 getQueryFilterForDatabase 로 하위 스키마 검색 필터를 만든다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DatabaseDropdownOptions.tsx, DatabaseTabsUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:components/common/TabsLabel, ui:constants, ui:utils

## ui:utils/DeleteWidget
엔티티 삭제 위젯 유틸. hardDeleteEntity 가 엔티티를 영구 삭제하고 성공·실패 토스트를 띄우며 DeleteWidgetClassBase 로 삭제 옵션을 확장한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DeleteWidgetClassBase.ts); 이름은 그대로
- 이어진 모듈: ui:components/common/DeleteWidget, ui:enums, ui:rest, ui:utils

## ui:utils/Domain
도메인 상세 페이지 설정. DomainClassBase 의 탭 구성, getDomainDryRunImpacts 로 도메인 변경 시 영향 미리보기, LazyDataQualityDashboard 지연 로딩을 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DomainClassBase.ts, LazyDomainComponents.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Glossary/GlossaryTerms/tabs, ui:components/common/TabsLabel, ui:components/common/atoms/domain/ui

## ui:utils/EntityBulkEdit
엔티티 일괄 편집(Bulk Edit) 유틸. isBulkEditRoute 로 경로를 판별하고 getBulkEditCSVExportEntityApi, getBulkEditButton, getBulkEntityNavigationPath 를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityBulkEditUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:rest, ui:constants, ui:utils, ui-core:components/base/buttons

## ui:utils/EntityImport
엔티티 CSV 가져오기 유틸. parseCSV, validateCsvString 으로 CSV 를 파싱·검증하고 가져오기 엔티티 유형과 일괄 작업 브레드크럼을 계산한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/DataAssets/DataAssetsHeader, ui:components/Settings/Team/TeamImportResult, ui:components/Settings/Team/UserImportResult

## ui:utils/ExplorePage
탐색(Explore) 페이지 쿼리 유틸. getQueryFiltersArray, getCombinedQueryFilterObject 로 필터를 합치고 getQuickFilterWithDeletedFlag 로 삭제 여부 필터를 처리한다.
- 파일 1개
- 이어진 모듈: ui:pages/ExplorePage, ui:components/DataAssets/AssetsSelectionModal, ui:components/Explore, ui:components/ExploreV1

## ui:utils/Export
화면 내보내기 유틸리티. downloadFile 로 파일을 받고 exportPNGImageFromElement 로 요소를 PNG 로 저장하며 내보낼 스타일을 고른다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ExportUtils.ts); 새 이름: downloadCsv
- 이어진 모듈: ui:components/Entity/EntityExportModalProvider, ui:utils, ui:components/DataProducts/DataProductsDetailsPage, ui:components/Database/SampleDataTable

## ui:utils/GenericWidget
상세 페이지 범용 위젯 유틸. WIDGET_COMPONENTS 에 위젯 키별 React 컴포넌트를 매핑해 GenericWidget 이 화면에 그리도록 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GenericWidgetUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Tag/TagsViewer, ui:components/common/DomainLabel, ui:components/common/RichTextEditor, ui:enums

## ui:utils/Glossary
용어집 상세 페이지 탭 구성 유틸리티. GlossaryTermClassBase 와 getGlossaryTermDetailPageTabs 가 용어집 용어 상세 탭을 만든다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GlossaryTermClassBase.ts, GlossaryTermUtils.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/TabsLabel, schema:entity/data, schema:system/ui, ui:components/ActivityFeed/ActivityFeedTab

## ui:utils/GlossaryReview
용어집 제안 검토 유틸리티. GlossaryProposal 타입과 getProposalSource, toProposals, canDecideProposal, getDeciders 로 제안자와 결정 권한을 판단한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryReview.utils.ts); 새 이름: listOpenApprovalTasks, chunkPendingReviewIds, findTermsDecidedElsewhere, groupApprovalTasksByTerm, withTermStatuses
- 이어진 모듈: ui:components/governance/glossary/GlossaryReview, schema:entity/context, schema:entity/data, ui:hooks/governance/glossary

## ui:utils/GlossaryTerm
글로서리 용어 참조와 위젯 유틸. 용어와 EntityReference 상호 변환(convertTermsToEntityReferences), createGlossaryTermEntityLink, getGlossaryTermWidgetFromKey 를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GlossaryTermReferenceUtils.tsx, GlossaryTermWidgetUtils.tsx); 없어진 이름: GlossaryTermListItemRenderer, convertTermsToEntityReferences, convertEntityReferencesToTerms
- 이어진 모듈: ui:components/Glossary/GlossaryTerms/tabs, ui-core:icons, ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab, ui:components/common/DomainLabel

## ui:utils/IngestionLogs
인제스천 파이프라인과 앱 실행 로그 유틸. getLogsFromResponse, fetchLogsRecursively 로 로그를 이어 받고 downloadIngestionLog, downloadAppLogs 로 내려받는다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LogsUtils.ts); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:rest, schema:entity/services/ingestionPipelines, ui:interface

## ui:utils/KPI
KPI 화면 유틸. KPIChartType 과 지표 옵션(KPIMetricTypeOptions), filterChartOptions, getDataInsightChartForKPI 로 KPI 에 맞는 데이터 인사이트 차트를 고르고 Y축 눈금을 계산한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KPIUtils.ts); 새 이름: KpiChartRow, buildKpiChartRows
- 이어진 모듈: ui:pages/KPIPage, schema:api/dataInsight/kpi, schema:dataInsight/kpi, ui:components/DataInsight

## ui:utils/LandingPageWidget
랜딩 페이지 위젯 보조 유틸. getFeedFilterWidgets 로 피드 필터 위젯 옵션을 만들고 getVisiblePopupContainer 로 드롭다운이 붙을 컨테이너를 정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WidgetsUtils.ts); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedTab, ui:constants, ui:enums, ui:utils/i18next

## ui:utils/Lineage
리니지 그래프 유틸리티. 서버 조회 쿼리(LineageQuery.utils), 아키텍처 레이어 매칭·편집, 컬럼 변환 파싱, 캔버스 엣지 적중 판정과 저장된 엣지 갱신을 맡는다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:interface, ui:components/Lineage/Lineage, ui:hooks, schema:configuration

## ui:utils/Lineage/Layout
리니지 그래프 ELK 자동 배치 모듈. getELKLayoutedElements, positionNodesUsingElk 로 노드 위치를 계산하며 ELK 엔진을 지연 로딩한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ElkLayoutUtils.ts); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils/Lineage, schema:settings, ui:components/Lineage/Lineage

## ui:utils/Lineage/Layout/ELKUtil
리니지 레이아웃에 쓰는 ELK 엔진 래퍼 ELKUtil. elkjs 인스턴스를 만들어 ElkLayoutUtils 가 불러 쓰도록 노출한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ELKUtil.ts); 이름은 그대로
- 이어진 모듈: ui:components/Lineage/LineageMap, ui:utils/Lineage/Layout, ui:utils/discovery/knowledge-graph

## ui:utils/Lineage/handlers
리니지 캔버스 이벤트 처리기. 컬럼 마우스 진입, 간선 클릭과 삭제, 파이프라인 추가, 빈 영역 클릭, exportLineageData 내보내기를 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(edgeMutations.ts, nodeMutations.ts); 새 이름: saveLineageEdge
- 이어진 모듈: ui:hooks, ui:components/Lineage/LineageMap, ui:components/Lineage/EntityLineageCanvas, ui:rest

## ui:utils/MetricEntityUtils
메트릭 화면 유틸리티. 상세 탭 구성, 유형·세분성 배지 표시, 계층 트리 행(MetricHierarchyUtils), 연결 자산 쿼리 필터를 만든다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(MetricDetailsClassBase.ts, MetricDisplayUtils.ts, MetricHierarchyUtils.ts, MetricUtils.tsx); 새 이름: getMetricLanguageLabel, getUnloadedMetricAncestorIds, getTopmostSelectedMetrics
- 이어진 모듈: schema:entity/data, ui:enums, schema:system/ui, ui:components/ActivityFeed/ActivityFeedTab

## ui:utils/MlModel
ML 모델 상세 페이지 설정. MlModelClassBase 가 MlModelDetailPageTabProps 를 받아 탭 구성을 정의하고 확장할 수 있게 한다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:enums, ui:utils, ui:utils/CustomizePage

## ui:utils/Owner
소유자 정보를 변환하는 ownerConversionUtils 유틸리티.
- 파일 1개
- 이어진 모듈: ui-core:components/application/owner, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed, ui:components/AuditLog, ui:components/KnowledgeCenter/KnowledgePageVersion

## ui:utils/ParameterForm
테스트 케이스 파라미터 폼 유틸. 파라미터 이름 변환(sanitizeParamName), select 값 해제와 payload 정규화, 비교 값 검증(validateGreaterThanOrEquals)과 컬럼 집합 계산을 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ParameterFieldsUtils.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, schema:tests, ui:utils/i18next, ui:utils/observability/data-quality

## ui:utils/Persona
페르소나 커스터마이징 유틸. getCustomizePageCategories, getCustomizePageOptions 로 페르소나가 화면을 바꿀 수 있는 페이지 분류와 선택지를 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PersonaUtils.ts); 새 이름: getCustomizePageCategoryCards
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/personas, ui:utils, ui:components/Settings/Persona/CustomizeUI, ui:components/discovery/personal-space/PersonaFullscreenPortal

## ui:utils/Query
검색 쿼리 유틸. createQueryFilter 로 쿼리 필터를 만들고 parseSearchParams, stringifySearchParams 로 URL 검색 파라미터를 변환하며 fetchFilterOptions 로 필터 옵션을 조회한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QueryUtils.ts); 이름은 그대로
- 이어진 모듈: ui:components/Database/TableQueries, ui:components/SearchDropdown, ui:components/common/QueryCount, ui:constants

## ui:utils/QuillLink
리치 텍스트 에디터 Quill 의 링크 포맷을 정의하는 QuillLink 모듈. 링크 허용 프로토콜과 렌더링 방식을 맞춤 설정한다.
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/FeedEditor

## ui:utils/Sparql
SPARQL 유틸리티. SparqlInference.utils 가 RDF 상태의 추론 수준을 쿼리 옵션으로 바꾸고 SparqlTerm.utils 가 SPARQL 결과 항(term)을 표시 텍스트로 바꾼다.
- 파일 2개
- 이어진 모듈: ui:components/SparqlQueryConsole, schema:api/rdf, ui:rest

## ui:utils/Suggestion
태스크와 제안(Suggestion) 유틸. getSuggestionByType, getUniqueSuggestions 로 제안을 유형별로 고르고 중복을 제거하며 getSuggestionTypeBasedOnData 로 유형을 판별한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SuggestionUtils.tsx); 새 이름: getSuggestionUserKey
- 이어진 모듈: ui:components/Suggestions/SuggestionsProvider, schema:type, ui:components/common/AvatarCarouselItem, ui:types

## ui:utils/TableTags
테이블 태그 컬럼 필터 유틸. getFilterTags, getAllTags 로 태그 필터 목록을 만들고 getFilteredTagsData 로 하위 children 까지 포함해 태그로 행을 걸러낸다.
- 파일 1개
- 이어진 모듈: schema:type, ui:components/APIEndpoint/APIEndpointSchema, ui:components/Container/ContainerDataModel, ui:components/Dashboard/DashboardChartTable

## ui:utils/Version
버전별 로컬 스토리지 키를 만드는 Version 모듈. getVersionedStorageKey 가 앱 버전을 붙인 저장 키를 반환한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Version.ts); 새 이름: getSimplifiedVersion, getVersionReleaseTimestamp
- 이어진 모듈: ui:components/Modals/WhatsNewModal/WhatsNewAlert, ui:components/MyData/GithubStarCard, ui:utils

## ui:utils/common
공통 유틸리티. resolveCssColor 는 CSS 변수를 Canvas 용 실제 색으로 풀고 getLayoutGutter 는 레이아웃 간격을 계산한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(cssColor.utils.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataInsight, ui:utils, ui:components/Database/TableQueries, ui:components/APIEndpoint/APIEndpointSchema

## ui:utils/date-time
날짜와 시간 유틸리티. DateTimeUtils 의 formatDateTime, getActiveTimeFormat 등 표시 형식과 cron 설명, calendarDate.utils 의 밀리초와 DateValue 변환을 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DateTimeUtils.ts); 새 이름: getBrowserTimezone, getTimezoneOptions, getCronDescription
- 이어진 모듈: ui:utils, ui:utils/entity/hover-card, ui:components/observability/IncidentManager/IncidentGroups, ui:pages/governance/ai-registry

## ui:utils/discovery/context-center
컨텍스트 센터 파일과 문서의 메모리 추출 유틸. memoryExtraction.utils 가 추출 가능 여부와 상태에 따라 Extract·Retry 동작과 안내 메시지 키를 정한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/ContextCenter/DocumentsView, schema:api/context, schema:entity

## ui:utils/discovery/knowledge-graph
지식 그래프 유틸리티. ELK 와 방사형 노드 배치, 엣지 라우팅, 엔티티 유형 그룹, 관계 유형 그룹, 온톨로지 속성, 내보내기 행, 노드 이동 링크를 계산한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(knowledge-graph.utils.ts, knowledgeGraphLayout.utils.ts, knowledgeGraphNavigation.utils.ts, knowledgeGraphOntology.utils.ts, knowledgeGraphPresentation.utils.ts); 새 이름: conceptEntityType, localizeGraphLabels; 없어진 이름: addDeclaredOntologyProperties, sentenceCaseGraphLabels
- 이어진 모듈: ui:components/discovery/knowledge-graph, ui:hooks/discovery/knowledge-graph, ui:utils, ui:enums

## ui:utils/entity/hover-card
엔티티 호버 카드 설정. 테이블, 대시보드, 거버넌스, 서비스, 품질, 사용자·팀 등 타입별 HOVER_CARD_CONFIG 와 카드 view 변환 유틸을 둔다.
- 파일 13개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(aiHoverCard.configs.ts, appHoverCard.configs.ts, governanceHoverCard.configs.ts, hoverCard.utils.ts, peopleHoverCard.configs.ts); 이름은 그대로
- 이어진 모듈: ui:rest, ui:utils, schema:entity/data, ui:enums

## ui:utils/governance/glossary
용어집 용어 커스텀 속성의 상수, 타입, 유틸. validatePropertyValue, validatePropertyDraft, buildPropertyDefinition, getPropertyCounts 등을 둔다.
- 파일 3개
- 이어진 모듈: ui:components/governance/glossary/GlossaryTermProperties, ui-core:icons, schema:type, ui:components/Glossary/AddGlossaryTermForm

## ui:utils/governance/lifecycle
거버넌스 수명 주기 상태 유틸리티. resolveLifecycleStatuses, fetchLifecycleStatuses, lifecycleStatusAutocomplete 로 수명 주기 상태 목록을 조회하고 자동완성에 쓴다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:utils, schema:api/governance, schema:entity/data, ui:components/Entity/EntityStatusBadge

## ui:utils/governance/ontology
온톨로지 스튜디오 유틸. 자산 연결 제안, 기본 관계와 사용자 정의 관계 유형 구성, 개념·속성·제약을 담은 OntologyStudioModel 을 다룬다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OntologyNativeRelation.utils.ts); 이름은 그대로
- 이어진 모듈: schema:entity/data, schema:api/data, ui:components/OntologyExplorer, ui:utils

## ui:utils/i18next
다국어(i18next) 모듈. t, translateWithNestedKeys 로 번역 키를 변환하고 getInitOptions, languageSelectOptions 로 i18next 초기화와 언어 선택 옵션을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(LocalUtil.interface.ts, LocalUtil.tsx, LocalUtilClassBase.ts, i18nextUtil.ts); 새 이름: getBcp47Locale, getReactAriaLocale, getLanguageDirection, applyDocumentLanguage
- 이어진 모듈: ui:utils, ui:constants, ui:components/discovery/personal-space/AIUserMenu, ui:

## ui:utils/observability/data-quality
테스트 케이스 임계값 유틸리티. testCaseThreshold.utils 가 임계값 단위와 의미, 차원 파라미터를 다루고 testCaseThresholdSentence.utils 가 임계값 미리보기 문장을 만든다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(testCaseThreshold.utils.ts, testCaseThresholdSentence.utils.ts); 없어진 이름: ThresholdUnit
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, schema:tests, ui:components/DataQuality/IncidentManager/RunDetailsCard, ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard

## ui:utils/platform
플랫폼 설정 유틸리티. 설정 출처의 배포 관리 필드 판별(settingsSource.utils), 학습 리소스 링크 열기(learning.utils), 시스템 공지 브레드크럼과 검색(systemAnnouncements.utils)을 제공한다.
- 파일 3개
- 이어진 모듈: ui:components/SettingsSso, ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:constants, ui:utils

## ui:utils/queryBuilder
쿼리 빌더 유틸. 설정 생성, ElasticSearch·JsonLogic 변환, 태그·티어 변수 재작성, 트리 정리와 로드, 탐색 화면 URL 파라미터, 조건 결과 건수 조회를 맡는다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(jsonLogicNegation.ts, types.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/QueryBuilder, ui:enums, ui:components/Explore/AdvanceSearchProvider

## ui:utils/queryBuilderWidgets
쿼리 빌더(react-awesome-query-builder)용 커스텀 위젯 모음. 텍스트, 숫자, 날짜, 불리언, 단일·다중 선택, 필드 선택, 연결자(OMConjs)와 용어집 용어 필드(GlossaryTermQueryWidget, withGlossaryTermField)를 제공한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(OMBooleanWidget.tsx, OMFieldSelect.tsx, OMMultiSelectWidget.tsx, OMNumberWidget.tsx, OMSelectWidget.tsx, OMTextWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:, ui-core:components/base/select, ui:utils/queryBuilder

## ui:utils/tasks
태스크 댓글의 멘션 유틸. getTaskCommentMentions 가 댓글에서 멘션 대상을 추출하고 TaskCommentMention 타입을 정의한다.
- 파일 1개
- 이어진 모듈: ui:components/NotificationBox, ui:components/discovery/personal-space/InboxPage, ui:constants, ui:hooks
