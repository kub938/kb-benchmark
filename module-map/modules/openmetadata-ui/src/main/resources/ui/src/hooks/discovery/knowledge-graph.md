# openmetadata-ui/src/main/resources/ui/src/hooks/discovery/knowledge-graph

지식 그래프 캔버스를 G6 로 그리는 훅. useKnowledgeGraphCanvas, 데이터·컬럼·온톨로지 조회 훅, 선택·확대·링 상태와 KnowledgeGraphNode 를 둔다.

## KnowledgeGraphCanvas.utils.ts
- 이 파일을 씀 (3): ui:hooks/discovery/knowledge-graph/ useCanvasResize.ts, useCanvasSelection.ts, useKnowledgeGraphCanvas.ts
- 이 파일이 씀 (3): ui:interface/discovery/ knowledge-graph-relations.interface.ts, knowledge-graph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts

## KnowledgeGraphNode.tsx
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts
- 이 파일이 씀 (2): ui:interface/discovery/ knowledge-graph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts

## ensureG6NodeRegistered.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts

## useCanvasResize.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts
- 이 파일이 씀 (1): ui:hooks/discovery/knowledge-graph/ KnowledgeGraphCanvas.utils.ts

## useCanvasRings.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts
- 이 파일이 씀 (1): ui:interface/discovery/ knowledge-graph.interface.ts

## useCanvasSelection.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts
- 이 파일이 씀 (1): ui:hooks/discovery/knowledge-graph/ KnowledgeGraphCanvas.utils.ts

## useCanvasWheel.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts

## useKnowledgeGraphCanvas.ts
- 이 파일을 씀 (3): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphOverlays.utils.ts
- 이 파일이 씀 (11): ui:constants/discovery/ knowledge-graph.constants.ts; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:hooks/discovery/knowledge-graph/ KnowledgeGraphCanvas.utils.ts, KnowledgeGraphNode.tsx, ensureG6NodeRegistered.ts, useCanvasResize.ts, useCanvasRings.ts, useCanvasSelection.ts, useCanvasWheel.ts; ui:interface/discovery/ knowledge-graph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts

## useKnowledgeGraphColumns.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphExplorer.ts
- 이 파일이 씀 (1): ui:rest/ tableAPI.ts
- 쓰는 스키마 (1): schema:type/ include.json

## useKnowledgeGraphData.ts
- 이 파일을 씀 (3): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphExplorer.ts, useKnowledgeGraphOntology.ts
- 이 파일이 씀 (4): ui:interface/discovery/ knowledge-graph.interface.ts; ui:rest/ rdfAPI.interface.ts, rdfAPI.ts; ui:utils/discovery/knowledge-graph/ knowledgeGraphPresentation.utils.ts

## useKnowledgeGraphExplorer.ts
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (7): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphColumns.ts, useKnowledgeGraphData.ts, useKnowledgeGraphOntology.ts; ui:interface/discovery/ knowledge-graph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphOntology.utils.ts, knowledgeGraphPresentation.utils.ts

## useKnowledgeGraphOntology.ts
- 이 파일을 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphExplorer.ts
- 이 파일이 씀 (5): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphData.ts; ui:interface/discovery/ knowledge-graph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphOntology.utils.ts, knowledgeGraphPresentation.utils.ts
