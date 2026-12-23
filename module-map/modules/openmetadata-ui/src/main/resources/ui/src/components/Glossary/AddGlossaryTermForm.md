# openmetadata-ui/src/main/resources/ui/src/components/Glossary/AddGlossaryTermForm

용어집 용어 추가 폼(AddGlossaryTermForm). 폼 값을 getGlossaryTermFormValues 로 채우고 관련 용어와 확장 속성을 buildGlossaryTermSavePayload 로 저장 payload 에 담는다.

## AddGlossaryTermForm.component.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx
- 이 파일이 씀 (24): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.interface.ts, AddDomainFormExtensionFields.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts, AddGlossaryTermForm.utils.ts; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx, useGlossaryFormFields.ts; ui:components/Tag/TagSelector/ TagSelector.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTermPicker.tsx; ui:components/common/IconPicker/ IconPicker.constants.ts; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertiesFormSection.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useEntityRules.ts; ui:utils/ GlossaryPureUtils.ts

## AddGlossaryTermForm.interface.ts
- 이 파일을 씀 (6): ui:components/Glossary/ GlossaryV1.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx, AddGlossaryTermForm.utils.ts; ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx, GlossaryTermDrawer.types.ts; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertiesFormSection.tsx
- 이 파일이 씀 (5): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts; ui:components/Glossary/hooks/ useGlossaryTermIntakeForm.ts; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts
- 쓰는 스키마 (3): schema:api/data/ createGlossaryTerm.json; schema:entity/data/ glossaryTerm.json; schema:type/ entityLineage.json

## AddGlossaryTermForm.utils.ts
- 이 파일을 씀 (2): ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx
- 이 파일이 씀 (9): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Glossary/AddGlossary/ AddGlossary.utils.ts; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, IntakeFormExtensionUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/data/ container.json, glossaryTerm.json
