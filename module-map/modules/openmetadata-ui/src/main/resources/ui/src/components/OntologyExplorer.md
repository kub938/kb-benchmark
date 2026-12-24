# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer

온톨로지 탐색기 화면. OntologyExplorer 가 용어 관계 그래프(G6)를 그리고 관계 편집, 데이터 자산 연결, 설정·내보내기 패널, 관계 유형 선택(RelationshipTypePicker)을 제공한다.

## ExportGraphPanel.interface.ts
- 이 파일을 씀 (3): ui:components/OntologyExplorer/ ExportGraphPanel.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraphToolbar.tsx; ui:constants/discovery/ knowledge-graph.constants.ts

## ExportGraphPanel.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraphToolbar.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Download01.tsx; ui:components/OntologyExplorer/ ExportGraphPanel.interface.ts; ui:utils/ ToastUtils.ts

## GraphSettingsPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Settings01.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts

## OntologyAuthoringInspector.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (26): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ BookClosed.tsx, ChevronRight.tsx, Edit01.tsx, LinkExternal01.tsx, Plus.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyConceptDataAssets.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyInspectorSection.tsx; ui:components/OntologyExplorer/hooks/ useOntologyTermDetails.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphStyles.ts; ui:components/governance/ontology/OntologyIriInput/ OntologyIriInput.utils.ts; ui:rest/ glossaryAPI.ts; ui:utils/ Fqn.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ termRelation.json

## OntologyConceptDataAssets.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx
- 이 파일이 씀 (12): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyDataAssetPicker.tsx, OntologyInspectorSection.tsx; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityUtilClassBase.ts, Fqn.ts, ServiceUtilClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## OntologyControlButtons.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyDataGraph.tsx, OntologyExplorer.tsx
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Maximize01.tsx, RefreshCw01.tsx, ZoomIn.tsx, ZoomOut.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:hooks/ useAppMode.ts

## OntologyDataAssetPicker.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyConceptDataAssets.tsx
- 이 파일이 씀 (34): ui-core:/ index.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Activity.tsx, ChevronDown.tsx, Database.tsx, InfoCircle.tsx, Link01.tsx, Search.tsx, Table.tsx, XClose.tsx; ui:components/common/Loader/ Loader.tsx; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/governance/ontology/ useOntologyDraftGuard.ts; ui:interface/governance/ontology/ ontologyConceptBindings.types.ts; ui:rest/ glossaryAPI.ts, searchAPI.ts; ui:utils/ EntityReferenceUtils.ts, EntityUtilClassBase.ts, Fqn.ts, GlossaryPureUtils.ts, TablePureUtils.ts, ToastUtils.ts; ui:utils/governance/ontology/ OntologyAssetSuggestion.utils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## OntologyDataGraph.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (22): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ BarChart01.tsx, ChevronDown.tsx, ChevronUp.tsx, Columns03.tsx; ui:components/OntologyExplorer/ OntologyControlButtons.tsx, OntologyDataGraphChrome.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ dataColumnLayout.ts, dataGraphLayout.ts, dataPanelView.ts, graphBuilders.ts, graphStyles.ts; ui:hooks/ useAppMode.ts; ui:utils/ EntityUtilClassBase.ts, Fqn.ts, ServiceUtilClassBase.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## OntologyDataGraphChrome.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyDataGraph.tsx
- 이 파일이 씀 (7): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:hooks/ useAppMode.ts

## OntologyEntityPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (8): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts

## OntologyExplorer.constants.ts
- 이 파일을 씀 (17): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx; ui:components/OntologyExplorer/ GraphSettingsPanel.tsx, OntologyAuthoringInspector.tsx, OntologyDataGraph.tsx, OntologyDataGraphChrome.tsx, OntologyExplorer.interface.ts, OntologyExplorer.tsx, OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts, graphStyles.ts, layoutCalculations.ts, studioViewport.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## OntologyExplorer.interface.ts
- 이 파일을 씀 (22): ui:components/OntologyExplorer/ GraphSettingsPanel.tsx, OntologyAuthoringInspector.tsx, OntologyControlButtons.tsx, OntologyDataGraph.tsx, OntologyExplorer.tsx, OntologyGraphG6.tsx, OntologyInferenceExplanationPanel.tsx, OntologyNodeRelationsContent.tsx, OntologyRelationDetailsPanel.tsx, buildOntologySlideoutEntityDetails.ts; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts, useRelationPages.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphConfig.ts, graphSearchHighlight.ts, hierarchyGraphBuilder.ts, layoutCalculations.ts, ontologyHealth.ts; ui:utils/governance/ontology/ OntologyStudioModel.utils.ts
- 이 파일이 씀 (3): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, RelationshipTypePicker.interface.ts; ui:components/OntologyExplorer/utils/ graphSearchHighlight.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/data/ glossary.json, relationshipType.json; schema:type/ termRelation.json

## OntologyExplorer.tsx
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:pages/governance/ontology/OntologyExplorerPage/ OntologyExplorerPage.tsx; ui:utils/Glossary/ GlossaryTermUtils.tsx
- 이 파일이 씀 (34): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Cube02.tsx, CubeOutline.tsx, LayoutGrid01.tsx, NoFilterFunnel.tsx, NoSearch.tsx, Search.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/OntologyExplorer/ ExportGraphPanel.tsx, GraphSettingsPanel.tsx, OntologyAuthoringInspector.tsx, OntologyControlButtons.tsx, OntologyDataGraph.tsx, OntologyEntityPanel.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx, OntologyRelationDetailsPanel.tsx, OntologySearchClearButton.tsx, buildOntologySlideoutEntityDetails.ts; ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:components/common/EmptyPlaceholder/ FeaturesPlaceholder.tsx, NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx, NoSearchResultsPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:constants/ constants.ts; ui:rest/ glossaryAPI.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## OntologyGraphG6.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (6): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, PortOverlay.component.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ relationshipTypeUtils.ts

## OntologyInferenceExplanationPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyRelationDetailsPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:rest/ ontologyAPI.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ relationshipType.json; schema:type/ termRelation.json

## OntologyInspectorSection.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyConceptDataAssets.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx, XClose.tsx

## OntologyNodeRelationsContent.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useOntologyTermDetails.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphStyles.ts, relationshipTypeUtils.ts; ui:rest/ glossaryAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json, relationshipType.json

## OntologyRelationDetailsPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyInferenceExplanationPanel.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:api/data/ updateTermRelation.json; schema:entity/data/ relationshipType.json; schema:type/ termRelation.json

## OntologySearchClearButton.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (2): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ XClose.tsx

## PortOverlay.component.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (5): ui:components/OntologyExplorer/ PortOverlay.interface.ts, RelationWarning.context.ts, RelationshipTypePicker.component.tsx; ui:components/OntologyExplorer/hooks/ useOntologyGraphEdit.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts

## PortOverlay.interface.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ PortOverlay.component.tsx; ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts
- 이 파일이 씀 (1): ui:components/OntologyExplorer/ RelationshipTypePicker.interface.ts

## RelationWarning.context.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ PortOverlay.component.tsx

## RelationshipTypePicker.component.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ PortOverlay.component.tsx
- 이 파일이 씀 (16): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ AlertCircle.tsx, ArrowRight.tsx, Plus.tsx, Search.tsx, XClose.tsx; ui:components/OntologyExplorer/ RelationshipTypePicker.constants.ts, RelationshipTypePicker.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:hooks/ useAppMode.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/governance/ontology/ OntologyNativeRelation.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## RelationshipTypePicker.constants.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ RelationshipTypePicker.component.tsx
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## RelationshipTypePicker.interface.ts
- 이 파일을 씀 (4): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, PortOverlay.interface.ts, RelationshipTypePicker.component.tsx; ui:utils/governance/ontology/ OntologyNativeRelation.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## buildOntologySlideoutEntityDetails.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (4): ui:components/Explore/ ExplorePage.interface.ts; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts
