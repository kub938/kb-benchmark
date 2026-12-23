# openmetadata-ui/src/main/resources/ui/src/components/TestLibrary/TestDefinitionForm

테스트 라이브러리에서 테스트 정의를 만들고 수정하는 폼. transformTestDefinitionFormData 가 폼 값을 생성 payload 와 편집 패치로 바꾼다.

## TestDefinitionForm.component.tsx
- 이 파일을 씀 (2): ui:components/TestLibrary/TestDefinitionList/ TestDefinitionList.component.tsx; ui:components/observability/TestLibrary/ TestLibraryPage.tsx
- 이 파일이 씀 (18): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.interface.ts, TestDefinitionFormBody.tsx, transformTestDefinitionFormData.ts; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/ServiceDocPanel/ ServiceDocPanel.tsx; ui:components/common/atoms/drawer/ AiFormModal.tsx, useFormDrawer.tsx; ui:constants/ service-guide.constant.ts; ui:enums/ service.enum.ts; ui:rest/ testAPI.ts; ui:utils/ TestDefinitionUtils.ts, ToastUtils.ts, formPureUtils.ts; ui:utils/DataQuality/ FormHintDocUtils.ts

## TestDefinitionForm.interface.ts
- 이 파일을 씀 (3): ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx, TestDefinitionFormBody.tsx, transformTestDefinitionFormData.ts
- 이 파일이 씀 (1): ui-core:components/application/form-field/ form-field.types.ts
- 쓰는 스키마 (1): schema:tests/ testDefinition.json

## TestDefinitionFormBody.tsx
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ CodeEditor.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.interface.ts, testDefinitionFormDocs.ts; ui:constants/ service-guide.constant.ts; ui:enums/ codemirror.enum.ts; ui:hooks/ useDataQualityDimensions.ts; ui:utils/ DataQualityDimensionUtils.ts; ui:utils/DataQuality/ FormFieldDocs.ts
- 쓰는 스키마 (2): schema:entity/services/ databaseService.json; schema:tests/ testDefinition.json

## testDefinitionFormDocs.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx

## transformTestDefinitionFormData.ts
- 이 파일을 씀 (1): ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.component.tsx
- 이 파일이 씀 (2): ui-core:components/application/form-field/ form-field.types.ts; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionForm.interface.ts
- 쓰는 스키마 (2): schema:api/tests/ createTestDefinition.json; schema:tests/ testDefinition.json
