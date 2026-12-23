# openmetadata-ui/src/main/resources/ui/src/components/discovery/knowledge-graph

지식 그래프 화면. KnowledgeGraph 캔버스와 도구 모음, 범례, 푸터, 상세 목록, 그룹 인스펙터, 보기 컨트롤, 빈 상태와 관계 상세 패널을 구성한다.

## KnowledgeGraph.interface.ts
- 이 파일을 씀 (19): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx, KnowledgeGraphBands.tsx, KnowledgeGraphDetailButtons.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphEmptyState.tsx, KnowledgeGraphFooter.tsx, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphRelationship.tsx, KnowledgeGraphStatus.tsx, KnowledgeGraphToolbar.tsx, KnowledgeGraphViewControls.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphExport.utils.ts, knowledgeGraphLayout.utils.ts, knowledgeGraphNavigation.utils.ts, knowledgeGraphOntology.utils.ts, knowledgeGraphPresentation.utils.ts
- 이 파일이 씀 (1): ui:interface/discovery/ knowledge-graph.interface.ts

## KnowledgeGraph.relations.ts
- 이 파일을 씀 (11): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphInspectorParts.tsx, KnowledgeGraphLegend.tsx, KnowledgeGraphRelationship.tsx, KnowledgeGraphToolbar.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphExport.utils.ts, knowledgeGraphPresentation.utils.ts
- 이 파일이 씀 (1): ui:interface/discovery/ knowledge-graph-relations.interface.ts

## KnowledgeGraph.tsx
- 이 파일을 씀 (1): ui:utils/ TableTabsUtils.tsx
- 이 파일이 씀 (27): ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphBands.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphEmptyState.tsx, KnowledgeGraphFooter.tsx, KnowledgeGraphLegend.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphStatus.tsx, KnowledgeGraphToolbar.tsx, KnowledgeGraphViewControls.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:constants/ constants.ts; ui:constants/discovery/ knowledge-graph.constants.ts; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts, useKnowledgeGraphData.ts, useKnowledgeGraphExplorer.ts; ui:rest/ rdfAPI.interface.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Export/ ExportUtils.ts; ui:utils/common/ cssColor.utils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphExport.utils.ts

## KnowledgeGraphBands.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (2): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts; ui:constants/discovery/ knowledge-graph.constants.ts

## KnowledgeGraphDetailButtons.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphFooter.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## KnowledgeGraphDetails.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts; ui:utils/ EntityNameUtils.ts, Fqn.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphNavigation.utils.ts, knowledgeGraphPresentation.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json, table.json

## KnowledgeGraphEmptyState.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## KnowledgeGraphFooter.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraphDetailButtons.tsx

## KnowledgeGraphGroupInspector.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphOverlays.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphInspectorParts.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphPresentation.utils.ts

## KnowledgeGraphInspectorParts.tsx
- 이 파일을 씀 (3): ui:components/discovery/knowledge-graph/ KnowledgeGraphGroupInspector.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphRelationship.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.relations.ts; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts

## KnowledgeGraphLegend.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (5): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.relations.ts

## KnowledgeGraphOverlays.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (17): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx, EntitySummaryPanel.interface.ts; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphInspectorParts.tsx, KnowledgeGraphRelationship.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:constants/discovery/ knowledge-graph.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphNavigation.utils.ts

## KnowledgeGraphRelationship.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphOverlays.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphInspectorParts.tsx

## KnowledgeGraphStatus.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## KnowledgeGraphToolbar.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ ExportGraphPanel.interface.ts, ExportGraphPanel.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts; ui:utils/ EntityNameUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts

## KnowledgeGraphViewControls.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts
