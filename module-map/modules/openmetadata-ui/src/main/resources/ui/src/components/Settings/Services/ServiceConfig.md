# openmetadata-ui/src/main/resources/ui/src/components/Settings/Services/ServiceConfig

서비스 연결 설정과 필터 설정 폼. ConnectionConfigForm 이 연결 정보를 받고 FiltersConfigForm 이 FilterCondition 으로 필터 패턴 정규식을 만든다.

## ApplyFiltersToPipelines.tsx
- 이 파일을 씀 (1): ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ Ingestions.constant.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## ConnectionConfigForm.interface.ts
- 이 파일을 씀 (5): ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.tsx, EmbeddedConnectionConfigForm.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (3): ui:enums/ service.enum.ts; ui:interface/ service.interface.ts; ui:utils/ ServiceConnectionUtils.ts

## ConnectionConfigForm.tsx
- 이 파일을 씀 (3): ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (20): ui-core:components/base/alert/ alert.tsx; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.interface.ts; ui:components/common/AirflowMessageBanner/ AirflowMessageBanner.tsx; ui:components/common/Form/JSONSchema/JSONSchemaFields/AuthSelectField/ AuthSelectField.tsx; ui:components/common/Form/JSONSchema/JSONSchemaTemplate/ BooleanFieldTemplate.tsx, ConnectionObjectFieldTemplate.tsx; ui:components/common/FormBuilderV1/ FormBuilderV1.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:constants/ constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:interface/ service.interface.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ JSONSchemaFormUtils.ts, ServiceConnectionUtils.ts, ServicePureUtils.ts, ServiceUtilClassBase.ts; ui:utils/i18next/ LocalUtil.tsx

## EmbeddedConnectionConfigForm.tsx
- 이 파일이 씀 (19): ui-core:components/base/alert/ alert.tsx; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.interface.ts; ui:components/common/AirflowMessageBanner/ AirflowMessageBanner.tsx; ui:components/common/Form/JSONSchema/JSONSchemaFields/AuthSelectField/ AuthSelectField.tsx; ui:components/common/Form/JSONSchema/JSONSchemaTemplate/ BooleanFieldTemplate.tsx, ConnectionObjectFieldTemplate.tsx; ui:components/common/FormBuilderV1/ FormBuilderV1.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TestConnection/ TestConnection.tsx; ui:constants/ constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:interface/ service.interface.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ JSONSchemaFormUtils.ts, ServiceConnectionUtils.ts, ServicePureUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## FilterConditionChip.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/ServiceConfig/ FilterSectionCard.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ XClose.tsx; ui:components/Settings/Services/ServiceConfig/ FiltersConfigForm.types.ts, FiltersConfigForm.utils.ts

## FilterConditionComposer.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/ServiceConfig/ FilterSectionCard.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Plus.tsx; ui:components/Settings/Services/ServiceConfig/ FiltersConfigForm.constants.ts, FiltersConfigForm.types.ts

## FilterPatternField.tsx
- 이 파일을 씀 (2): ui:components/Settings/Services/Ingestion/IngestionWorkflowForm/ IngestionWorkflowForm.tsx; ui:components/Settings/Services/ServiceConfig/ FiltersConfigForm.tsx
- 이 파일이 씀 (5): ui:components/Settings/Services/ServiceConfig/ FilterSectionCard.tsx, FiltersConfigForm.constants.ts, FiltersConfigForm.types.ts, FiltersConfigForm.utils.ts; ui:enums/ ServiceConnection.enum.ts

## FilterSectionCard.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/ServiceConfig/ FilterPatternField.tsx
- 이 파일이 씀 (14): ui-core:components/application/accordion/ accordion.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ChevronRight.tsx, Eye.tsx; ui:components/Settings/Services/ServiceConfig/ FilterConditionChip.tsx, FilterConditionComposer.tsx, FiltersConfigForm.constants.ts, FiltersConfigForm.types.ts, FiltersConfigForm.utils.ts; ui:components/common/Form/JSONSchema/JSONSchemaTemplate/ BooleanFieldTemplate.tsx

## FiltersConfigForm.constants.ts
- 이 파일을 씀 (5): ui:components/Settings/Services/ServiceConfig/ FilterConditionComposer.tsx, FilterPatternField.tsx, FilterSectionCard.tsx, FiltersConfigForm.tsx, FiltersConfigForm.utils.ts
- 이 파일이 씀 (8): ui-core:icons/ Code01.tsx, Database.tsx, FileCode01.tsx, FolderCode.tsx, LayersThree01.tsx, Table.tsx; ui:components/Settings/Services/ServiceConfig/ FiltersConfigForm.types.ts; ui:enums/ ServiceConnection.enum.ts

## FiltersConfigForm.interface.ts
- 이 파일을 씀 (4): ui:components/Settings/Services/ServiceConfig/ FiltersConfigForm.tsx; ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (2): ui:enums/ service.enum.ts; ui:interface/ service.interface.ts

## FiltersConfigForm.tsx
- 이 파일을 씀 (3): ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EditConnectionFormPage/ EditConnectionFormPage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (12): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ CheckCircle.tsx; ui:components/Settings/Services/ServiceConfig/ FilterPatternField.tsx, FiltersConfigForm.constants.ts, FiltersConfigForm.interface.ts, FiltersConfigForm.types.ts, FiltersConfigForm.utils.ts; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:hooks/ useApplicationStore.ts; ui:interface/ service.interface.ts; ui:utils/ JSONSchemaFormUtils.ts, ServiceConnectionUtils.ts

## FiltersConfigForm.types.ts
- 이 파일을 씀 (7): ui:components/Settings/Services/ServiceConfig/ FilterConditionChip.tsx, FilterConditionComposer.tsx, FilterPatternField.tsx, FilterSectionCard.tsx, FiltersConfigForm.constants.ts, FiltersConfigForm.tsx, FiltersConfigForm.utils.ts

## FiltersConfigForm.utils.ts
- 이 파일을 씀 (4): ui:components/Settings/Services/ServiceConfig/ FilterConditionChip.tsx, FilterPatternField.tsx, FilterSectionCard.tsx, FiltersConfigForm.tsx
- 이 파일이 씀 (7): ui-core:icons/ Table.tsx; ui:components/Settings/Services/ServiceConfig/ FiltersConfigForm.constants.ts, FiltersConfigForm.types.ts; ui:constants/ ServiceConnection.constants.ts; ui:enums/ ServiceConnection.enum.ts; ui:interface/ service.interface.ts; ui:utils/ ServiceConnectionUtils.ts
