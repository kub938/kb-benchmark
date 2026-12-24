# openmetadata-ui/src/main/resources/ui/src/components/WorkflowDefinitions/WorkflowBuilder/forms

워크플로 빌더의 노드·트리거 설정 폼. UserApprovalForm, CollectMetadataForm, CheckConditionForm, 트리거 설정과 Cron 빌더, 데이터 자산 필터 폼을 담는다.

## ApprovalModeSection.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx
- 이 파일이 씀 (3): ui-core:/ index.ts; ui-core:components/foundations/ typography.tsx; ui:contexts/ WorkflowModeContext.tsx
- 쓰는 스키마 (1): schema:governance/workflows/elements/triggers/ eventBasedEntityTrigger.json

## AskedGroupWarning.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CollectMetadataForm.tsx
- 이 파일이 씀 (2): ui-core:components/base/alert/ alert.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CollectMetadataForm.utils.ts

## CheckChangeDescriptionForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (6): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ ConditionBuilder.tsx, conditionBuilderTransformer.ts, index.ts; ui:utils/ WorkflowBuilderUtils.ts

## CheckConditionForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (6): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx, QueryBuilderSection.tsx; ui:enums/ entity.enum.ts; ui:utils/ WorkflowBuilderUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## CollectMetadataForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (18): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx; ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.utils.ts; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/ ModeAwareFormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ AskedGroupWarning.tsx, FormActionButtons.tsx, MetadataFormSection.tsx, QueryBuilderSection.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:utils/ WorkflowBuilderUtils.ts
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:governance/workflows/elements/ nodeSubType.json, nodeType.json; schema:governance/workflows/elements/nodes/automatedTask/ collectMetadataTask.json

## CollectMetadataForm.utils.ts
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ AskedGroupWarning.tsx

## CronExpressionBuilder.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TriggerConfigSection.tsx
- 이 파일이 씀 (3): ui-core:/ index.ts; ui-core:components/foundations/ typography.tsx; ui:contexts/ WorkflowModeContext.tsx

## DataAssetFiltersSection.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx
- 이 파일이 씀 (13): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, Plus.tsx, XClose.tsx; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ QueryBuilderSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:interface/ workflow-builder-components.interface.ts

## DataAssetFormSection.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx
- 이 파일이 씀 (5): ui-core:/ index.ts; ui-core:components/base/select/ select.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## DataCompletenessForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useEntityFields.ts; ui:utils/ WorkflowConfigUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## EndNodeForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (3): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:utils/ WorkflowBuilderUtils.ts

## EventTriggerFilterSection.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx
- 이 파일이 씀 (10): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ Plus.tsx, XClose.tsx; ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ QueryBuilderSection.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts

## FormActionButtons.tsx
- 이 파일을 씀 (10): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, CollectMetadataForm.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, UserApprovalForm.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormFooterSlot.ts; ui:contexts/ WorkflowModeContext.tsx

## FormFooterSlot.ts
- 이 파일을 씀 (2): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeFormSidebar.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx

## MetadataFormSection.tsx
- 이 파일을 씀 (11): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, CollectMetadataForm.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, UserApprovalForm.tsx, WorkflowConfigFormV1.tsx
- 이 파일이 씀 (4): ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ workflow-builder-components.interface.ts

## QueryBuilderSection.tsx
- 이 파일을 씀 (4): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckConditionForm.tsx, CollectMetadataForm.tsx, DataAssetFiltersSection.tsx, EventTriggerFilterSection.tsx
- 이 파일이 씀 (4): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/QueryBuilderWidget/ QueryBuilderWidget.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts

## RevertBackForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (4): ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:utils/ WorkflowBuilderUtils.ts

## SchemaBasedNodeForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (6): ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx
- 쓰는 스키마 (1): schema:governance/workflows/elements/ nodeSubType.json

## SetActionForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (16): ui-core:/ index.ts; ui-core:components/base/input/ input.tsx, label.tsx; ui:components/Certification/ Certification.component.tsx; ui:components/Tag/TagSelector/ TagSelector.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:components/common/TagSuggestion/ TagSuggestion.tsx; ui:constants/ WorkflowBuilder.constants.ts, constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:rest/ tagAPI.ts; ui:utils/ ToastUtils.ts, WorkflowBuilderUtils.ts, WorkflowSerializationUtils.ts; ui:utils/governance/lifecycle/ LifecycleStatus.utils.ts
- 쓰는 스키마 (2): schema:api/domains/ createDataProduct.json; schema:type/ tagLabel.json

## SinkTaskForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx, password-input.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx; ui:constants/ Secrets.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:utils/ WorkflowBuilderUtils.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/nodes/automatedTask/ sinkTask.json; schema:governance/workflows/elements/nodes/automatedTask/sinkConfig/ gitSinkConfig.json

## TaskNodeFormRenderer.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeFormSidebar.tsx
- 이 파일이 씀 (11): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CheckChangeDescriptionForm.tsx, CheckConditionForm.tsx, CollectMetadataForm.tsx, DataCompletenessForm.tsx, EndNodeForm.tsx, RevertBackForm.tsx, SchemaBasedNodeForm.tsx, SetActionForm.tsx, SinkTaskForm.tsx, UserApprovalForm.tsx; ui:enums/ entity.enum.ts
- 쓰는 스키마 (2): schema:governance/workflows/elements/ nodeSubType.json, nodeType.json

## TriggerConfigSection.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ CronExpressionBuilder.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:hooks/ useSyncedListData.ts; ui:interface/ workflow-builder-components.interface.ts; ui:utils/ WorkflowConfigUtils.ts

## TriggeringBotsSection.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ WorkflowConfigFormV1.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:hooks/ useSyncedListData.ts; ui:rest/ applicationAPI.ts, applicationMarketPlaceAPI.ts, botsAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/ bot.json; schema:entity/applications/ app.json; schema:type/ paging.json

## UserApprovalForm.constants.ts
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ UserApprovalForm.tsx
- 쓰는 스키마 (1): schema:governance/workflows/elements/nodes/userTask/ userApprovalTask.json

## UserApprovalForm.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ TaskNodeFormRenderer.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ InfoCircle.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/ ModeAwareFormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/common/ FormField.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ FormActionButtons.tsx, MetadataFormSection.tsx, UserApprovalForm.constants.ts; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:contexts/ WorkflowModeContext.tsx; ui:interface/ WorkflowTypes.interface.ts; ui:utils/ WorkflowBuilderUtils.ts
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:governance/workflows/elements/ nodeSubType.json, nodeType.json; schema:governance/workflows/elements/nodes/userTask/ userApprovalTask.json

## WorkflowConfigFormV1.tsx
- 이 파일을 씀 (1): ui:components/WorkflowDefinitions/WorkflowBuilder/ NodeConfigSidebar.tsx
- 이 파일이 씀 (12): ui-core:components/base/toggle/ toggle.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ ApprovalModeSection.tsx, DataAssetFiltersSection.tsx, DataAssetFormSection.tsx, EventTriggerFilterSection.tsx, MetadataFormSection.tsx, TriggerConfigSection.tsx, TriggeringBotsSection.tsx; ui:constants/ WorkflowBuilder.constants.ts; ui:contexts/ WorkflowModeContext.tsx; ui:enums/ entity.enum.ts; ui:interface/ workflow-builder-components.interface.ts
