# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer

온톨로지 탐색 화면 OntologyExplorer. G6 그래프(OntologyGraphG6), 필터 툴바, 그래프 설정과 내보내기 패널, 노드 관계 패널, 색과 관계 상수를 둔다.

## ExportGraphPanel.interface.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ ExportGraphPanel.tsx

## ExportGraphPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui:components/OntologyExplorer/ ExportGraphPanel.interface.ts; ui:utils/ ToastUtils.ts

## FilterToolbar.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/SearchDropdown/ SearchDropdown.interface.ts, SearchDropdown.tsx

## GraphSettingsPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts

## OntologyControlButtons.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts

## OntologyEntityPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (7): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ glossaryAPI.ts

## OntologyExplorer.constants.ts
- 이 파일을 씀 (14): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx; ui:components/OntologyExplorer/ GraphSettingsPanel.tsx, OntologyExplorer.interface.ts, OntologyExplorer.tsx, OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts, graphStyles.ts, layoutCalculations.ts; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx
- 쓰는 스키마 (1): schema:configuration/ glossaryTermRelationSettings.json

## OntologyExplorer.interface.ts
- 이 파일을 씀 (17): ui:components/OntologyExplorer/ FilterToolbar.tsx, GraphSettingsPanel.tsx, OntologyControlButtons.tsx, OntologyExplorer.tsx, OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx, buildOntologySlideoutEntityDetails.ts, index.ts; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphConfig.ts, graphSearchHighlight.ts, hierarchyGraphBuilder.ts, layoutCalculations.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/OntologyExplorer/utils/ graphSearchHighlight.ts; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossary.json

## OntologyExplorer.tsx
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/OntologyExplorer/ index.ts; ui:utils/Glossary/ GlossaryTermUtils.tsx
- 이 파일이 씀 (21): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/OntologyExplorer/ ExportGraphPanel.tsx, FilterToolbar.tsx, GraphSettingsPanel.tsx, OntologyControlButtons.tsx, OntologyEntityPanel.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx, buildOntologySlideoutEntityDetails.ts; ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:components/common/EmptyPlaceholder/ index.ts; ui:utils/ RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## OntologyGraphG6.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (4): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts

## OntologyNodeRelationsContent.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphStyles.ts; ui:rest/ settingConfigAPI.ts

## buildOntologySlideoutEntityDetails.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (4): ui:components/Explore/ ExplorePage.interface.ts; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts

## index.ts
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyExplorer.tsx
