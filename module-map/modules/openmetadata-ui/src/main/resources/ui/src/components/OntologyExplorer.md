# openmetadata-ui/src/main/resources/ui/src/components/OntologyExplorer

온톨로지 탐색기·스튜디오 화면. 용어 관계 그래프(OntologyGraphG6), AI 도우미, 일괄 작성, 가져오기·내보내기, 용어 편집, 쿼리 콘솔, 라이브러리를 둔다.

## ExportGraphPanel.interface.ts
- 이 파일을 씀 (3): ui:components/OntologyExplorer/ ExportGraphPanel.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraphToolbar.tsx; ui:constants/discovery/ knowledge-graph.constants.ts

## ExportGraphPanel.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.tsx; ui:components/discovery/knowledge-graph/ KnowledgeGraphToolbar.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Download01.tsx; ui:components/OntologyExplorer/ ExportGraphPanel.interface.ts; ui:utils/ ToastUtils.ts

## FilterToolbar.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:components/common/FilterSelectDropdown/ FilterSelectDropdown.tsx

## GraphSettingsPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Settings01.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts

## OntologyAiAssistant.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (9): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AskCollateSparkle.tsx; ui:components/OntologyExplorer/ OntologyAiDomainPanel.tsx, OntologyAiMappingPanel.tsx, OntologyAiQueryPanel.tsx, OntologyAiRelationshipPanel.tsx, OntologyExplorer.interface.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## OntologyAiAssistant.utils.ts
- 이 파일을 씀 (4): ui:components/OntologyExplorer/ OntologyAiDomainPanel.tsx, OntologyAiMappingPanel.tsx, OntologyAiQueryPanel.tsx, OntologyAiRelationshipPanel.tsx
- 이 파일이 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts
- 쓰는 스키마 (5): schema:api/data/ createOntologyChangeSet.json, ontologyMappingSuggestionList.json, ontologyRelationshipSuggestionList.json; schema:entity/data/ glossary.json, relationshipType.json

## OntologyAiDomainPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAiAssistant.tsx
- 이 파일이 씀 (10): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, Stars02.tsx; ui:components/OntologyExplorer/ OntologyAiAssistant.utils.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyDomainDraftResult.json; schema:entity/data/ glossary.json

## OntologyAiMappingPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAiAssistant.tsx
- 이 파일이 씀 (11): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Stars02.tsx; ui:components/OntologyExplorer/ OntologyAiAssistant.utils.ts, OntologyAiSuggestionCard.tsx, OntologyExplorer.interface.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyMappingSuggestionList.json; schema:entity/data/ glossary.json

## OntologyAiQueryPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAiAssistant.tsx
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx, Stars02.tsx; ui:components/OntologyExplorer/ OntologyAiAssistant.utils.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyNaturalLanguageQueryResult.json; schema:entity/data/ glossary.json

## OntologyAiRelationshipPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAiAssistant.tsx
- 이 파일이 씀 (10): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Stars02.tsx; ui:components/OntologyExplorer/ OntologyAiAssistant.utils.ts, OntologyAiSuggestionCard.tsx, OntologyExplorer.interface.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyRelationshipSuggestionList.json; schema:entity/data/ glossary.json, relationshipType.json

## OntologyAiSuggestionCard.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyAiMappingPanel.tsx, OntologyAiRelationshipPanel.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, XClose.tsx

## OntologyAuthoringInspector.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (27): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ BookClosed.tsx, ChevronRight.tsx, Edit01.tsx, LinkExternal01.tsx, Plus.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyConceptAttributes.component.tsx, OntologyConceptDataAssets.tsx, OntologyConceptRealization.component.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyInspectorSection.tsx; ui:components/OntologyExplorer/hooks/ useOntologyTermDetails.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphStyles.ts; ui:rest/ glossaryAPI.ts; ui:utils/ Fqn.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ termRelation.json

## OntologyAxiomPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyModelingWorkbench.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExpressionEditor.tsx, OntologyModelingWorkbench.utils.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (4): schema:api/data/ createOntologyAxiom.json, ontologyProfileReport.json; schema:entity/data/ glossary.json, ontologyAxiom.json

## OntologyBulkAuthoring.tsx
- 이 파일이 씀 (16): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyBulkAuthoring.utils.ts, OntologyBulkJobsPanel.tsx, OntologyBulkOperationFields.tsx, OntologyBulkResultPanel.tsx; ui:components/OntologyExplorer/hooks/ useOntologyBulkJobs.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Export/ ExportUtils.ts
- 쓰는 스키마 (5): schema:api/data/ ontologyBulkJob.json, ontologyBulkResultArtifact.json, ontologyBulkSubmission.json; schema:entity/data/ glossary.json, relationshipType.json

## OntologyBulkAuthoring.utils.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/ OntologyBulkAuthoring.tsx, OntologyBulkJobsPanel.tsx, OntologyBulkOperationFields.tsx, OntologyBulkResultPanel.tsx; ui:components/OntologyExplorer/hooks/ useOntologyBulkJobs.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyBulkJob.json, ontologyBulkRequest.json

## OntologyBulkJobsPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyBulkAuthoring.tsx
- 이 파일이 씀 (8): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ RefreshCcw01.tsx; ui:components/OntologyExplorer/ OntologyBulkAuthoring.utils.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkJob.json

## OntologyBulkOperationFields.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyBulkAuthoring.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/file-upload-trigger/ file-upload-trigger.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:icons/ Download01.tsx, UploadCloud01.tsx; ui:components/OntologyExplorer/ OntologyBulkAuthoring.utils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyBulkRequest.json; schema:entity/data/ relationshipType.json

## OntologyBulkResultPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyBulkAuthoring.tsx
- 이 파일이 씀 (7): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Download01.tsx; ui:components/OntologyExplorer/ OntologyBulkAuthoring.utils.ts; ui:utils/Export/ ExportUtils.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyBulkResultArtifact.json

## OntologyConceptAttributes.component.tsx
- 이 파일을 씀 (3): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyConceptDraftInspector.tsx, OntologyNodeRelationsContent.tsx
- 이 파일이 씀 (16): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyInspectorSection.tsx; ui:rest/ glossaryAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ ontologyAttribute.json

## OntologyConceptDataAssets.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx
- 이 파일이 씀 (12): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyDataAssetPicker.tsx, OntologyInspectorSection.tsx; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityUtilClassBase.ts, Fqn.ts, ServiceUtilClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## OntologyConceptDraftInspector.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (14): ui-core:/ index.ts; ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:icons/ XClose.tsx; ui:components/OntologyExplorer/ OntologyConceptAttributes.component.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:rest/ glossaryAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json; schema:type/ ontologyAttribute.json

## OntologyConceptRealization.component.tsx
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTerms/tabs/ GlossaryTermRealizedAssets.component.tsx; ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx
- 이 파일이 씀 (18): ui-core:/ index.ts; ui-core:components/application/filter-select/ filter-select.types.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ label.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Database01.tsx, Plus.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyInspectorSection.tsx; ui:enums/ search.enum.ts; ui:rest/ glossaryAPI.ts, searchAPI.ts; ui:utils/ Fqn.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ assetRealization.json

## OntologyControlButtons.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyDataGraph.tsx, OntologyExplorer.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ RefreshCw01.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts

## OntologyDataAssetPicker.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyConceptDataAssets.tsx
- 이 파일이 씀 (19): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Search.tsx, XClose.tsx; ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ glossaryAPI.ts, searchAPI.ts; ui:utils/ EntityReferenceUtils.ts, EntityUtilClassBase.ts, Fqn.ts, GlossaryPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## OntologyDataGraph.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (17): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ BarChart01.tsx, ChevronDown.tsx, ChevronUp.tsx; ui:components/OntologyExplorer/ OntologyControlButtons.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ dataGraphLayout.ts, graphBuilders.ts, graphStyles.ts; ui:utils/ EntityUtilClassBase.ts, Fqn.ts, ServiceUtilClassBase.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## OntologyDeleteImpactPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyTermEditor.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyImpactReport.json

## OntologyEditLeaseStatus.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (2): ui-core:components/base/buttons/ button.tsx; ui:components/OntologyExplorer/hooks/ useOntologyEditLease.ts
- 쓰는 스키마 (1): schema:type/ ontologyEditLock.json

## OntologyEntityPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (7): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:pages/TasksPage/ TasksPage.interface.ts; ui:rest/ glossaryAPI.ts

## OntologyExplorer.constants.ts
- 이 파일을 씀 (18): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx; ui:components/OntologyExplorer/ GraphSettingsPanel.tsx, OntologyAuthoringInspector.tsx, OntologyConceptDraftInspector.tsx, OntologyDataGraph.tsx, OntologyExplorer.interface.ts, OntologyExplorer.tsx, OntologyGraphG6.tsx, OntologyNodeRelationsContent.tsx, OntologyQueryResults.tsx, OntologyVisualQueryBuilder.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphConfig.ts, graphStyles.ts, layoutCalculations.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## OntologyExplorer.interface.ts
- 이 파일을 씀 (42): ui:components/OntologyExplorer/ FilterToolbar.tsx, GraphSettingsPanel.tsx, OntologyAiAssistant.tsx, OntologyAiAssistant.utils.ts, OntologyAiMappingPanel.tsx, OntologyAiRelationshipPanel.tsx, OntologyAuthoringInspector.tsx, OntologyConceptDraftInspector.tsx, OntologyControlButtons.tsx, OntologyDataGraph.tsx, OntologyDeleteImpactPanel.tsx, OntologyExplorer.tsx, OntologyGraphG6.tsx, OntologyHealthPanel.tsx, OntologyInferenceExplanationPanel.tsx, OntologyModelingWorkbench.tsx, OntologyNodeRelationsContent.tsx, OntologyQueryResultGraph.utils.ts, OntologyQueryResults.tsx, OntologyRelationDetailsPanel.tsx, OntologyStructurePanel.tsx, OntologyStudio.utils.ts, OntologyStudioQueryConsole.tsx, OntologySubsetPanel.tsx, OntologyTermEditor.tsx, OntologyTermSelection.tsx, OntologyTreeView.tsx, OntologyVisualQueryBuilder.tsx, buildOntologySlideoutEntityDetails.ts, index.ts; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyExplorer.ts, useOntologyGraph.ts, useOntologyGraphDerived.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphConfig.ts, graphSearchHighlight.ts, hierarchyGraphBuilder.ts, layoutCalculations.ts; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx; ui:utils/ OntologyExplorerClassBase.interface.ts, OntologyExplorerClassBase.ts
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/OntologyExplorer/utils/ graphSearchHighlight.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/data/ glossary.json, glossaryTerm.json, relationshipType.json; schema:type/ termRelation.json

## OntologyExplorer.tsx
- 이 파일을 씀 (4): ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/OntologyExplorer/ index.ts; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx; ui:utils/Glossary/ GlossaryTermUtils.tsx
- 이 파일이 씀 (37): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Cube02.tsx, CubeOutline.tsx, LayoutGrid01.tsx, NoFilterFunnel.tsx, NoSearch.tsx, Search.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/OntologyExplorer/ ExportGraphPanel.tsx, GraphSettingsPanel.tsx, OntologyAuthoringInspector.tsx, OntologyConceptDraftInspector.tsx, OntologyControlButtons.tsx, OntologyDataGraph.tsx, OntologyEntityPanel.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyGraphG6.tsx, OntologyHealthPanel.tsx, OntologyNodeRelationsContent.tsx, OntologyRelationDetailsPanel.tsx, OntologyStudio.utils.ts, OntologyTermEditor.tsx, OntologyTreeView.tsx, buildOntologySlideoutEntityDetails.ts; ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts; ui:rest/ glossaryAPI.ts; ui:utils/ OntologyExplorerClassBase.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:api/data/ updateTermRelation.json; schema:entity/data/ glossaryTerm.json; schema:type/ termRelation.json

## OntologyExpressionEditor.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyAxiomPanel.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:utils/ StringUtils.ts
- 쓰는 스키마 (1): schema:api/data/ createOntologyAxiom.json

## OntologyGraphG6.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.tsx, OntologyQueryResults.tsx
- 이 파일이 씀 (6): ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, PortOverlay.component.tsx; ui:components/OntologyExplorer/hooks/ useGraphData.ts, useOntologyGraph.ts; ui:components/OntologyExplorer/utils/ relationshipTypeUtils.ts

## OntologyHealthPanel.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.tsx; ui:utils/ OntologyExplorerClassBase.interface.ts
- 이 파일이 씀 (16): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ AskCollateSparkle.tsx, ChevronDown.tsx, ChevronRight.tsx, ChevronUp.tsx, Expand01.tsx, Link01.tsx, Minus.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyStudio.utils.ts

## OntologyImportExportMenu.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Download01.tsx; ui:components/OntologyExplorer/ OntologyImportExportModal.tsx
- 쓰는 스키마 (1): schema:entity/data/ glossary.json

## OntologyImportExportModal.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyImportExportMenu.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/file-upload-trigger/ file-upload-trigger.tsx; ui-core:icons/ AlertCircle.tsx, CheckCircle.tsx, Download01.tsx, File02.tsx, InfoCircle.tsx; ui:components/OntologyExplorer/utils/ ontologyExportMerge.ts; ui:rest/ glossaryAPI.ts, importExportAPI.ts, rdfAPI.ts; ui:utils/ ContextCenterPureUtils.ts, OntologyImportUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossary.json

## OntologyInferenceExplanationPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyRelationDetailsPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:rest/ ontologyAPI.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:api/data/ ontologyInferenceExplanation.json, ontologyInferenceExplanationRequest.json; schema:entity/data/ relationshipType.json; schema:type/ termRelation.json

## OntologyInspectorSection.tsx
- 이 파일을 씀 (4): ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyConceptAttributes.component.tsx, OntologyConceptDataAssets.tsx, OntologyConceptRealization.component.tsx
- 이 파일이 씀 (8): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx, XClose.tsx

## OntologyIriPreviewPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyModelingWorkbench.tsx
- 이 파일이 씀 (9): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyIriPreview.json; schema:entity/data/ glossary.json

## OntologyLibrary.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (17): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ BookOpen01.tsx, RefreshCcw01.tsx, XClose.tsx; ui:components/OntologyExplorer/ OntologyLibrary.utils.ts, OntologyLibraryCatalogue.tsx, OntologyLibraryDetail.tsx; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (4): schema:api/data/ installOntologyPack.json, ontologyPackInstallResult.json, ontologyPackManifest.json; schema:type/ ontologyPackInstallation.json

## OntologyLibrary.utils.ts
- 이 파일을 씀 (3): ui:components/OntologyExplorer/ OntologyLibrary.tsx, OntologyLibraryCatalogue.tsx, OntologyLibraryDetail.tsx
- 쓰는 스키마 (1): schema:api/data/ ontologyPackManifest.json

## OntologyLibraryCatalogue.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyLibrary.tsx, OntologyLibraryDetail.tsx
- 이 파일이 씀 (10): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx, ArrowUpRight.tsx, Check.tsx; ui:components/OntologyExplorer/ OntologyLibrary.utils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyPackManifest.json; schema:type/ ontologyPackInstallation.json

## OntologyLibraryDetail.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyLibrary.tsx
- 이 파일이 씀 (14): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowLeft.tsx, ArrowRight.tsx, ArrowUpRight.tsx; ui:components/OntologyExplorer/ OntologyLibrary.utils.ts, OntologyLibraryCatalogue.tsx
- 쓰는 스키마 (2): schema:api/data/ ontologyPackInstallResult.json, ontologyPackManifest.json

## OntologyMemoryReviewPanel.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (9): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/hooks/ useOntologyEditLease.ts; ui:constants/ constants.ts; ui:rest/ contextMemoryAPI.ts, ontologyAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontologyChangeSet.json

## OntologyModelingWorkbench.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (8): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/OntologyExplorer/ OntologyAxiomPanel.tsx, OntologyExplorer.interface.ts, OntologyIriPreviewPanel.tsx, OntologyPatternPanel.tsx, OntologyStructurePanel.tsx, OntologySubsetPanel.tsx
- 쓰는 스키마 (1): schema:entity/data/ glossary.json

## OntologyModelingWorkbench.utils.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyAxiomPanel.tsx, OntologyPatternPanel.tsx
- 쓰는 스키마 (2): schema:api/data/ createOntologyAxiom.json, instantiateOntologyPattern.json

## OntologyNodeRelationsContent.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.tsx, OntologyTermEditor.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyConceptAttributes.component.tsx, OntologyExplorer.constants.ts, OntologyExplorer.interface.ts; ui:components/OntologyExplorer/hooks/ useOntologyTermDetails.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, graphStyles.ts, relationshipTypeUtils.ts; ui:rest/ glossaryAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json, relationshipType.json

## OntologyPatternPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyModelingWorkbench.tsx
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyModelingWorkbench.utils.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyPatternInstantiationResult.json, ontologyPatternTemplate.json; schema:entity/data/ glossary.json

## OntologyQueryResultGraph.utils.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyQueryResults.tsx
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:utils/Sparql/ SparqlTerm.utils.ts
- 쓰는 스키마 (2): schema:api/rdf/ sparqlResponse.json; schema:entity/data/ relationshipType.json

## OntologyQueryResults.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyStudioQueryConsole.tsx, OntologyVisualQueryBuilder.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyGraphG6.tsx, OntologyQueryResultGraph.utils.ts; ui:rest/ rdfAPI.ts; ui:utils/ StringUtils.ts; ui:utils/Sparql/ SparqlTerm.utils.ts
- 쓰는 스키마 (2): schema:api/rdf/ sparqlResponse.json; schema:entity/data/ relationshipType.json

## OntologyRelationDetailsPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyInferenceExplanationPanel.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:api/data/ updateTermRelation.json; schema:entity/data/ relationshipType.json; schema:type/ termRelation.json

## OntologyStructurePanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyModelingWorkbench.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyTermSelection.tsx; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (4): schema:api/data/ mergeOntologyStructure.json, ontologyStructuralDiff.json, ontologyStructuralMergeResult.json; schema:entity/data/ glossary.json

## OntologyStudio.styles.ts
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx

## OntologyStudio.utils.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/ OntologyExplorer.tsx, OntologyHealthPanel.tsx, OntologyStudioQueryConsole.tsx, OntologyTreeView.tsx; ui:components/OntologyExplorer/hooks/ useOntologyExplorer.ts
- 이 파일이 씀 (4): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts, relationshipTypeUtils.ts; ui:utils/ FqnUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, relationshipType.json

## OntologyStudioQueryConsole.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (25): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, Edit03.tsx, InfoCircle.tsx, Lock01.tsx, Play.tsx, Plus.tsx, Trash01.tsx, XClose.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyQueryResults.tsx, OntologyStudio.utils.ts; ui:enums/ codemirror.enum.ts; ui:hooks/ authHooks.ts, useSparqlQueryLibrary.ts; ui:rest/ rdfAPI.ts; ui:utils/ StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## OntologySubsetPanel.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyModelingWorkbench.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyTermSelection.tsx; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (3): schema:api/data/ buildOntologySubset.json, ontologySubsetResult.json; schema:entity/data/ glossary.json

## OntologyTermEditor.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyDeleteImpactPanel.tsx, OntologyExplorer.interface.ts, OntologyNodeRelationsContent.tsx; ui:components/OntologyExplorer/utils/ graphBuilders.ts, relationshipTypeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## OntologyTermSelection.tsx
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ OntologyStructurePanel.tsx, OntologySubsetPanel.tsx
- 이 파일이 씀 (6): ui-core:components/base/card/ card.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts

## OntologyTreeView.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ ChevronRight.tsx, Link01.tsx; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyStudio.utils.ts

## OntologyVisualQueryBuilder.tsx
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Play.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts, OntologyExplorer.interface.ts, OntologyQueryResults.tsx; ui:components/OntologyExplorer/utils/ relationshipTypeUtils.ts; ui:hooks/ authHooks.ts; ui:rest/ glossaryAPI.ts, ontologyAPI.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json, relationshipType.json

## PortOverlay.component.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyGraphG6.tsx
- 이 파일이 씀 (4): ui-core:icons/ Check.tsx; ui:components/OntologyExplorer/ PortOverlay.interface.ts, RelationshipTypePicker.component.tsx; ui:components/OntologyExplorer/hooks/ useOntologyGraphEdit.ts

## PortOverlay.interface.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/ PortOverlay.component.tsx; ui:components/OntologyExplorer/hooks/ useOntologyGraph.ts

## RelationshipTypePicker.component.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ PortOverlay.component.tsx
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ ArrowRight.tsx, Search.tsx, XClose.tsx; ui:components/OntologyExplorer/ RelationshipTypePicker.interface.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## RelationshipTypePicker.interface.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ RelationshipTypePicker.component.tsx

## buildOntologySlideoutEntityDetails.ts
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyExplorer.tsx
- 이 파일이 씀 (4): ui:components/Explore/ ExplorePage.interface.ts; ui:components/OntologyExplorer/ OntologyExplorer.interface.ts; ui:components/OntologyExplorer/utils/ graphBuilders.ts; ui:enums/ entity.enum.ts

## index.ts
- 이 파일이 씀 (2): ui:components/OntologyExplorer/ OntologyExplorer.interface.ts, OntologyExplorer.tsx
