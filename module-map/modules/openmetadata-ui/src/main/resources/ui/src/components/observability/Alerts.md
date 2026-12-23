# openmetadata-ui/src/main/resources/ui/src/components/observability/Alerts

AI 알림(Alerts) 화면. 알림 목록·상세·편집 모달, 알림 폼과 대상(destination) 입력, 규칙 섹션, 검증, 진단·최근 이벤트 탭, 이벤트 개수를 맡는다.

## AlertAiDestinationConfigFields.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiDestinationItem.component.tsx
- 이 파일이 씀 (22): ui-core:/ index.ts; ui-core:components/application/accordion/ accordion.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx, label.tsx, password-input.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Settings01.tsx, Trash01.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx; ui:constants/ Alerts.constants.tsx, regex.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiDestinationItem.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Trash01.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSelectUtils.tsx; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiDestinationSection.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiFormFields.component.tsx
- 이 파일이 씀 (15): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Alerts/DestinationFormItem/ DestinationFormItem.utils.ts; ui:components/observability/Alerts/ AlertAiDestinationItem.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsValidationUtils.ts, AlertAiSection.component.tsx; ui:constants/ Alerts.constants.tsx; ui:rest/ alertsAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiDiagnosticTab.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (7): ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ InfoCircle.tsx; ui:rest/ observabilityAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/api/ eventSubscriptionDiagnosticInfo.json

## AlertAiEventCounts.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (2): ui-core:components/base/skeleton/ skeleton.tsx; ui:utils/ DataAssetsHeader.utils.tsx
- 쓰는 스키마 (1): schema:events/api/ eventsRecord.json

## AlertAiForm.component.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertEditModal.component.tsx
- 이 파일이 씀 (10): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Lightbulb05.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/observability/Alerts/ AlertAiFormFields.component.tsx, AlertAiFormFields.interface.ts, AlertAiFormFieldsValidationUtils.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts

## AlertAiFormFields.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiForm.component.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/application/form-field/ field-doc-context.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx, AlertAiRuleSection.component.tsx, AlertAiSection.component.tsx, alertFormDocs.constants.ts; ui:utils/ AlertsClassBase.ts; ui:utils/DataQuality/ FormFieldDocs.ts

## AlertAiFormFields.constants.ts
- 이 파일을 씀 (10): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiFormFields.component.tsx, AlertAiFormFieldsPureUtils.ts, AlertAiRuleSection.component.tsx, AlertAiSection.component.tsx, AlertDescriptionCard.component.tsx, AlertEditModal.component.tsx
- 이 파일이 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts

## AlertAiFormFields.interface.ts
- 이 파일을 씀 (14): ui:components/Alerts/ ClassicAlertRuleSection.tsx; ui:components/Alerts/ObservabilityFormFiltersItem/ ObservabilityFormFiltersItem.interface.ts; ui:components/Alerts/ObservabilityFormTriggerItem/ ObservabilityFormTriggerItem.interface.ts; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiForm.component.tsx, AlertAiFormFields.component.tsx, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsValidationUtils.ts, AlertAiRuleSection.component.tsx, AlertAiSection.component.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx
- 이 파일이 씀 (5): ui-core:components/base/select/ select.tsx; ui:components/common/InlineAlert/ InlineAlert.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:utils/Alerts/ AlertSourceSearch.ts
- 쓰는 스키마 (3): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## AlertAiFormFieldsPureUtils.ts
- 이 파일을 씀 (9): ui:components/Alerts/ ClassicAlertRuleSection.tsx, ClassicAlertRuleSection.utils.ts; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiFormFields.component.tsx, AlertAiFormFieldsValidationUtils.ts, AlertAiRuleSection.component.tsx, AlertDetailsPage.tsx
- 이 파일이 씀 (5): ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts; ui:constants/ Alerts.constants.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:utils/ ObservabilityUtils.tsx
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiFormFieldsSearchUtils.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiFormFields.component.tsx, AlertAiRuleSection.component.tsx
- 이 파일이 씀 (14): ui-core:components/base/select/ select.tsx; ui:constants/ constants.ts, regex.constants.ts; ui:enums/ search.enum.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ AlertsClassBase.ts, EntityIconUtils.tsx, EntityNameUtils.ts, SearchClassBase.ts, SearchPureUtils.ts, ToastUtils.ts; ui:utils/Alerts/ AlertSourceSearch.ts, AlertsUtil.tsx

## AlertAiFormFieldsSelectUtils.tsx
- 이 파일을 씀 (5): ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiFormFields.component.tsx, AlertAiRecentEventsTab.tsx, AlertAiRuleSection.component.tsx
- 이 파일이 씀 (5): ui-core:/ index.ts; ui-core:components/base/select/ select.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/ DestinationSelectItem.utils.ts; ui:constants/ Alerts.constants.tsx; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (5): schema:entity/data/ pipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:events/ eventSubscription.json; schema:tests/ testCase.json; schema:type/ changeEvent.json

## AlertAiFormFieldsValidationUtils.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx, AlertAiForm.component.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx
- 이 파일이 씀 (5): ui:components/observability/Alerts/ AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts; ui:constants/ regex.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiRecentEventsTab.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (24): ui-core:/ index.ts; ui-core:components/application/accordion/ accordion.tsx; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:icons/ AlertCircle.tsx, Bell01.tsx, CheckCircle.tsx, Clock.tsx, FilterLines.tsx; ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.interface.ts; ui:components/observability/Alerts/ AlertAiFormFieldsSelectUtils.tsx; ui:constants/ constants.ts; ui:enums/ Alerts.enum.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ alertsAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, SearchClassBase.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ typedEvent.json

## AlertAiRuleSection.component.tsx
- 이 파일을 씀 (2): ui:components/Alerts/ ClassicAlertRuleSection.tsx; ui:components/observability/Alerts/ AlertAiFormFields.component.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Trash01.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx, AlertAiSection.component.tsx
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiSection.component.tsx
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx, AlertAiFormFields.component.tsx, AlertAiRuleSection.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts

## AlertDescriptionCard.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts; ui:enums/ entity.enum.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertDetailsPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ SettingsRouter.tsx; ui:components/observability/ObservabilityModule/ observability.module.tsx
- 이 파일이 씀 (34): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Edit03.tsx, RefreshCw04.tsx, Trash01.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/observability/ observability.constants.ts; ui:components/observability/Alerts/ AlertAiDiagnosticTab.tsx, AlertAiEventCounts.tsx, AlertAiForm.component.tsx, AlertAiFormFieldsPureUtils.ts, AlertAiRecentEventsTab.tsx, AlertDescriptionCard.component.tsx, AlertEditModal.component.tsx, alertKinds.ts; ui:components/observability/ObservabilityPageShell/ ObservabilityPageShell.tsx; ui:enums/ Alerts.enum.ts, common.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/observability/alerts/ useAlertDetailsData.ts; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts; ui:rest/ observabilityAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, ToastUtils.ts, queryCacheUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertEditModal.component.tsx
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertsPage.tsx
- 이 파일이 씀 (16): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ AlertTriangle.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/atoms/drawer/ ShowHintToggle.tsx; ui:components/observability/Alerts/ AlertAiForm.component.tsx, AlertAiFormFields.constants.ts, alertKinds.ts; ui:constants/ Alerts.constants.tsx; ui:constants/common/ formHint.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertsPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ SettingsRouter.tsx; ui:components/observability/ObservabilityModule/ observability.module.tsx
- 이 파일이 씀 (19): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Plus.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/observability/ observability.constants.ts; ui:components/observability/Alerts/ AlertEditModal.component.tsx, ObservabilityAlertsAiTable.component.tsx, alertKinds.ts; ui:components/observability/ObservabilityPageShell/ ObservabilityPageShell.tsx; ui:constants/ Learning.constants.ts; ui:hoc/ LimitWrapper.tsx; ui:pages/ObservabilityAlertsPage/hooks/ useObservabilityAlerts.ts; ui:rest/ observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts, queryCacheUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ObservabilityAlertAiActions.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ ObservabilityAlertsAiTable.component.tsx
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit03.tsx, Trash01.tsx; ui:constants/ constants.ts; ui:pages/ObservabilityAlertsPage/ ObservabilityAlertsPage.interface.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ObservabilityAlertsAiTable.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertsPage.tsx
- 이 파일이 씀 (20): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ AlertTriangle.tsx, Bell01.tsx, MarkerPin01.tsx, Plus.tsx, ZapFast.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/observability/Alerts/ ObservabilityAlertAiActions.component.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ pagination.enum.ts; ui:pages/ObservabilityAlertsPage/ ObservabilityAlertsPage.constants.ts, ObservabilityAlertsPage.interface.ts, ObservabilityAlertsPage.utils.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ paging.json

## alertFormDocs.constants.ts
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiFormFields.component.tsx

## alertKinds.ts
- 이 파일을 씀 (4): ui:components/AppRouter/ SettingsRouter.tsx; ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertEditModal.component.tsx, AlertsPage.tsx
- 이 파일이 씀 (8): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui:components/observability/ observability.constants.ts, observabilityBreadcrumb.utils.ts; ui:components/observability/Alerts/ alertUtils.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:utils/ GlobalSettingsUtils.tsx, RouterUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## alertUtils.ts
- 이 파일을 씀 (1): ui:components/observability/Alerts/ alertKinds.ts
- 이 파일이 씀 (3): ui:components/observability/ observability.constants.ts; ui:constants/ constants.ts; ui:utils/ StringUtils.ts
