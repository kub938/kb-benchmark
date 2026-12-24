# openmetadata-ui/src/main/resources/ui/src/components/common/TestConnection

서비스 연결 테스트 컴포넌트 TestConnection. 테스트 워크플로 상태(TestStatus)를 보여주고 lazy 로딩 버전도 둔다.

## TestConnection.interface.ts
- 이 파일을 씀 (2): ui:components/common/TestConnection/ TestConnection.lazy.tsx, TestConnection.tsx
- 이 파일이 씀 (2): ui:enums/ service.enum.ts; ui:interface/ service.interface.ts
- 쓰는 스키마 (1): schema:entity/automations/ workflow.json

## TestConnection.lazy.tsx
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui:components/common/TestConnection/ TestConnection.interface.ts, TestConnection.tsx

## TestConnection.tsx
- 이 파일을 씀 (3): ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.tsx, EmbeddedConnectionConfigForm.tsx; ui:components/common/TestConnection/ TestConnection.lazy.tsx
- 이 파일이 씀 (24): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ Alert.tsx, CheckCircle.tsx, XCircle.tsx, Zap.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TestConnection/ TestConnection.interface.ts; ui:components/common/TestConnection/TestConnectionModal/ TestConnectionModal.tsx; ui:constants/ Services.constant.ts, docs.constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:hooks/ useAppMode.ts; ui:hooks/AbortController/ useAbortController.ts; ui:interface/ service.interface.ts; ui:rest/ workflowAPI.ts; ui:utils/ ExtensionPointTypes.ts, JSONSchemaFormUtils.ts, ServiceConnectionUtils.ts, ServicePureUtils.ts, StringUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:api/automations/ createWorkflow.json; schema:entity/automations/ testServiceConnection.json, workflow.json; schema:entity/services/connections/ testConnectionDefinition.json
