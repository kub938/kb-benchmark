# openmetadata-ui/src/main/resources/ui/src/components/Settings/Services/Ingestion/IngestionWorkflowForm

인제스천 워크플로 설정 폼. IngestionWorkflowForm 이 파이프라인 스키마로 폼을 그리고 ProfileSampleConfigField 가 프로파일 샘플링 설정을 입력받는다.

## IngestionWorkflowForm.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/AddIngestion/ AddIngestion.component.tsx
- 이 파일이 씀 (29): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Settings/Services/AddIngestion/IngestionObjectFieldTemplate/ IngestionObjectFieldTemplate.tsx; ui:components/Settings/Services/Ingestion/IngestionWorkflowForm/ ProfileSampleConfigField.tsx; ui:components/Settings/Services/ServiceConfig/ FilterPatternField.tsx; ui:components/common/Form/JSONSchema/JSONSchemaTemplate/ BooleanFieldTemplate.tsx, WorkflowArrayFieldTemplate.tsx; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/CodeWidget/ CodeWidget.tsx; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/ManifestJsonWidget/ ManifestJsonWidget.tsx; ui:components/common/FormBuilderV1/fields/ CoreOneOfField.tsx; ui:components/common/FormBuilderV1/templates/ CoreArrayFieldTemplate.tsx, CoreFieldErrorTemplate.tsx, CoreFieldTemplate.tsx, CoreWrapIfAdditionalTemplate.tsx; ui:components/common/FormBuilderV1/widgets/ CoreCheckboxWidget.tsx, CoreInputWidget.tsx, CorePasswordWidget.tsx, CoreRadioWidget.tsx, CoreSelectWidget.tsx, CoreTextAreaWidget.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ Services.constant.ts; ui:interface/ service.interface.ts; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationClassBase.ts; ui:utils/ IngestionWorkflowUtils.ts, JSONSchemaFormUtils.ts, ServiceConnectionUtils.ts, formPureUtils.ts
- 쓰는 스키마 (2): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ databaseService.json

## ProfileSampleConfigField.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/IngestionWorkflowForm/ IngestionWorkflowForm.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx; ui:constants/ profiler.constant.ts; ui:utils/ ProfileSampleConfigUtils.ts
- 쓰는 스키마 (1): schema:metadataIngestion/ databaseServiceProfilerPipeline.json
