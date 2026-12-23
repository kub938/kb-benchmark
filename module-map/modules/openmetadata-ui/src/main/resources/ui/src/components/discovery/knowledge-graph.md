# openmetadata-ui/src/main/resources/ui/src/components/discovery/knowledge-graph

지식 그래프 화면 KnowledgeGraph. 그래프 밴드, 도구 모음, 범례, 푸터, 노드·그룹 인스펙터, 상세 표(KnowledgeGraphDetails), 관계 묶음 문장과 빈 상태를 담당한다.

## KnowledgeGraph.interface.ts
- 이 파일을 씀 (19): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx, KnowledgeGraphBands.tsx, KnowledgeGraphDetailButtons.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphEmptyState.tsx, KnowledgeGraphFooter.tsx, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphRelationship.tsx, KnowledgeGraphStatus.tsx, KnowledgeGraphToolbar.tsx, KnowledgeGraphViewControls.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphExport.utils.ts, knowledgeGraphLayout.utils.ts, knowledgeGraphNavigation.utils.ts, knowledgeGraphOntology.utils.ts, knowledgeGraphPresentation.utils.ts
- 이 파일이 씀 (1): ui:interface/discovery/ knowledge-graph.interface.ts

## KnowledgeGraph.relations.ts
- 이 파일을 씀 (12): ui:components/discovery/knowledge-graph/ KnowledgeGraphDetails.constants.ts, KnowledgeGraphDetails.tsx, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphInspectorParts.tsx, KnowledgeGraphLegend.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphRelationship.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphExport.utils.ts, knowledgeGraphPresentation.utils.ts, knowledgeGraphRelationshipGroups.ts
- 이 파일이 씀 (1): ui:interface/discovery/ knowledge-graph-relations.interface.ts

## KnowledgeGraph.tsx
- 이 파일을 씀 (1): ui:utils/ TableTabsUtils.tsx
- 이 파일이 씀 (26): ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraphBands.tsx, KnowledgeGraphDetails.tsx, KnowledgeGraphEmptyState.tsx, KnowledgeGraphFooter.tsx, KnowledgeGraphLegend.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphStatus.tsx, KnowledgeGraphToolbar.tsx, KnowledgeGraphViewControls.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:constants/ constants.ts; ui:constants/discovery/ knowledge-graph.constants.ts; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts, useKnowledgeGraphData.ts, useKnowledgeGraphExplorer.ts; ui:rest/ rdfAPI.interface.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Export/ ExportUtils.ts; ui:utils/common/ cssColor.utils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphExport.utils.ts

## KnowledgeGraphBands.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (2): ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts; ui:constants/discovery/ knowledge-graph.constants.ts

## KnowledgeGraphDetailButtons.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphFooter.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx, Columns03.tsx, List.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## KnowledgeGraphDetails.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphDetails.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badge-types.ts; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.relations.ts

## KnowledgeGraphDetails.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (23): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badge-types.ts, badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/Tag/TagsViewer/ TagsViewer.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/discovery/database/DataTypeBadge/ DataTypeBadge.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphDetails.constants.ts, KnowledgeGraphDetails.utils.ts, KnowledgeGraphDetailsFooter.tsx; ui:utils/ EntityNameUtils.ts, Fqn.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphNavigation.utils.ts, knowledgeGraphPresentation.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## KnowledgeGraphDetails.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphDetails.tsx
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## KnowledgeGraphDetailsFooter.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphDetails.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx

## KnowledgeGraphEmptyState.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## KnowledgeGraphFooter.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraphDetailButtons.tsx

## KnowledgeGraphGroupInspector.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphOverlays.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphInspectorParts.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphPresentation.utils.ts

## KnowledgeGraphInspectorParts.tsx
- 이 파일을 씀 (3): ui:components/discovery/knowledge-graph/ KnowledgeGraphGroupInspector.tsx, KnowledgeGraphOverlays.tsx, KnowledgeGraphRelationship.tsx
- 이 파일이 씀 (12): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx, ArrowRight.tsx, CheckCircle.tsx, ChevronRight.tsx, Database01.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.relations.ts; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts

## KnowledgeGraphLegend.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (7): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, ChevronUp.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.relations.ts

## KnowledgeGraphOverlays.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphOverlays.tsx

## KnowledgeGraphOverlays.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (27): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronLeft.tsx, Link01.tsx, XClose.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx, EntitySummaryPanel.interface.ts; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphGroupInspector.tsx, KnowledgeGraphInspectorParts.tsx, KnowledgeGraphOverlays.constants.ts, KnowledgeGraphOverlays.utils.ts, KnowledgeGraphRelationship.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:constants/discovery/ knowledge-graph.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts; ui:interface/discovery/ knowledge-graph.interface.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphNavigation.utils.ts

## KnowledgeGraphOverlays.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphOverlays.tsx
- 이 파일이 씀 (1): ui:hooks/discovery/knowledge-graph/ useKnowledgeGraphCanvas.ts

## KnowledgeGraphRelationship.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraphOverlays.tsx
- 이 파일이 씀 (12): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts, KnowledgeGraph.relations.ts, KnowledgeGraphInspectorParts.tsx; ui:components/discovery/knowledge-graph/GraphElements/ CustomNode.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphNavigation.utils.ts, knowledgeGraphPresentation.utils.ts

## KnowledgeGraphStatus.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts

## KnowledgeGraphToolbar.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (22): ui-core:/ index.ts; ui-core:components/application/popover/ popover.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/application/tree-select/ tree-select.tsx, tree-select.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ BookClosed.tsx, Dataflow02.tsx, Maximize01.tsx, Minimize01.tsx, Settings01.tsx; ui:components/OntologyExplorer/ ExportGraphPanel.interface.ts, ExportGraphPanel.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts; ui:types/ knowledgeGraph.types.ts; ui:utils/ EntityNameUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts, knowledgeGraphEntityGroups.ts, knowledgeGraphRelationshipGroups.ts

## KnowledgeGraphViewControls.tsx
- 이 파일을 씀 (1): ui:components/discovery/knowledge-graph/ KnowledgeGraph.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Maximize02.tsx, Minus.tsx, Plus.tsx, RefreshCw01.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraph.interface.ts
