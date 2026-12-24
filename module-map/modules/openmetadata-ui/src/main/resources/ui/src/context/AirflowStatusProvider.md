# openmetadata-ui/src/main/resources/ui/src/context/AirflowStatusProvider

Airflow 연결 상태를 조회해 하위 화면에 전달하는 AirflowStatusProvider 와 useAirflowStatus 훅.

## AirflowStatusProvider.interface.ts
- 이 파일을 씀 (5): ui:components/Settings/Services/Ingestion/ ingestion.interface.ts; ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.interface.ts, IngestionListTable.tsx; ui:components/Settings/Services/Ingestion/MetadataAgentsWidget/ MetadataAgentsWidget.interface.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ pipelineServiceClientResponse.json

## AirflowStatusProvider.tsx
- 이 파일을 씀 (19): ui:components/AppRouter/ AuthenticatedApp.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx, TestSuitePipelineFormDrawer.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx; ui:components/DataQuality/TestSuite/TestSuitePipelineTab/ TestSuitePipelineTab.component.tsx; ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx; ui:components/ServiceAgents/hooks/ useAgentActionAvailability.ts; ui:components/Settings/Services/ Services.tsx; ui:components/Settings/Services/Ingestion/IngestionPipelineList/ IngestionPipelineList.component.tsx; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.tsx, EmbeddedConnectionConfigForm.tsx; ui:components/common/AirflowMessageBanner/ AirflowMessageBanner.tsx; ui:components/common/AirflowSetupGuide/ AirflowSetupGuide.tsx; ui:components/common/SuccessScreen/ SuccessScreen.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx; ui:pages/GlobalSettingPage/GlobalSettingCategory/ GlobalSettingCategoryPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (3): ui:context/AirflowStatusProvider/ AirflowStatusProvider.interface.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ ingestionPipelineAPI.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ pipelineServiceClientResponse.json
