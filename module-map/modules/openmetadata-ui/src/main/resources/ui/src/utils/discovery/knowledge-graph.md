# openmetadata-ui/src/main/resources/ui/src/utils/discovery/knowledge-graph

지식 그래프 유틸리티. ELK 와 방사형 배치, 간선 경로(routeGraphEdges), 온톨로지 범위, 노드 이동 링크, 내보내기 행, 표시 필터와 커버리지 주석을 처리한다.

## knowledge-graph.utils.ts
- 이 파일을 씀 (12): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphInspectorParts.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphToolbar.tsx; ui:hooks/discovery/knowledge-graph/ KnowledgeGraphCanvas.utils.ts, KnowledgeGraphNode.tsx, useKnowledgeGraphCanvas.ts, useKnowledgeGraphExplorer.ts, useKnowledgeGraphOntology.ts; ui:utils/discovery/knowledge-graph/ knowledgeGraphPresentation.utils.ts
- 이 파일이 씀 (10): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts; ui:constants/ constants.ts; ui:constants/discovery/ knowledge-graph.constants.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityLinkUtils.ts, EntityNameUtils.ts; ui:utils/Lineage/Layout/ELKUtil/ ELKUtil.ts; ui:utils/common/ cssColor.utils.ts; ui:utils/discovery/knowledge-graph/ knowledgeGraphLayout.utils.ts

## knowledgeGraphExport.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (2): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts

## knowledgeGraphLayout.utils.ts
- 이 파일을 씀 (1): ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts
- 이 파일이 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## knowledgeGraphNavigation.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/knowledge-graph/ KnowledgeGraphDetails.tsx, KnowledgeGraphOverlays.tsx
- 이 파일이 씀 (5): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityLinkUtils.ts, FqnUtils.ts, RouterUtils.ts

## knowledgeGraphOntology.utils.ts
- 이 파일을 씀 (2): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphExplorer.ts, useKnowledgeGraphOntology.ts
- 이 파일이 씀 (2): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledgeGraphPresentation.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## knowledgeGraphPresentation.utils.ts
- 이 파일을 씀 (6): ui:components/discovery/knowledge-graph/ KnowledgeGraphDetails.tsx, KnowledgeGraphGroupInspector.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphExplorer.ts, useKnowledgeGraphOntology.ts; ui:utils/discovery/knowledge-graph/ knowledgeGraphOntology.utils.ts
- 이 파일이 씀 (4): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts; ui:utils/ Fqn.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts
