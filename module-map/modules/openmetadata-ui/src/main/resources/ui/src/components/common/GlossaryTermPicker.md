# openmetadata-ui/src/main/resources/ui/src/components/common/GlossaryTermPicker

용어집 용어 선택기 GlossaryTermPicker. 용어 트리 변환(convertToTreeNodes), useGlossaryTreeData, 용어집 상호 배타 처리(useGlossaryMutualExclusivity)를 둔다.

## GlossaryTagSuggestionUtils.tsx
- 이 파일을 씀 (11): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts, AddGlossaryTermForm.utils.ts; ui:components/Glossary/GlossaryTerms/tabs/ TermsRowEditor.component.tsx; ui:components/Modals/ChangeParentHierarchy/ ChangeParentHierarchy.component.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ ConditionBuilder.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTermPicker.tsx, useGlossaryTreeData.tsx; ui:components/observability/DataQuality/Dashboard/ DqFilterChip.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx; ui:utils/queryBuilderWidgets/ GlossaryTermQueryWidget.tsx
- 이 파일이 씀 (4): ui-core:components/application/tree-select/ tree-select.types.ts; ui-core:icons/ GlossaryTerm.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.interface.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (4): schema:entity/data/ container.json, glossary.json, glossaryTerm.json; schema:type/ tagLabel.json

## GlossaryTermPicker.tsx
- 이 파일을 씀 (14): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ TermsRowEditor.component.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/Modals/ChangeParentHierarchy/ ChangeParentHierarchy.component.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ ConditionBuilder.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/common/TagSuggestion/ TagSuggestion.tsx; ui:components/observability/DataQuality/Dashboard/ DqFilterChip.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/ ColumnGrid.component.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx; ui:utils/queryBuilderWidgets/ GlossaryTermQueryWidget.tsx
- 이 파일이 씀 (9): ui-core:components/application/tree-select/ tree-select.tsx, tree-select.types.ts; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, useGlossaryTreeData.tsx; ui:constants/ constants.ts; ui:utils/ Fqn.ts, TagsPureUtils.ts, ToastUtils.ts, TreeSelect.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ container.json; schema:type/ tagLabel.json

## useGlossaryMutualExclusivity.ts
- 이 파일을 씀 (1): ui:components/common/GlossaryTermPicker/ useGlossaryTreeData.tsx

## useGlossaryTreeData.tsx
- 이 파일을 씀 (1): ui:components/common/GlossaryTermPicker/ GlossaryTermPicker.tsx
- 이 파일이 씀 (11): ui-core:components/application/tree-select/ tree-select.types.ts; ui-core:icons/ Glossary.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.interface.ts; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, useGlossaryMutualExclusivity.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts, StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json
