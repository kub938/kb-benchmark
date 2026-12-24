# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer/hooks

온톨로지 탐색기의 훅. useOntologyExplorer, useGraphData, useOntologyGraph 가 그래프 데이터 구성, G6 렌더링, 편집(useOntologyGraphEdit), 용어 상세 조회를 맡는다.

## useGraphData.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (11): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ conflictHighlight.ts, graphBuilders.ts, graphConfig.ts, graphStyles.ts, layoutCalculations.ts, relationshipTypeUtils.ts; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:utils/ EntityUtilClassBase.ts, ServiceUtilClassBase.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## useOntologyExplorer.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (14): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useOntologyGraphDerived.ts, useRelationPages.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, ontologyHealth.ts; ui:enums/ entity.enum.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ glossaryAPI.ts, metricsAPI.ts, ontologyAPI.ts, rdfAPI.ts; ui:utils/ RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (6): schema:api/data/ ontologySummary.json; schema:entity/ type.json; schema:entity/data/ glossary.json, glossaryTerm.json, metric.json, relationshipType.json

## useOntologyGraph.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (14): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, PortOverlay.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphConfig.ts, graphStyles.ts, layoutCalculations.ts, relationsGraphRouting.ts, studioEditPortStyles.ts, studioGraphLayout.ts, studioViewport.ts, textMeasure.ts; ui:utils/ EntityUtilClassBase.ts, ServiceUtilClassBase.ts

## useOntologyGraphDerived.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts
- 이 파일이 씀 (6): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphSearchHighlight.ts, hierarchyGraphBuilder.ts, layoutCalculations.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## useOntologyGraphEdit.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ PortOverlay.component.tsx

## useOntologyTermDetails.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyNodeRelationsContent.tsx
- 이 파일이 씀 (2): ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:rest/ glossaryAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## useRelationPages.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:rest/ glossaryAPI.ts
- 쓰는 스키마 (1): schema:api/data/ glossaryTermRelationGraph.json
