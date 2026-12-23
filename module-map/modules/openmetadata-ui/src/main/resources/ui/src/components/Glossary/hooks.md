# openmetadata-ui/src/main/resources/ui/src/components/Glossary/hooks

용어집 폼이 쓰는 훅 모음. 사용자·팀·도메인 선택 옵션, 용어집 생성 서랍 useGlossaryCreateDrawer, 필드 설정, 접수 폼과 커스텀 속성 로딩을 둔다.

## useEntityReferenceOptions.tsx
- 이 파일을 씀 (9): ui:components/DataContract/ContractDetailFormTab/ ContractDetailFormTab.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:components/Glossary/hooks/ useGlossaryFormFields.ts; ui:components/governance/ontology/OntologyCreateForm/ OntologyCreateForm.tsx, OntologyCreateForm.utils.ts; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx; ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseReviewers.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupBulkStatusModal.tsx
- 이 파일이 씀 (14): ui-core:components/base/avatar/ avatar.tsx; ui-core:icons/ Teams.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts, AddGlossary.utils.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/common/ useDebouncedValue.ts; ui:rest/ domainAPI.ts, searchAPI.ts; ui:utils/ APIUtils.ts, ColorUtils.ts, EntityReferenceUtils.ts, SearchPureUtils.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## useGlossaryCreateDrawer.tsx
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx
- 이 파일이 씀 (10): ui:components/Glossary/AddGlossary/ AddGlossary.component.tsx, AddGlossary.interface.ts, AddGlossary.utils.ts; ui:components/Glossary/hooks/ useGlossaryTermIntakeForm.ts; ui:components/common/atoms/drawer/ useFormDrawer.tsx; ui:hooks/ useApplicationStore.ts, useDomainStore.ts; ui:rest/ glossaryAPI.ts; ui:utils/ FormDrawerUtils.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## useGlossaryFormFields.ts
- 이 파일을 씀 (2): ui:components/Glossary/AddGlossary/ AddGlossary.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx
- 이 파일이 씀 (6): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts, AddGlossary.utils.ts; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:constants/ regex.constants.ts; ui:context/RuleEnforcementProvider/ RuleEnforcementProvider.interface.ts

## useGlossaryTermIntakeForm.ts
- 이 파일을 씀 (4): ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts; ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx; ui:components/Glossary/hooks/ useGlossaryCreateDrawer.tsx
- 이 파일이 씀 (4): ui:rest/ intakeFormsAPI.ts, metadataTypeAPI.ts; ui:utils/ IntakeFormUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:governance/ intakeForm.json
