# openmetadata-ui/src/main/resources/ui/src/interface/platform

플랫폼 공통 타입. 데이터 인사이트 최근 실행, 사용량 제한(LimitConfig), 규칙 적용(EntityRule), 서비스 페이지 데이터 인터페이스.

## application.interface.ts
- 이 파일을 씀 (1): ui:rest/ applicationAPI.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## limits.interface.ts
- 이 파일을 씀 (2): ui:context/LimitsProvider/ useLimitsStore.ts; ui:rest/ limitsAPI.ts

## ruleEnforcement.interface.ts
- 이 파일을 씀 (3): ui:context/RuleEnforcementProvider/ RuleEnforcementProvider.interface.ts; ui:rest/ ruleEnforcementAPI.ts; ui:utils/ RuleEnforcementUtils.ts

## service.interface.ts
- 이 파일을 씀 (21): ui:components/Dashboard/DataModel/DataModels/ DataModelsTable.tsx; ui:components/DriveService/File/FilesTable/ FilesTable.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetsTable/ SpreadsheetsTable.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx, DataAssetsTab.tsx, connectionServiceChildren.utils.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx, ServiceMainTabContent.tsx; ui:pages/ServiceVersionPage/ ServiceVersionMainTabContent.interface.ts, ServiceVersionMainTabContent.tsx, ServiceVersionPage.tsx; ui:pages/StoredProcedure/ StoredProcedureTab.tsx; ui:rest/ SearchIndexAPI.ts, chartsAPI.ts, dashboardAPI.ts, mlModelAPI.ts, pipelineAPI.ts, storageAPI.ts, storedProceduresAPI.ts, topicsAPI.ts; ui:utils/ ServiceMainTabContentUtils.tsx
- 쓰는 스키마 (11): schema:entity/data/ apiCollection.json, container.json, dashboard.json, dashboardDataModel.json, database.json, directory.json, mlmodel.json, pipeline.json, searchIndex.json, storedProcedure.json, topic.json
