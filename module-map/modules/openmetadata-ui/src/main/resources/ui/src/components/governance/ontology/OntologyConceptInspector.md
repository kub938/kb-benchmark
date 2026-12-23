# openmetadata-ui/src/main/resources/ui/src/components/governance/ontology/OntologyConceptInspector

온톨로지 개념 인스펙터. 개념 자산, 컬럼 바인딩 편집, 속성 바인딩, 라이브 데이터 탐색(getSearchAroundSteps), 상태 라벨을 보여 준다.

## OntologyColumnBindingEditor.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyConceptInspector/ OntologyPropertyBindings.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Search.tsx; ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptSection.tsx; ui:hooks/ useAppMode.ts; ui:hooks/common/ useDebouncedValue.ts; ui:hooks/governance/ontology/ useOntologyConceptBindings.ts; ui:rest/ tableAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/governance/ontology/ OntologyConceptBindings.utils.ts
- 쓰는 스키마 (2): schema:api/data/ updateOntologyConceptBinding.json; schema:type/ include.json

## OntologyConceptAssets.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx
- 이 파일이 씀 (23): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx; ui:components/OntologyExplorer/ OntologyDataAssetPicker.tsx, OntologyInspectorSection.tsx; ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptSection.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useOntologyConceptBindings.ts; ui:hooks/popover/ useAnchoredConfirm.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:interface/governance/ontology/ ontologyConceptBindings.types.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/governance/ontology/ OntologyConceptBindings.utils.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## OntologyConceptInspector.constants.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx
- 쓰는 스키마 (1): schema:entity/data/ ontologyConcept.json

## OntologyConceptInspector.tsx
- 이 파일을 씀 (2): ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx
- 이 파일이 씀 (28): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowLeft.tsx, BookClosed.tsx, ChevronRight.tsx, Edit05.tsx, Plus.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyInspectorSection.tsx, RelationshipTypePicker.component.tsx, RelationshipTypePicker.interface.ts; ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptAssets.tsx, OntologyConceptInspector.constants.ts, OntologyConceptLiveData.tsx, OntologyConceptSection.tsx, OntologyPropertyBindings.tsx; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useOntologyConceptBindings.ts; ui:utils/ EntityNameUtils.ts; ui:utils/governance/ontology/ OntologyNativeRelation.utils.ts, OntologyStudioModel.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontologyConcept.json

## OntologyConceptLiveData.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx
- 이 파일이 씀 (17): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, Copy01.tsx, SearchRefraction.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyInspectorSection.tsx; ui:hooks/ useClipBoard.ts; ui:rest/ ontologyAPI.ts; ui:utils/ OntologyExplorerClassBase.ts, StringUtils.ts; ui:utils/governance/ontology/ OntologyNativeRelation.utils.ts, OntologyStudioModel.utils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyConceptQuery.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json

## OntologyConceptSection.tsx
- 이 파일을 씀 (3): ui:components/governance/ontology/OntologyConceptInspector/ OntologyColumnBindingEditor.tsx, OntologyConceptAssets.tsx, OntologyConceptInspector.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx, Plus.tsx

## OntologyPropertyBindings.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Link01.tsx, Plus.tsx, Trash01.tsx; ui:components/governance/ontology/OntologyConceptInspector/ OntologyColumnBindingEditor.tsx; ui:hooks/governance/ontology/ useOntologyConceptBindings.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/governance/ontology/ OntologyConceptBindings.utils.ts
- 쓰는 스키마 (1): schema:api/data/ updateOntologyConceptBinding.json
