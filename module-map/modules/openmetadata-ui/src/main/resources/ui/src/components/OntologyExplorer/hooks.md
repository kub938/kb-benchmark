# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer/hooks

온톨로지 탐색기용 훅 모음. useOntologyExplorer, useOntologyGraph(G6 레이아웃), useGraphData, useOntologyEditLease, useOntologyBulkJobs 등이 있다.

## useGraphData.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (10): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphConfig.ts, graphStyles.ts, layoutCalculations.ts, relationshipTypeUtils.ts; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:utils/ EntityUtilClassBase.ts, ServiceUtilClassBase.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## useOntologyAiCapability.ts
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (1): ui:rest/ rdfAPI.ts

## useOntologyBulkJobs.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyBulkAuthoring.tsx
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyBulkAuthoring.utils.ts; ui:hooks/ usePollingEffect.ts; ui:rest/ ontologyAPI.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkJob.json

## useOntologyEditLease.ts
- 이 파일을 씀 (4): ui:components/OntologyExplorer/ OntologyEditLeaseStatus.tsx, OntologyMemoryReviewPanel.tsx; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx, OntologyExplorerPage.utils.ts
- 이 파일이 씀 (2): ui:rest/ ontologyAPI.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (1): schema:type/ ontologyEditLock.json

## useOntologyExplorer.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (13): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyStudio.utils.ts; ui:components/OntologyExplorer/hooks/ useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ glossaryAPI.ts, metricsAPI.ts, ontologyAPI.ts, rdfAPI.ts; ui:utils/ RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (6): schema:api/data/ ontologySummary.json; schema:entity/ type.json; schema:entity/data/ glossary.json, glossaryTerm.json, metric.json, relationshipType.json

## useOntologyGraph.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (10): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, PortOverlay.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphConfig.ts, graphStyles.ts, layoutCalculations.ts, studioGraphLayout.ts; ui:utils/ EntityUtilClassBase.ts, ServiceUtilClassBase.ts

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
