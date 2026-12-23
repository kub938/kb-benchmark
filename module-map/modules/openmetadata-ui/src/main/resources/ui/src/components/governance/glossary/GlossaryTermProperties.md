# openmetadata-ui/src/main/resources/ui/src/components/governance/glossary/GlossaryTermProperties

용어집 용어의 커스텀 속성 UI. 속성 목록·행, 추가·수정·삭제 모달, 타입별 값 입력과 영향 확인 모달을 둔다.

## GlossaryAddMenuItemLabel.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx

## GlossaryTermProperties.tsx
- 이 파일을 씀 (2): ui:utils/ GlossaryUtils.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (14): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyDeleteModal.tsx, GlossaryTermPropertyModal.tsx, GlossaryTermPropertyRow.tsx; ui:utils/ PermissionDerivation.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json

## GlossaryTermPropertiesFormSection.tsx
- 이 파일을 씀 (1): ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CornerDownRight.tsx, Plus.tsx, XClose.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyEntityTypesField.tsx, GlossaryTermPropertyTypeTile.tsx, GlossaryTermPropertyValueInput.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts, GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyCounts.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ constants.ts; ui:utils/governance/glossary/ GlossaryTermProperties.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## GlossaryTermPropertyDateValue.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyValueInput.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/application/date-picker/ date-picker.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ hint-text.tsx, label.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts

## GlossaryTermPropertyDeleteModal.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermProperties.tsx
- 이 파일이 씀 (7): ui:components/Glossary/ useGlossary.store.ts; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:hooks/governance/glossary/ useGlossaryTermPropertyPatch.ts; ui:rest/ glossaryAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (2): schema:api/data/ glossaryTermPropertyImpact.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyEntityTypesField.tsx
- 이 파일을 씀 (2): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertiesFormSection.tsx, GlossaryTermPropertyFields.tsx
- 이 파일이 씀 (3): ui-core:/ index.ts; ui:constants/ CustomProperty.constants.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts

## GlossaryTermPropertyEnumField.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyFields.tsx
- 이 파일이 씀 (2): ui-core:components/base/input/ input.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts

## GlossaryTermPropertyFields.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyModal.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyEntityTypesField.tsx, GlossaryTermPropertyEnumField.tsx, GlossaryTermPropertyTypeField.tsx, GlossaryTermPropertyValueInput.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts, GlossaryTermProperties.types.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyImpactModal.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyModal.tsx
- 이 파일이 씀 (4): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## GlossaryTermPropertyMarkdownValue.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyValueInput.tsx
- 이 파일이 씀 (6): ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts

## GlossaryTermPropertyModal.tsx
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermProperties.tsx
- 이 파일이 씀 (11): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/Glossary/ useGlossary.store.ts; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyFields.tsx, GlossaryTermPropertyImpactModal.tsx; ui:hooks/governance/glossary/ useGlossaryTermPropertyPatch.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyReferenceValue.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyValueInput.tsx
- 이 파일이 씀 (5): ui-core:/ index.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts

## GlossaryTermPropertyRow.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermProperties.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertySourceCell.tsx, GlossaryTermPropertyTypeTile.tsx, GlossaryTermPropertyValueCell.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts, GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## GlossaryTermPropertySelectValue.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyValueInput.tsx
- 이 파일이 씀 (2): ui-core:/ index.ts; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertySourceCell.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyRow.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ CornerDownRight.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts

## GlossaryTermPropertyTextValue.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyValueInput.tsx
- 이 파일이 씀 (3): ui-core:components/base/input/ input.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts, GlossaryTermProperties.types.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyTypeField.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyFields.tsx
- 이 파일이 씀 (4): ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyTypeTile.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyTypeTile.tsx
- 이 파일을 씀 (3): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertiesFormSection.tsx, GlossaryTermPropertyRow.tsx, GlossaryTermPropertyTypeField.tsx
- 이 파일이 씀 (1): ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyValueCell.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyRow.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AlertCircle.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ glossaryTermProperty.json

## GlossaryTermPropertyValueInput.tsx
- 이 파일을 씀 (2): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertiesFormSection.tsx, GlossaryTermPropertyFields.tsx
- 이 파일이 씀 (6): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyDateValue.tsx, GlossaryTermPropertyMarkdownValue.tsx, GlossaryTermPropertyReferenceValue.tsx, GlossaryTermPropertySelectValue.tsx, GlossaryTermPropertyTextValue.tsx; ui:utils/governance/glossary/ GlossaryTermProperties.types.ts
- 쓰는 스키마 (1): schema:type/ glossaryTermProperty.json
