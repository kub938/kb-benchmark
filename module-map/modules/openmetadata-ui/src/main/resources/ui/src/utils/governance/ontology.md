# openmetadata-ui/src/main/resources/ui/src/utils/governance/ontology

온톨로지 스튜디오 유틸리티. 모델(OntologyStudioModel), 범위, 관계 유형 카탈로그, 데이터 그래프, SPARQL 쿼리 생성, 개념 바인딩, 새 클래스 변경 세트, 페이지 순회를 다룬다.

## OntologyAuthoring.utils.ts
- 이 파일을 씀 (6): ui:components/governance/ontology/OntologyConceptEditor/ OntologyConceptEditor.utils.ts; ui:components/governance/ontology/OntologyCreateForm/ OntologyCreateForm.utils.ts; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx, OntologyNewClassPanel.utils.ts; ui:components/governance/ontology/OntologyPropertyEditor/ OntologyPropertyEditor.tsx, OntologyPropertyEditor.utils.ts

## OntologyConceptBindings.utils.ts
- 이 파일을 씀 (4): ui:components/governance/ontology/OntologyConceptInspector/ OntologyColumnBindingEditor.tsx, OntologyConceptAssets.tsx, OntologyPropertyBindings.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyNativeDataMode.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:interface/governance/ontology/ ontologyConceptBindings.types.ts; ui:utils/ Fqn.ts, RouterUtils.ts
- 쓰는 스키마 (3): schema:api/data/ updateOntologyConceptBinding.json; schema:entity/data/ table.json; schema:type/ entityReference.json

## OntologyNativeChangeSet.utils.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx, OntologyNewClassPanel.utils.ts
- 이 파일이 씀 (1): ui:utils/governance/ontology/ OntologyStudioModel.utils.ts
- 쓰는 스키마 (2): schema:api/data/ createOntologyChangeSet.json; schema:entity/data/ ontology.json

## OntologyNativeDataGraph.utils.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyGraphView/ OntologyNativeDataMode.tsx; ui:hooks/governance/ontology/ useNativeOntologyDataGraph.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (2): schema:api/data/ nativeOntologyDataGraphPage.json, nativeOntologyDataGraphPageRequest.json

## OntologyNativeQuery.utils.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyVisualQueryBuilder.tsx
- 이 파일이 씀 (1): ui:utils/governance/ontology/ OntologyStudioModel.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ ontologyAxiom.json, ontologyConcept.json

## OntologyNativeRelation.utils.ts
- 이 파일을 씀 (3): ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx, OntologyConceptLiveData.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ RelationshipTypePicker.interface.ts; ui:utils/governance/ontology/ OntologyStudioModel.utils.ts
- 쓰는 스키마 (6): schema:api/data/ createOntologyAxiom.json, createOntologyProperty.json, createRelationshipType.json; schema:entity/data/ ontologyConcept.json, ontologyProperty.json, relationshipType.json

## OntologyPaging.utils.ts
- 이 파일을 씀 (3): ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx; ui:hooks/governance/ontology/ useOntologyStudioModel.ts, useOntologyStudioScopes.ts

## OntologyStudioModel.utils.ts
- 이 파일을 씀 (11): ui:components/OntologyExplorer/ OntologyVisualQueryBuilder.tsx; ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyConceptInspector/ OntologyConceptInspector.tsx, OntologyConceptLiveData.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx, OntologyNewClassPanel.utils.ts; ui:hooks/governance/ontology/ useOntologyStudioModel.ts; ui:utils/governance/ontology/ OntologyNativeChangeSet.utils.ts, OntologyNativeQuery.utils.ts, OntologyNativeRelation.utils.ts
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (6): schema:api/data/ createOntologyAxiom.json, createOntologyProperty.json; schema:entity/data/ ontology.json, ontologyAxiom.json, ontologyConcept.json, ontologyProperty.json

## OntologyStudioScope.utils.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyStudioScopeMenu/ OntologyStudioScopeMenu.tsx; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
