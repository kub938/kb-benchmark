# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer/utils

온톨로지 그래프 유틸리티. 그래프 구성(graphBuilders), 레이아웃과 라우팅, 스타일, 충돌 하이라이트(conflictHighlight), 검색 하이라이트, 관계 유형 색상·카디널리티 계산을 담는다.

## askCollateSparkle.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/utils/ graphStyles.ts

## cardinalityLabelUtils.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/utils/ graphStyles.ts, ontologyComboAwarePolylineEdge.ts

## conflictHighlight.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/hooks/ useGraphData.ts; ui:components/OntologyExplorer/utils/ graphStyles.ts

## dataColumnLayout.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyDataGraph.tsx
- 이 파일이 씀 (1): ui:components/OntologyExplorer/utils/ dataGraphLayout.ts

## dataGraphLayout.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyDataGraph.tsx; ui:components/OntologyExplorer/utils/ dataColumnLayout.ts

## dataPanelView.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyDataGraph.tsx

## graphBuilders.ts
- 이 파일을 씀 (13): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyConceptDataAssets.tsx, OntologyDataGraph.tsx, OntologyEntityPanel.tsx, OntologyExplorer.tsx, OntologyNodeRelationsContent.tsx, buildOntologySlideoutEntityDetails.ts; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts, useOntologyTermDetails.ts; ui:components/OntologyExplorer/utils/ ontologyHealth.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:enums/ entity.enum.ts; ui:rest/ rdfAPI.interface.ts
- 쓰는 스키마 (7): schema:api/data/ ontologyDataGraph.json; schema:entity/ type.json; schema:entity/data/ glossary.json, glossaryTerm.json, metric.json; schema:type/ tagLabel.json, termRelation.json

## graphConfig.ts
- 이 파일을 씀 (6): ui:components/OntologyExplorer/ PortOverlay.component.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ layoutCalculations.ts, studioGraphLayout.ts, studioViewport.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ textMeasure.ts

## graphSearchHighlight.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useOntologyGraphDerived.ts
- 이 파일이 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## graphStyles.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyDataGraph.tsx, OntologyNodeRelationsContent.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts
- 이 파일이 씀 (10): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/OntologyExplorer/utils/ askCollateSparkle.ts, cardinalityLabelUtils.ts, conflictHighlight.ts, ontologyComboAwarePolylineEdge.ts, relationshipTypeUtils.ts, studioEditPortStyles.ts, textMeasure.ts; ui:utils/common/ cssColor.utils.ts; ui:utils/i18next/ LocalUtil.tsx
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

## ontologyHealth.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:utils/ FqnUtils.ts

## relationsGraphRouting.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ relationsGraphRouting.worker.ts

## relationsGraphRouting.worker.ts
- 이 파일이 씀 (1): ui:components/OntologyExplorer/utils/ relationsGraphRouting.ts

## relationshipTypeUtils.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/ OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts; ui:components/OntologyExplorer/utils/ graphStyles.ts, hierarchyGraphBuilder.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## studioEditPortStyles.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ graphStyles.ts
- 이 파일이 씀 (1): ui:constants/ constants.ts

## studioGraphLayout.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts
- 이 파일이 씀 (1): ui:components/OntologyExplorer/utils/ graphConfig.ts

## studioViewport.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts

## textMeasure.ts
- 이 파일을 씀 (3): ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts, graphStyles.ts
