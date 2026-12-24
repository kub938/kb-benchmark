# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer/hooks

온톨로지 탐색기 훅. useOntologyExplorer, useOntologyGraph(G6 레이아웃), useGraphDataBuilder(mergeEdges), useOntologyGraphDerived 를 둔다.

## useGraphData.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (9): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ entityIconUrls.ts, graphConfig.ts, graphStyles.ts, layoutCalculations.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ EntityUtilClassBase.ts; ui:utils/Glossary/ glossaryTermRelationUtils.ts
- 쓰는 스키마 (1): schema:configuration/ glossaryTermRelationSettings.json

## useOntologyExplorer.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (15): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ glossaryAPI.ts, metricsAPI.ts, rdfAPI.ts, searchAPI.ts, settingConfigAPI.ts; ui:utils/ RouterUtils.ts, SearchPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json, metric.json

## useOntologyGraph.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (7): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ entityIconUrls.ts, graphConfig.ts, graphStyles.ts, layoutCalculations.ts; ui:utils/ EntityUtilClassBase.ts

## useOntologyGraphDerived.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts
- 이 파일이 씀 (7): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphSearchHighlight.ts, hierarchyGraphBuilder.ts, layoutCalculations.ts; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ glossary.json
