# openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetsSelectionModal

자산을 골라 다른 엔티티에 연결하는 AssetSelectionModal 과 AssetSelectionDrawer. useAssetSelectionState 가 선택 상태를 관리하고 Footer 가 확인 동작을 맡는다.

## AssetSelectionContentBody.tsx
- 이 파일을 씀 (2): ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionDrawer.tsx, AssetSelectionModal.tsx
- 이 파일이 씀 (14): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Loading01.tsx; ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataAssets/DomainAssetDryRunModal/ DomainAssetDryRunModal.component.tsx; ui:components/Explore/ ExploreQuickFilters.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:components/common/TableDataCardV2/ TableDataCardV2.tsx; ui:enums/ search.enum.ts

## AssetSelectionDrawer.tsx
- 이 파일을 씀 (3): ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx
- 이 파일이 씀 (7): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionContentBody.tsx, AssetSelectionFooter.tsx, useAssetSelectionState.ts; ui:enums/ Assets.enum.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts

## AssetSelectionFooter.tsx
- 이 파일을 씀 (2): ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionDrawer.tsx, AssetSelectionModal.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AlertCircle.tsx, CheckCircle.tsx

## AssetSelectionModal.interface.ts
- 이 파일을 씀 (11): ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataAssets/EntityHeaderProperties/ useHeaderCustomProperties.tsx; ui:components/Entity/EntityLineage/LineageLayers/ LineageLayers.tsx; ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChangesModal.component.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/DomainsSection/ DomainsSection.tsx; ui:constants/ Assets.constants.ts; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:utils/ DomainSyncUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (4): ui:enums/ Assets.enum.ts, entity.enum.ts; ui:interface/ knowledge-center.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts
- 쓰는 스키마 (38): schema:entity/classification/ classification.json, tag.json; schema:entity/data/ apiCollection.json, apiEndpoint.json, chart.json, container.json, contextFile.json, dashboard.json, dashboardDataModel.json, database.json, databaseSchema.json, directory.json, file.json, glossary.json, glossaryTerm.json, metric.json, mlmodel.json, pipeline.json, searchIndex.json, spreadsheet.json, storedProcedure.json, table.json, topic.json, worksheet.json; schema:entity/domains/ dataProduct.json, domain.json; schema:entity/services/ apiService.json, dashboardService.json, databaseService.json, driveService.json, messagingService.json, mlmodelService.json, pipelineService.json, searchService.json, securityService.json, storageService.json; schema:entity/teams/ team.json, user.json

## AssetSelectionModal.tsx
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Metric/MetricDetails/ MetricDetails.tsx; ui:pages/TagPage/ TagPage.tsx
- 이 파일이 씀 (6): ui-core:components/application/modals/ modal.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionContentBody.tsx, AssetSelectionFooter.tsx, AssetSelectionModal.interface.ts, useAssetSelectionState.ts; ui:enums/ Assets.enum.ts

## useAssetSelectionState.ts
- 설명: 자산 선택 상태 훅. 받은 queryFilter 와 빠른 필터를 getCombinedQueryFilterObject 로 합쳐 searchQuery 또는 searchQueryPost 로 검색한다. 필터 내용은 해석하지 않는다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (3): ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionContentBody.tsx, AssetSelectionDrawer.tsx, AssetSelectionModal.tsx
- 이 파일이 씀 (27): ui:/ queryClient.ts; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.interface.ts; ui:components/Explore/ ExplorePage.interface.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:constants/ constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:enums/ AdvancedSearch.enum.ts, Assets.enum.ts, entity.enum.ts, search.enum.ts; ui:interface/ search.interface.ts; ui:interface/entity/ csv.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts; ui:rest/ dataProductAPI.ts, domainAPI.ts, glossaryAPI.ts, metricTabsAPI.ts, metricsAPI.ts, searchAPI.ts, tagAPI.ts; ui:rest/queries/ domainQuery.ts; ui:utils/ AdvancedSearchPureUtils.ts, EntityReferenceUtils.ts, ExplorePureUtils.ts, ToastUtils.ts; ui:utils/Domain/ DomainDryRunUtils.ts; ui:utils/ExplorePage/ ExplorePageUtils.ts
- 쓰는 스키마 (6): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json, metric.json; schema:entity/domains/ dataProduct.json, domain.json; schema:type/ bulkOperationResult.json
