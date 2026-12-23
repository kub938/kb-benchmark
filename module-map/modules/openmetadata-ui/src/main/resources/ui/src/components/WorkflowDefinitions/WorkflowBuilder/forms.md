# openmetadata-ui/src/main/resources/ui/src/components/WorkflowDefinitions/WorkflowBuilder/forms

워크플로우 빌더의 노드별 설정 폼 모음. UserApprovalForm, SetActionForm, CheckConditionForm, CronExpressionBuilder, WorkflowConfigFormV1 등이 있다.

## CheckChangeDescriptionForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (6): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ ConditionBuilder.tsx, conditionBuilderTransformer.ts, index.ts; ui:utils/ WorkflowBuilderUtils.ts

## CheckConditionForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (6): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx, QueryBuilderSection.tsx; ui:enums/ entity.enum.ts; ui:utils/ WorkflowBuilderUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## CronExpressionBuilder.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TriggerConfigSection.tsx, index.ts
- 이 파일이 씀 (3): ui-core:/ index.ts; ui-core:components/foundations/ typography.tsx; ui:contexts/ WorkflowModeContext.tsx

## DataAssetFiltersSection.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx, index.ts
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ QueryBuilderSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:interface/ workflow-builder-components.interface.ts

## DataAssetFormSection.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx, index.ts
- 이 파일이 씀 (5): ui-core:/ index.ts; ui-core:components/base/select/ select.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## DataCompletenessForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useEntityFields.ts; ui:utils/ WorkflowConfigUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## EndNodeForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (3): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:utils/ WorkflowBuilderUtils.ts

## EventTriggerFilterSection.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx, index.ts
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ QueryBuilderSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts

## FormActionButtons.tsx
- 이 파일을 씀 (11): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeConfigSidebar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, UserApprovalForm.tsx, index.ts
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui:contexts/ WorkflowModeContext.tsx

## MetadataFormSection.tsx
- 이 파일을 씀 (11): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, UserApprovalForm.tsx, WorkflowConfigFormV1.tsx, index.ts
- 이 파일이 씀 (4): ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## QueryBuilderSection.tsx
- 이 파일을 씀 (4): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckConditionForm.tsx, DataAssetFiltersSection.tsx, EventTriggerFilterSection.tsx, index.ts
- 이 파일이 씀 (4): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/QueryBuilderWidget/ QueryBuilderWidget.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts

## RevertBackForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (4): ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:utils/ WorkflowBuilderUtils.ts

## SchemaBasedNodeForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (6): ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx
- 쓰는 스키마 (1): schema:governance/workflows/elements/ nodeSubType.json

## SetActionForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/input/ input.tsx; ui:components/Tag/TagSelector/ TagSelector.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:components/common/TagSuggestion/ TagSuggestion.tsx; ui:constants/ WorkflowBuilder.constants.ts, constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:rest/ tagAPI.ts; ui:utils/ ToastUtils.ts, WorkflowBuilderUtils.ts
- 쓰는 스키마 (3): schema:api/domains/ createDataProduct.json; schema:entity/data/ glossaryTerm.json; schema:type/ tagLabel.json

## SinkTaskForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/base/input/ input.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:utils/ WorkflowBuilderUtils.ts

## TaskNodeFormRenderer.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeFormSidebar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ index.ts
- 이 파일이 씀 (10): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, UserApprovalForm.tsx; ui:enums/ entity.enum.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## TriggerConfigSection.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx, index.ts
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CronExpressionBuilder.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts; ui:utils/ WorkflowConfigUtils.ts

## UserApprovalForm.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx, index.ts
- 이 파일이 씀 (13): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ ModeAwareFormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ WorkflowTypes.interface.ts; ui:utils/ WorkflowBuilderUtils.ts
- 쓰는 스키마 (3): schema:entity/teams/ user.json; schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## WorkflowConfigFormV1.tsx
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeConfigSidebar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ index.ts
- 이 파일이 씀 (8): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ DataAssetFiltersSection.tsx, DataAssetFormSection.tsx, EventTriggerFilterSection.tsx, MetadataFormSection.tsx, TriggerConfigSection.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:enums/ entity.enum.ts; ui:interface/ workflow-builder-components.interface.ts

## index.ts
- 이 파일이 씀 (22): ui:components/WorkflowDefinitions/WorkflowBuilder/ ModeAwareFormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, CronExpressionBuilder.tsx, DataAssetFiltersSection.tsx, DataAssetFormSection.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, EventTriggerFilterSection.tsx, FormActionButtons.tsx, MetadataFormSection.tsx, QueryBuilderSection.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, TaskNodeFormRenderer.tsx, TriggerConfigSection.tsx, UserApprovalForm.tsx, WorkflowConfigFormV1.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ ConditionBuilder.tsx, conditionBuilderTransformer.ts
