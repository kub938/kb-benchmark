# openmetadata-ui/src/main/resources/ui/src/pages/AddIngestionPage

서비스에 수집(Ingestion) 파이프라인을 추가하는 AddIngestionPage 화면.

## AddIngestionPage.component.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AuthenticatedAppRouter.tsx; ui:components/integration/ connections.module.tsx
- 이 파일이 씀 (30): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ AlertTriangle.tsx; ui:components/Settings/Services/AddIngestion/ AddIngestion.component.tsx, IngestionWorkflow.interface.ts; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/common/FormPanelBody/ FormPanelBody.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/ServiceDocPanel/ ServiceDocPanel.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx, TitleBreadcrumb.interface.ts; ui:constants/ Ingestions.constant.ts, constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:enums/ entity.enum.ts, form.enum.ts, ingestion.enum.ts, service.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useFieldFocusManagement.ts, useFqn.ts; ui:interface/ service.interface.ts; ui:rest/ ingestionPipelineAPI.ts, serviceAPI.ts; ui:utils/ EntityDisplayPureUtils.tsx, IngestionConfigUtils.ts, RouterUtils.ts, ServicePureUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (2): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json
