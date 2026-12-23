# openmetadata-ui/src/main/resources/ui/src/components/Glossary/AddGlossary

용어집 추가 화면(AddGlossary). 폼 기본값과 소유자, 검토자 변환, transformGlossaryFormData 로 생성 요청을 만들고 소유자 규칙 위반을 확인한다.

## AddGlossary.component.tsx
- 이 파일을 씀 (1): ui:components/Glossary/hooks/ useGlossaryCreateDrawer.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.interface.ts, AddDomainFormExtensionFields.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx, useGlossaryFormFields.ts; ui:components/Tag/TagSelector/ TagSelector.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useEntityRules.ts

## AddGlossary.interface.ts
- 이 파일을 씀 (9): ui:components/DataContract/ContractDetailFormTab/ ContractDetailFormTab.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.component.tsx, AddGlossary.utils.ts; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx, useGlossaryCreateDrawer.tsx, useGlossaryFormFields.ts; ui:components/governance/ontology/OntologyCreateForm/ OntologyCreateForm.utils.ts; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx
- 이 파일이 씀 (2): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Glossary/hooks/ useGlossaryTermIntakeForm.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ tagLabel.json

## AddGlossary.utils.ts
- 이 파일을 씀 (9): ui:components/DataContract/ContractDetailFormTab/ ContractDetailFormTab.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.utils.ts; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx, useGlossaryCreateDrawer.tsx, useGlossaryFormFields.ts; ui:components/governance/ontology/OntologyCreateForm/ OntologyCreateForm.utils.ts; ui:components/governance/ontology/OntologyNativeLibraryDetail/ OntologyNativeLibraryDetail.utils.ts; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx; ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyNativeImportPanel.utils.ts
- 이 파일이 씀 (4): ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, IntakeFormExtensionUtils.ts
- 쓰는 스키마 (2): schema:api/data/ createGlossary.json; schema:entity/ type.json
