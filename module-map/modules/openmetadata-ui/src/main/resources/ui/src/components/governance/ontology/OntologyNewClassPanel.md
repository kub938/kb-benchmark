# openmetadata-ui/src/main/resources/ui/src/components/governance/ontology/OntologyNewClassPanel

온톨로지에 새 클래스를 추가하는 패널. 이름 검증(isValidLocalName, isAvailableClassName), 상속 속성 계산(inheritedClassProperties), 자체 속성 입력, placeNewClass 로 위치를 정한다.

## OntologyNewClassPanel.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx
- 이 파일이 씀 (26): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.interface.ts, AddGlossary.utils.ts; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.utils.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/governance/ontology/ useOntologyChangeSetApply.ts, useOntologyDraftGuard.ts; ui:rest/ ontologyAPI.ts; ui:utils/ EntityReferenceUtils.ts; ui:utils/governance/ontology/ OntologyAuthoring.utils.ts, OntologyNativeChangeSet.utils.ts, OntologyStudioModel.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontology.json

## OntologyNewClassPanel.utils.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx
- 이 파일이 씀 (4): ui:components/OntologyExplorer/utils/ graphConfig.ts; ui:utils/governance/ontology/ OntologyAuthoring.utils.ts, OntologyNativeChangeSet.utils.ts, OntologyStudioModel.utils.ts
