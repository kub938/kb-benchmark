# openmetadata-ui/src/main/resources/ui/src/components/governance/ontology/OntologyGraphView

온톨로지 그래프 보기 OntologyGraphView. 모드 탭(GRAPH_MODES), 검색 슬롯 컨텍스트, 네이티브 데이터 모드(OntologyNativeDataMode), 모델 통계를 다룬다.

## OntologyGraphModeTabs.tsx
- 이 파일을 씀 (2): ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx
- 이 파일이 씀 (2): ui-core:components/application/tabs/ tabs.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.constants.ts

## OntologyGraphSearchSlot.context.ts
- 이 파일을 씀 (3): ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx

## OntologyGraphView.constants.ts
- 이 파일을 씀 (4): ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphModeTabs.tsx, OntologyGraphView.tsx, OntologyNativeDataMode.tsx

## OntologyGraphView.tsx
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyStudioWorkspace/ OntologyStudioWorkspace.tsx; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (44): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Search.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyControlButtons.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyGraphG6.tsx, OntologyHealthPanel.tsx, OntologyStudio.utils.ts, OntologyTreeView.tsx, RelationshipTypePicker.constants.ts; ui:components/OntologyExplorer/utils/ graphSearchHighlight.ts; ui:components/governance/ontology/OntologyConceptEditor/ OntologyConceptEditor.tsx; ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx; ui:components/governance/ontology/OntologyEmptyCard/ OntologyEmptyCard.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphModeTabs.tsx, OntologyGraphSearchSlot.context.ts, OntologyGraphView.constants.ts, OntologyNativeDataMode.tsx; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx, OntologyNewClassPanel.utils.ts; ui:context/OntologyDraft/ OntologyDraftContext.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useOntologyDraftGuard.ts, useOntologyStudioModel.ts; ui:hooks/useEntityPermissions/ useBulkEntityPermissions.ts, useEntityPermissions.ts; ui:rest/ ontologyAPI.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts; ui:utils/governance/ontology/ OntologyNativeRelation.utils.ts, OntologyPaging.utils.ts, OntologyStudioModel.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ ontology.json, relationshipType.json

## OntologyNativeDataMode.tsx
- 이 파일을 씀 (2): ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx
- 이 파일이 씀 (11): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyDataGraph.tsx, OntologyExplorer.interface.ts; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.constants.ts; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useNativeOntologyDataGraph.ts; ui:utils/governance/ontology/ OntologyConceptBindings.utils.ts, OntologyNativeDataGraph.utils.ts
