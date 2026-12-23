# openmetadata-ui-core-components/src/main/resources/ui/src/components/application/form-field

폼 필드 렌더링과 필드 도움말. FormFields, renderFieldElement가 FieldTypes별 입력을 그리고 FieldDocProvider, FieldDocPanel이 포커스된 필드의 문서를 보여 준다.

## field-doc-context.tsx
- 이 파일을 씀 (8): ui-core:components/ index.ts; ui-core:components/application/form-field/ field-doc-panel.tsx, field-doc-popover.tsx, form-field.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, TestCaseFormBody.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx

## field-doc-panel.tsx
- 이 파일을 씀 (2): ui-core:components/ index.ts; ui-core:components/base/form/ hook-form.tsx
- 이 파일이 씀 (2): ui-core:components/application/form-field/ field-doc-context.tsx; ui-core:i18n/ useCoreTranslation.ts

## field-doc-popover.tsx
- 이 파일을 씀 (2): ui-core:components/ index.ts; ui-core:components/base/form/ hook-form.tsx
- 이 파일이 씀 (3): ui-core:components/application/form-field/ field-doc-context.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:utils/ cx.ts

## form-field.tsx
- 이 파일을 씀 (16): ui-core:components/ index.ts; ui-core:stories/ FieldDoc.stories.tsx, FieldDocPanel.stories.tsx; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, TableDiffFields.tsx, TestCaseFormBody.tsx, TestCaseSchedulerSection.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormBody.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx, AddDomainFormExtensionFields.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/Modals/IconColorModal/ IconColorModal.tsx; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleIntervalStep.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx; ui:pages/TagsPage/ TagsForm.tsx
- 이 파일이 씀 (9): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.types.ts, form-item-label.tsx, render-field-element.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx

## form-field.types.ts
- 이 파일을 씀 (29): ui-core:components/ index.ts; ui-core:components/application/form-field/ form-field.tsx, render-field-element.tsx; ui-core:components/application/form-field/fields/ icon-picker-field.tsx; ui-core:stories/ FieldDoc.stories.tsx, FieldDocPanel.stories.tsx; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx, CreateMemoryModal.interface.ts; ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, TableDiffFields.tsx, TestCaseFormBody.tsx, TestCaseFormV1.interface.ts, TestCaseSchedulerSection.tsx, transformTestCaseFormData.ts; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormBody.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx, AddDomainForm.interface.ts, AddDomainFormExtensionFields.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/Modals/IconColorModal/ IconColorModal.tsx; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleIntervalStep.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.interface.ts, TestDefinitionFormBody.tsx, transformTestDefinitionFormData.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:pages/TagsPage/ TagsForm.tsx, TagsPage.interface.ts, tagFormFields.tsx; ui:utils/Domain/ DomainClassBase.ts
- 이 파일이 씀 (2): ui-core:components/application/form-field/fields/ cover-image-upload-field.tsx; ui-core:components/base/select/ select.tsx

## form-item-label.tsx
- 이 파일을 씀 (12): ui-core:components/ index.ts; ui-core:components/application/form-field/ form-field.tsx; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, TableDiffFields.tsx, TestCaseFormBody.tsx, TestCaseSchedulerSection.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormBody.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx, AddDomainFormExtensionFields.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx; ui:pages/TagsPage/ TagsForm.tsx
- 이 파일이 씀 (1): ui-core:components/base/tooltip/ tooltip.tsx

## render-field-element.tsx
- 이 파일을 씀 (1): ui-core:components/application/form-field/ form-field.tsx
- 이 파일이 씀 (12): ui-core:components/application/form-field/ form-field.types.ts; ui-core:components/application/form-field/fields/ color-picker-field.tsx, cover-image-upload-field.tsx, icon-picker-field.tsx; ui-core:components/base/autocomplete/ autocomplete.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select-native.tsx, select.tsx; ui-core:components/base/slider/ slider.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/toggle/ toggle.tsx
