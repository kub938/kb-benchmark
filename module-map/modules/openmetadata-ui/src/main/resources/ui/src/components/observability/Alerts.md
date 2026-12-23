# openmetadata-ui/src/main/resources/ui/src/components/observability/Alerts

Observability 알럿 화면. 알럿 목록, 상세, 편집 모달, 폼 필드, 대상 설정, 알림 템플릿, 진단 탭과 최근 이벤트 탭, validateAlertAiForm 검증이 있다.

## AlertAiDestinationConfigFields.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiDestinationItem.component.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/accordion/ accordion.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx, label.tsx, password-input.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx; ui:constants/ Alerts.constants.tsx, regex.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiDestinationItem.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSelectUtils.tsx; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiDestinationSection.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiFormFields.component.tsx
- 이 파일이 씀 (13): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/Alerts/ AlertAiDestinationItem.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiSection.component.tsx; ui:constants/ Alerts.constants.tsx; ui:rest/ alertsAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiDiagnosticTab.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (6): ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:rest/ observabilityAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/api/ eventSubscriptionDiagnosticInfo.json

## AlertAiEventCounts.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (2): ui-core:components/base/skeleton/ skeleton.tsx; ui:utils/ DataAssetsHeader.utils.tsx
- 쓰는 스키마 (1): schema:events/api/ eventsRecord.json

## AlertAiForm.component.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertEditModal.component.tsx
- 이 파일이 씀 (9): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/observability/Alerts/ AlertAiFormFields.component.tsx, AlertAiFormFields.interface.ts, AlertAiFormFieldsValidationUtils.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts

## AlertAiFormFields.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiForm.component.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/application/form-field/ field-doc-context.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx, AlertAiNotificationSection.component.tsx, AlertAiRuleSection.component.tsx, AlertAiSection.component.tsx, alertFormDocs.constants.ts; ui:utils/DataQuality/ FormFieldDocs.ts

## AlertAiFormFields.constants.ts
- 이 파일을 씀 (11): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiFormFields.component.tsx, AlertAiFormFieldsPureUtils.ts, AlertAiNotificationSection.component.tsx, AlertAiRuleSection.component.tsx, AlertAiSection.component.tsx, AlertDescriptionCard.component.tsx, AlertEditModal.component.tsx
- 이 파일이 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts

## AlertAiFormFields.interface.ts
- 이 파일을 씀 (10): ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiForm.component.tsx, AlertAiFormFields.component.tsx, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsValidationUtils.ts, AlertAiNotificationSection.component.tsx, AlertAiRuleSection.component.tsx, AlertAiSection.component.tsx
- 이 파일이 씀 (3): ui-core:components/base/select/ select.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (3): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## AlertAiFormFieldsPureUtils.ts
- 이 파일을 씀 (8): ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiFormFields.component.tsx, AlertAiFormFieldsValidationUtils.ts, AlertAiNotificationSection.component.tsx, AlertAiRuleSection.component.tsx, AlertDetailsPage.tsx
- 이 파일이 씀 (4): ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts; ui:constants/ Alerts.constants.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiFormFieldsSearchUtils.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiFormFields.component.tsx, AlertAiRuleSection.component.tsx
- 이 파일이 씀 (13): ui-core:components/base/select/ select.tsx; ui:constants/ constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityIconUtils.tsx, EntityNameUtils.ts, SearchClassBase.ts, SearchPureUtils.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtil.tsx

## AlertAiFormFieldsSelectUtils.tsx
- 이 파일을 씀 (6): ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiFormFields.component.tsx, AlertAiNotificationSection.component.tsx, AlertAiRecentEventsTab.tsx, AlertAiRuleSection.component.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/base/select/ select.tsx; ui:components/observability/Alerts/ NotificationTemplateUtils.tsx, Template.constants.ts; ui:constants/ Alerts.constants.tsx; ui:utils/ EntityNameUtils.ts, ObservabilityUtils.tsx; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (6): schema:entity/data/ pipeline.json; schema:entity/events/ notificationTemplate.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:events/ eventSubscription.json; schema:tests/ testCase.json; schema:type/ changeEvent.json

## AlertAiFormFieldsValidationUtils.ts
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiForm.component.tsx
- 이 파일이 씀 (5): ui:components/observability/Alerts/ AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts; ui:constants/ regex.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiNotificationSection.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiFormFields.component.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/form-field/ field-doc-context.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSelectUtils.tsx, AlertAiNotificationTemplateUtils.ts, AlertAiSection.component.tsx, NotificationTemplateUtils.tsx, Template.constants.ts, alertFormDocs.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ notificationtemplateAPI.ts
- 쓰는 스키마 (1): schema:api/events/ notificationTemplateValidationResponse.json

## AlertAiNotificationTemplateUtils.ts
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiNotificationSection.component.tsx
- 이 파일이 씀 (2): ui:components/observability/Alerts/ Template.constants.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json

## AlertAiRecentEventsTab.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (19): ui-core:/ index.ts; ui-core:components/application/accordion/ accordion.tsx; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.interface.ts; ui:components/observability/Alerts/ AlertAiFormFieldsSelectUtils.tsx; ui:constants/ constants.ts; ui:enums/ Alerts.enum.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ alertsAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, SearchClassBase.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ typedEvent.json

## AlertAiRuleSection.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertAiFormFields.component.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsSelectUtils.tsx, AlertAiSection.component.tsx
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertAiSection.component.tsx
- 이 파일을 씀 (4): ui:components/observability/Alerts/ AlertAiDestinationSection.component.tsx, AlertAiFormFields.component.tsx, AlertAiNotificationSection.component.tsx, AlertAiRuleSection.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts

## AlertDescriptionCard.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertDetailsPage.tsx
- 이 파일이 씀 (4): ui-core:components/base/card/ card.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/observability/Alerts/ AlertAiFormFields.constants.ts; ui:enums/ entity.enum.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertDetailsPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ SettingsRouter.tsx; ui:components/observability/ObservabilityModule/ observability.module.tsx
- 이 파일이 씀 (31): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/observability/ observability.constants.ts; ui:components/observability/Alerts/ AlertAiDiagnosticTab.tsx, AlertAiEventCounts.tsx, AlertAiForm.component.tsx, AlertAiFormFieldsPureUtils.ts, AlertAiRecentEventsTab.tsx, AlertDescriptionCard.component.tsx, AlertEditModal.component.tsx, alertKinds.ts, queryCacheUtils.ts; ui:components/observability/ObservabilityPageShell/ ObservabilityPageShell.tsx; ui:enums/ Alerts.enum.ts, common.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/observability/alerts/ useAlertDetailsData.ts; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts; ui:rest/ observabilityAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertEditModal.component.tsx
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertsPage.tsx
- 이 파일이 씀 (9): ui:components/common/Loader/ Loader.tsx; ui:components/common/atoms/drawer/ AiFormModal.tsx; ui:components/observability/Alerts/ AlertAiForm.component.tsx, AlertAiFormFields.constants.ts, alertKinds.ts; ui:constants/ Alerts.constants.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AlertsPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ SettingsRouter.tsx; ui:components/observability/ObservabilityModule/ observability.module.tsx
- 이 파일이 씀 (18): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/observability/ observability.constants.ts; ui:components/observability/Alerts/ AlertEditModal.component.tsx, ObservabilityAlertsAiTable.component.tsx, alertKinds.ts, queryCacheUtils.ts; ui:components/observability/ObservabilityPageShell/ ObservabilityPageShell.tsx; ui:constants/ Learning.constants.ts; ui:hoc/ LimitWrapper.tsx; ui:pages/ObservabilityAlertsPage/hooks/ useObservabilityAlerts.ts; ui:rest/ observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## NotificationTemplateUtils.tsx
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertAiFormFieldsSelectUtils.tsx, AlertAiNotificationSection.component.tsx
- 이 파일이 씀 (3): ui-core:components/foundations/ typography.tsx; ui:enums/ entity.enum.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:api/events/ notificationTemplateValidationResponse.json; schema:entity/events/ notificationTemplate.json

## ObservabilityAlertAiActions.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ ObservabilityAlertsAiTable.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ constants.ts; ui:pages/ObservabilityAlertsPage/ ObservabilityAlertsPage.interface.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## ObservabilityAlertsAiTable.component.tsx
- 이 파일을 씀 (1): ui:components/observability/Alerts/ AlertsPage.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/observability/Alerts/ ObservabilityAlertAiActions.component.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ pagination.enum.ts; ui:pages/ObservabilityAlertsPage/ ObservabilityAlertsPage.constants.ts, ObservabilityAlertsPage.interface.ts, ObservabilityAlertsPage.utils.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ paging.json

## Template.constants.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertAiFormFieldsSelectUtils.tsx, AlertAiNotificationSection.component.tsx, AlertAiNotificationTemplateUtils.ts

## alertFormDocs.constants.ts
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertAiFormFields.component.tsx, AlertAiNotificationSection.component.tsx

## alertKinds.ts
- 이 파일을 씀 (4): ui:components/AppRouter/ SettingsRouter.tsx; ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertEditModal.component.tsx, AlertsPage.tsx
- 이 파일이 씀 (8): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui:components/observability/ observability.constants.ts, observabilityBreadcrumb.utils.ts; ui:components/observability/Alerts/ alertUtils.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:utils/ GlobalSettingsUtils.tsx, RouterUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## alertUtils.ts
- 이 파일을 씀 (1): ui:components/observability/Alerts/ alertKinds.ts
- 이 파일이 씀 (3): ui:components/observability/ observability.constants.ts; ui:constants/ constants.ts; ui:utils/ StringUtils.ts

## queryCacheUtils.ts
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertsPage.tsx
