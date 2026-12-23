# openmetadata-ui/src/main/resources/ui/src/interface/discovery

지식 그래프와 탐색 화면의 타입. 노드, 간선, 표현 방식 타입과 RDF 관계를 여섯 분류로 접는 classifyRelation, getRelationStyle 함수가 있다.

## explore.interface.ts
- 이 파일을 씀 (14): ui:components/Explore/ ExplorePage.interface.ts, ExploreQuickFilters.interface.ts; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.component.tsx; ui:components/ExploreV1/ ExploreV1.component.tsx; ui:components/GlobalSearchBar/ GlobalSearchBar.tsx; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:interface/ store.interface.ts; ui:pages/ExplorePage/ ExplorePageV1.component.tsx; ui:rest/ lineageAPI.ts, miscAPI.ts; ui:utils/ ExplorePureUtils.ts, ExploreUtils.tsx, SearchClassBase.ts
- 이 파일이 씀 (1): ui:enums/ search.enum.ts

## knowledge-graph-relations.interface.ts
- 이 파일을 씀 (3): ui:components/discovery/knowledge-graph/ KnowledgeGraph.relations.ts; ui:hooks/discovery/knowledge-graph/ KnowledgeGraphCanvas.utils.ts; ui:interface/discovery/ knowledge-graph.interface.ts
- 이 파일이 씀 (2): ui:interface/discovery/ knowledge-graph.interface.ts; ui:utils/common/ cssColor.utils.ts

## knowledge-graph.interface.ts
- 이 파일을 씀 (12): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraphOverlays.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx, MemberVisual.tsx; ui:hooks/discovery/knowledge-graph/ KnowledgeGraphCanvas.utils.ts, KnowledgeGraphNode.tsx, useCanvasRings.ts, useKnowledgeGraphCanvas.ts, useKnowledgeGraphData.ts, useKnowledgeGraphExplorer.ts, useKnowledgeGraphOntology.ts; ui:interface/discovery/ knowledge-graph-relations.interface.ts
- 이 파일이 씀 (3): ui:interface/discovery/ knowledge-graph-relations.interface.ts; ui:rest/ rdfAPI.interface.ts; ui:types/ knowledgeGraph.types.ts
- 쓰는 스키마 (2): schema:api/rdf/ entityGraph.json; schema:entity/ type.json
