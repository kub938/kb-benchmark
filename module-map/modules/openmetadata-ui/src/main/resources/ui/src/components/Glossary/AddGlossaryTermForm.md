# openmetadata-ui/src/main/resources/ui/src/components/Glossary/AddGlossaryTermForm

용어집 용어 추가 폼. AddGlossaryTermForm 과 GlossaryTermIntakeFields 가 입력과 커스텀 속성을 받고, getGlossaryTermFqn 이 FQN 을 만든다.

## AddGlossaryTermForm.component.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermModal/ GlossaryTermModal.component.tsx
- 이 파일이 씀 (22): ui-core:components/application/form-field/ form-field.types.ts; ui-core:components/application/form-field/fields/ color-picker-field.tsx, icon-picker-field.tsx; ui-core:components/application/owner/ owner.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts, AddGlossaryTermForm.utils.ts, GlossaryTermIntakeFields.component.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, GlossaryTermPicker.tsx; ui:components/common/IconPicker/ IconPicker.constants.ts; ui:constants/ Form.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useEntityRules.ts; ui:interface/ FormUtils.interface.ts; ui:rest/ intakeFormsAPI.ts, metadataTypeAPI.ts; ui:utils/ EntityNameUtils.ts, GlossaryPureUtils.ts, IntakeFormUtils.ts, ToastUtils.ts, formUtils.tsx
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/data/ container.json, glossaryTerm.json; schema:governance/ intakeForm.json

## AddGlossaryTermForm.interface.ts
- 이 파일을 씀 (3): ui:components/Glossary/ GlossaryV1.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:components/Glossary/GlossaryTermModal/ GlossaryTermModal.component.tsx
- 이 파일이 씀 (2): ui:components/Glossary/AddGlossaryTermForm/ GlossaryTermIntakeFields.component.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx
- 쓰는 스키마 (5): schema:api/data/ createGlossaryTerm.json; schema:entity/ type.json; schema:entity/data/ glossaryTerm.json; schema:governance/ intakeForm.json; schema:type/ entityLineage.json

## AddGlossaryTermForm.utils.ts
- 이 파일을 씀 (1): ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## GlossaryTermIntakeFields.component.tsx
- 이 파일을 씀 (2): ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx, AddGlossaryTermForm.interface.ts
- 이 파일이 씀 (5): ui-core:components/base/form/ hook-form.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.interface.ts, AddDomainFormExtensionFields.tsx, AddDomainFormExtensionFields.utils.ts; ui:utils/ CustomProperty.utils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:governance/ intakeForm.json
