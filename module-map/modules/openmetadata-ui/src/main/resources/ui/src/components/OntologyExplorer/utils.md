# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer/utils

온톨로지 그래프 계산 유틸리티. graphBuilders 노드/엣지 생성, studioGraphLayout 배치, relationsGraphRouting 엣지 경로, 관계 유형 색, 내보내기 병합 ontologyExportMerge 를 가진다.

## askCollateSparkle.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/utils/ graphStyles.ts

## cardinalityLabelUtils.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/utils/ graphStyles.ts, ontologyComboAwarePolylineEdge.ts

## dataGraphLayout.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyDataGraph.tsx

## graphBuilders.ts
- 이 파일을 씀 (17): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyConceptDataAssets.tsx, OntologyDataGraph.tsx, OntologyDeleteImpactPanel.tsx, OntologyEntityPanel.tsx, OntologyExplorer.tsx, OntologyNodeRelationsContent.tsx, OntologyStudio.utils.ts, OntologyTermEditor.tsx, OntologyTermSelection.tsx, buildOntologySlideoutEntityDetails.ts; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts, useOntologyTermDetails.ts; ui:utils/governance/ontology/ OntologyNativeDataGraph.utils.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:enums/ entity.enum.ts; ui:rest/ rdfAPI.interface.ts
- 쓰는 스키마 (7): schema:api/data/ ontologyDataGraph.json; schema:entity/ type.json; schema:entity/data/ glossary.json, glossaryTerm.json, metric.json; schema:type/ tagLabel.json, termRelation.json

## graphConfig.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ layoutCalculations.ts, studioGraphLayout.ts; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.utils.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ textMeasure.ts

## graphSearchHighlight.ts
- 이 파일을 씀 (4): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useOntologyGraphDerived.ts; ui:components/governance/ontology/AllOntologiesGraphView/ AllOntologiesGraphView.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx
- 이 파일이 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## graphStyles.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyDataGraph.tsx, OntologyNodeRelationsContent.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts
- 이 파일이 씀 (9): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/OntologyExplorer/utils/ askCollateSparkle.ts, cardinalityLabelUtils.ts, ontologyComboAwarePolylineEdge.ts, relationshipTypeUtils.ts, studioEditPortStyles.ts, textMeasure.ts; ui:utils/common/ cssColor.utils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## hierarchyGraphBuilder.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyGraphDerived.ts
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ relationshipTypeUtils.ts

## layoutCalculations.ts
- 이 파일을 씀 (3): ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts

## ontologyComboAwarePolylineEdge.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/utils/ graphStyles.ts
- 이 파일이 씀 (1): ui:components/OntologyExplorer/utils/ cardinalityLabelUtils.ts

## ontologyExportMerge.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyImportExportModal.tsx
- 이 파일이 씀 (1): ui:rest/ rdfAPI.ts

## relationsGraphRouting.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts

## relationshipTypeUtils.ts
- 이 파일을 씀 (8): ui:components/OntologyExplorer/ OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx, OntologyStudio.utils.ts, OntologyTermEditor.tsx, OntologyVisualQueryBuilder.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts; ui:components/OntologyExplorer/utils/ graphStyles.ts, hierarchyGraphBuilder.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## studioEditPortStyles.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/utils/ graphStyles.ts
- 이 파일이 씀 (1): ui:constants/ constants.ts

## studioGraphLayout.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts
- 이 파일이 씀 (1): ui:components/OntologyExplorer/utils/ graphConfig.ts

## textMeasure.ts
- 이 파일을 씀 (3): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts, graphStyles.ts
