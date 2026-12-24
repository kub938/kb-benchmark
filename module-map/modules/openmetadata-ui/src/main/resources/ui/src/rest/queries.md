# openmetadata-ui/src/main/resources/ui/src/rest/queries

React Query 용 엔티티 조회 모듈. 테이블, 대시보드, 도메인, 태그, 용어집 용어 등을 FQN 으로 가져오는 queryKey, queryFn, prefetch 함수와 기본 fields 상수를 정의한다.

## apiCollectionQuery.ts
- 이 파일을 씀 (1): ui:pages/APICollectionPage/ APICollectionPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ apiCollectionsAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ apiCollection.json; schema:type/ include.json

## apiEndpointQuery.ts
- 이 파일을 씀 (1): ui:pages/APIEndpointPage/ APIEndpointPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ apiEndpointsAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ apiEndpoint.json

## chartQuery.ts
- 이 파일을 씀 (1): ui:pages/ChartDetailsPage/ ChartDetailsPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ chartsAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ chart.json

## containerQuery.ts
- 이 파일을 씀 (1): ui:pages/ContainerPage/ ContainerPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ storageAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ container.json; schema:type/ include.json

## criticalAnnouncementsQuery.ts
- 이 파일을 씀 (4): ui:components/MyData/HomeLandingPage/ AllAnnouncementsDialog.tsx, AnnouncementsRail.tsx, CriticalAnnouncements.tsx; ui:hooks/platform/ useSystemAnnouncements.ts
- 이 파일이 씀 (1): ui:rest/ announcementsAPI.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json

## dashboardDataModelQuery.ts
- 이 파일을 씀 (1): ui:pages/DataModelPage/ DataModelPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ dataModelsAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ dashboardDataModel.json; schema:type/ include.json

## dashboardQuery.ts
- 이 파일을 씀 (2): ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:pages/DashboardDetailsPage/ DashboardDetailsPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ dashboardAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ dashboard.json

## dataProductQuery.ts
- 이 파일을 씀 (1): ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ dataProductAPI.ts
- 쓰는 스키마 (1): schema:entity/domains/ dataProduct.json

## databaseQuery.ts
- 이 파일을 씀 (1): ui:pages/DatabaseDetailsPage/ DatabaseDetailsPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ databaseAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ database.json; schema:type/ include.json

## databaseSchemaQuery.ts
- 이 파일을 씀 (1): ui:pages/DatabaseSchemaPage/ DatabaseSchemaPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ databaseAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ databaseSchema.json; schema:type/ include.json

## docStoreQuery.ts
- 이 파일을 씀 (7): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/MyData/HomeLandingPage/ HomeLandingPage.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx; ui:hooks/ useCustomPages.ts; ui:hooks/platform/ usePersonaDocument.ts; ui:pages/CustomizablePage/ CustomizablePage.tsx; ui:pages/DataMarketplacePage/ DataMarketplacePage.component.tsx
- 이 파일이 씀 (4): ui:constants/ char.constants.ts; ui:enums/ entity.enum.ts; ui:rest/ DocStoreAPI.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (1): schema:entity/docStore/ document.json

## domainQuery.ts
- 이 파일을 씀 (3): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/Domain/DomainDetailPage/ DomainDetailPage.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ domainAPI.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## domainStyleQuery.ts
- 이 파일을 씀 (5): ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx; ui:components/Domain/DomainDetailPage/ DomainDetailPage.component.tsx; ui:components/DomainListing/components/ DomainTreeView.tsx; ui:hooks/governance/domain/ useDomainStyles.ts; ui:utils/ CoverImageUploadUtils.tsx
- 이 파일이 씀 (1): ui:rest/ domainAPI.ts

## glossaryTermQuery.ts
- 이 파일을 씀 (1): ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ glossaryAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## incidentGroupsQuery.ts
- 이 파일을 씀 (2): ui:components/observability/IncidentManager/IncidentGroups/ useIncidentGroupIncidents.ts, useIncidentGroups.ts
- 이 파일이 씀 (1): ui:rest/ incidentManagerAPI.ts

## incidentManagerQuery.ts
- 이 파일을 씀 (1): ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ testAPI.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json; schema:type/ include.json

## lineageQuery.ts
- 이 파일을 씀 (7): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/common/LineageSection/ LineageSection.tsx; ui:components/platform/ai-shell/GlobalSearch/ useAssetSummaryStats.ts; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:utils/ EntityLineagePureUtils.ts
- 이 파일이 씀 (2): ui:/ queryClient.ts; ui:rest/ lineageAPI.ts

## metricQuery.ts
- 이 파일을 씀 (1): ui:pages/MetricsPage/MetricDetailsPage/ MetricDetailsPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ metricsAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ metric.json

## mlModelQuery.ts
- 이 파일을 씀 (1): ui:pages/MlModelPage/ MlModelPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ mlModelAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ mlmodel.json

## pipelineQuery.ts
- 이 파일을 씀 (2): ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:pages/PipelineDetails/ PipelineDetailsPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ pipelineAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ pipeline.json

## searchIndexQuery.ts
- 이 파일을 씀 (1): ui:pages/SearchIndexDetailsPage/ SearchIndexDetailsPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ SearchIndexAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ searchIndex.json

## storedProcedureQuery.ts
- 이 파일을 씀 (1): ui:pages/StoredProcedure/ StoredProcedurePage.tsx
- 이 파일이 씀 (2): ui:rest/ storedProceduresAPI.ts; ui:utils/ StoredProceduresUtils.tsx
- 쓰는 스키마 (2): schema:entity/data/ storedProcedure.json; schema:type/ include.json

## tableQuery.ts
- 이 파일을 씀 (3): ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:rest/ queryAPI.ts, tableAPI.ts; ui:utils/ DatasetDetailsUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## tagQuery.ts
- 이 파일을 씀 (1): ui:pages/TagPage/ TagPage.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ tagAPI.ts
- 쓰는 스키마 (1): schema:entity/classification/ tag.json

## testSuiteQuery.ts
- 이 파일을 씀 (2): ui:components/TestLibrary/TestDefinitionDetailsPanel/ useTestDefinitionTestCases.ts; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts; ui:rest/ ingestionPipelineAPI.ts, testAPI.ts
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json

## topicQuery.ts
- 이 파일을 씀 (2): ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:pages/TopicDetails/ TopicDetailsPage.component.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:rest/ topicsAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ topic.json

## typeQuery.ts
- 이 파일을 씀 (1): ui:hooks/ useEntityTypeCustomProperties.ts
- 이 파일이 씀 (1): ui:rest/ metadataTypeAPI.ts
- 쓰는 스키마 (1): schema:entity/ type.json
