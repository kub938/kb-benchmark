# openmetadata-ui/src/main/resources/ui/src/utils/EntityBulkEdit

엔티티 일괄 편집(Bulk Edit) 유틸. isBulkEditRoute 로 경로를 판별하고 getBulkEditCSVExportEntityApi, getBulkEditButton, getBulkEntityNavigationPath 를 제공한다.

## EntityBulkEditUtils.tsx
- 이 파일을 씀 (8): ui:components/BulkEditEntity/ BulkEditEntity.component.tsx; ui:components/Database/DatabaseSchema/DatabaseSchemaTable/ DatabaseSchemaTable.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:pages/DatabaseSchemaPage/ SchemaTablesTab.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:pages/ServiceDetailsPage/ ServiceMainTabContent.tsx
- 이 파일이 씀 (17): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Edit01.tsx; ui:components/Database/Profiler/ProfilerDashboard/ profilerDashboard.interface.ts; ui:constants/ char.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:rest/ databaseAPI.ts, glossaryAPI.ts, metricsAPI.ts, serviceAPI.ts, tableAPI.ts, testAPI.ts; ui:utils/ EntityUtilClassBase.ts, RouterUtils.ts; ui:utils/DataQuality/ TestCaseExport.utils.ts; ui:utils/i18next/ LocalUtil.tsx
