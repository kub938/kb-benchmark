# openmetadata-ui/src/main/resources/ui/src/components/Settings/Services/AddIngestion

인제스천 파이프라인 추가와 편집 화면. AddIngestion 컴포넌트가 단계별로 워크플로 설정을 받고 AddIngestionHandle 로 외부에서 제어된다.

## AddIngestion.component.tsx
- 이 파일을 씀 (2): ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx
- 이 파일이 씀 (27): ui-core:components/foundations/ typography.tsx; ui:components/Modals/DeployIngestionLoaderModal/ DeployIngestionLoaderModal.tsx; ui:components/Settings/Services/AddIngestion/ IngestionWorkflow.interface.ts; ui:components/Settings/Services/AddIngestion/IngestionNameCard/ IngestionNameCard.tsx; ui:components/Settings/Services/AddIngestion/IngestionOwnersField/ IngestionOwnersField.tsx; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.types.ts, ScheduleIntervalStep.tsx; ui:components/Settings/Services/AddService/ServiceFlowStepper/ ServiceFlowStepper.tsx; ui:components/Settings/Services/Ingestion/IngestionWorkflowForm/ IngestionWorkflowForm.tsx; ui:components/common/SuccessScreen/ SuccessScreen.tsx; ui:constants/ Ingestions.constant.ts, Schedular.constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ common.enum.ts, form.enum.ts, permissions.enum.ts; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:interface/ service.interface.ts; ui:utils/ CronExpressionUtils.ts, IngestionConfigUtils.ts, IngestionUtils.tsx, IngestionWorkflowUtils.ts, ServicePureUtils.ts, StringUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/ type.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## IngestionWorkflow.interface.ts
- 이 파일을 씀 (3): ui:components/Settings/Services/AddIngestion/ AddIngestion.component.tsx; ui:pages/AddIngestionPage/ AddIngestionPage.component.tsx; ui:pages/EditIngestionPage/ EditIngestionPage.component.tsx
- 이 파일이 씀 (3): ui:enums/ form.enum.ts, service.enum.ts; ui:hooks/ useFieldFocusManagement.ts
- 쓰는 스키마 (2): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json
