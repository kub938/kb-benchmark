# openmetadata-ui/src/main/resources/ui/src/utils/Assets

자산(Asset) 목록과 검색에 쓰는 유틸. getAPIfromSource 로 엔티티 유형별 API 를 고르고, getEntityFqnQueryFilter 로 FQN 기반 검색 필터를 만들며 아이콘을 렌더링한다.

## AssetsUtils.tsx
- 이 파일을 씀 (7): ui:components/DataAssets/DomainLabelV2/ DomainLabelV2.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx, DomainLabelNew.tsx; ui:components/common/DomainsSection/ DomainsSection.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:utils/ SearchClassBase.ts
- 이 파일이 씀 (31): ui-core:components/base/box/ box.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.interface.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.interface.ts; ui:constants/ Assets.constants.ts; ui:enums/ entity.enum.ts; ui:interface/ API.interface.ts; ui:rest/ SearchIndexAPI.ts, apiCollectionsAPI.ts, apiEndpointsAPI.ts, chartsAPI.ts, dashboardAPI.ts, dataModelsAPI.ts, databaseAPI.ts, domainAPI.ts, driveAPI.ts, glossaryAPI.ts, knowledgeCenterAPI.ts, metricsAPI.ts, mlModelAPI.ts, pipelineAPI.ts, serviceAPI.ts, storageAPI.ts, storedProceduresAPI.ts, tableAPI.ts, tagAPI.ts, teamsAPI.ts, topicsAPI.ts, userAPI.ts; ui:utils/ SearchPureUtils.ts, ServicePureUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:entity/data/ directory.json, file.json, spreadsheet.json, worksheet.json
