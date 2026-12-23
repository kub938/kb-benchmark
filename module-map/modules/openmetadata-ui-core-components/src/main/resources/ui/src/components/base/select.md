# openmetadata-ui-core-components/src/main/resources/ui/src/components/base/select

UI 코어의 선택 컴포넌트. Select, ComboBox, MultiSelect, TagSelect, SelectListBox, NativeSelect, Popover 와 Tab 키 포커스 옵션 처리 forgetFocusedOptionOnTab 을 담는다.

## combobox.tsx
- 이 파일을 씀 (3): ui-core:components/ index.ts; ui-core:components/base/select/ select.tsx; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.tsx
- 이 파일이 씀 (11): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/input/ hint-text.tsx, label.tsx; ui-core:components/base/select/ popover.tsx, select-list-box.tsx, select.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ index.ts; ui-core:utils/ cx.ts, is-react-component.ts, tailwindClasses.ts

## forget-focused-option.ts
- 이 파일을 씀 (2): ui-core:components/base/autocomplete/ autocomplete.tsx; ui-core:components/base/select/ multi-select.tsx

## multi-select.tsx
- 이 파일을 씀 (1): ui-core:components/ index.ts
- 이 파일이 씀 (12): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/badges/ badge-types.ts; ui-core:components/base/input/ hint-text.tsx, label.tsx; ui-core:components/base/select/ forget-focused-option.ts, popover.tsx, select-item.tsx, select.tsx; ui-core:components/base/tags/base-components/ tag-close-x.tsx; ui-core:hooks/ use-resize-observer.ts; ui-core:icons/ index.ts; ui-core:utils/ cx.ts

## popover.tsx
- 이 파일을 씀 (9): ui-core:components/ index.ts; ui-core:components/base/autocomplete/ autocomplete.tsx; ui-core:components/base/select/ combobox.tsx, multi-select.tsx, select.tsx, tag-select.tsx; ui:components/DataMarketplace/MarketplaceSearchBar/ MarketplaceSearchBar.component.tsx; ui:components/GlobalSearchBar/ GlobalSearchBar.tsx; ui:components/discovery/explore/ExploreHeader/ ExploreSearchInput.tsx
- 이 파일이 씀 (1): ui-core:utils/ cx.ts

## select-item.tsx
- 이 파일을 씀 (7): ui-core:components/ index.ts; ui-core:components/base/select/ multi-select.tsx, select.tsx, tag-select.tsx; ui-core:stories/ Modal.stories.tsx, SlideoutMenu.stories.tsx; ui:components/Settings/Services/AddService/Steps/ SelectServiceType.tsx
- 이 파일이 씀 (6): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/select/ select.tsx; ui-core:icons/ index.ts; ui-core:utils/ cx.ts, is-react-component.ts, tailwindClasses.ts

## select-list-box.tsx
- 이 파일을 씀 (2): ui-core:components/base/select/ combobox.tsx, select.tsx
- 이 파일이 씀 (2): ui-core:components/base/select/ select.tsx; ui-core:utils/ cx.ts

## select-native.tsx
- 이 파일을 씀 (3): ui-core:components/ index.ts; ui-core:components/application/form-field/ render-field-element.tsx; ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChangesModal.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/input/ hint-text.tsx, label.tsx; ui-core:icons/ index.ts; ui-core:utils/ cx.ts

## select.tsx
- 이 파일을 씀 (66): ui-core:components/ index.ts; ui-core:components/application/filter-select/ filter-select.tsx; ui-core:components/application/form-field/ form-field.types.ts, render-field-element.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/application/tree-select/ tree-select.tsx; ui-core:components/base/autocomplete/ autocomplete-item.tsx, autocomplete.tsx; ui-core:components/base/select/ combobox.tsx, multi-select.tsx, select-item.tsx, select-list-box.tsx, tag-select.tsx; ui-core:stories/ Autocomplete.stories.tsx, Combobox.stories.tsx, FilterBar.stories.tsx, Modal.stories.tsx, Popover.stories.tsx, Select.stories.tsx, SlideoutMenu.stories.tsx; ui:components/Alerts/AlertSourcePicker/ AlertSourcePicker.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/ DestinationSelectItem.utils.ts; ui:components/Alerts/FQNListSelect/ FQNListSelect.component.tsx; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.tsx; ui:components/DataContract/ODCSImportModal/ ODCSImportModal.component.tsx; ui:components/Entity/EntityLineage/LineageSearchSelect/ LineageSearchSelect.tsx; ui:components/Glossary/GlossaryTerms/tabs/ GlossaryTermSynonyms.tsx; ui:components/Lineage/AddLineagePopover/ AddLineagePopover.tsx; ui:components/OntologyExplorer/ OntologyAuthoringInspector.tsx, OntologyRelationDetailsPanel.tsx; ui:components/Settings/Services/AddService/Steps/ SelectServiceType.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ DataAssetFormSection.tsx, DataCompletenessForm.tsx, TriggerConfigSection.tsx, TriggeringBotsSection.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ ConditionBuilder.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ EntityReferencePropertyValue.tsx, EnumPropertyValue.tsx; ui:components/common/FormBuilderV1/fields/ CoreEnumMultiSelectField.tsx; ui:components/common/TagSuggestion/ TagSuggestion.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts, AccessControl.utils.ts, AccessControlAddRoleForm.tsx, AccessControlDebuggerPanel.tsx, AccessControlRoleDetail.tsx, AccessControlRuleForm.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotDetailPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts, MembersCreateUserForm.tsx, MembersTeamDetail.tsx, MembersTeamDetail.types.ts, MembersTeamInfoWidgets.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertArgFields.tsx, NotificationFiltersEditor.tsx; ui:components/observability/Alerts/ AlertAiFormFields.interface.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx, AlertAiRuleSection.component.tsx; ui:hooks/ useSyncedListData.ts; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/GlossaryTermRelationSettings/ RelationshipTypeForm.tsx; ui:pages/RolesPage/AddRolePage/ AddRolePage.tsx; ui:utils/queryBuilderWidgets/ OMFieldSelect.tsx, OMMultiSelectWidget.tsx, OMSelectWidget.tsx
- 이 파일이 씀 (12): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/input/ hint-text.tsx, label.tsx; ui-core:components/base/select/ combobox.tsx, popover.tsx, select-item.tsx, select-list-box.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ index.ts; ui-core:utils/ cx.ts, is-react-component.ts, tailwindClasses.ts

## tag-select.tsx
- 이 파일을 씀 (2): ui-core:components/ index.ts; ui-core:stories/ TagSelect.stories.tsx
- 이 파일이 씀 (9): ui-core:components/base/input/ hint-text.tsx, label.tsx; ui-core:components/base/select/ popover.tsx, select-item.tsx, select.tsx; ui-core:components/base/tags/ tags.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ index.ts; ui-core:utils/ cx.ts
