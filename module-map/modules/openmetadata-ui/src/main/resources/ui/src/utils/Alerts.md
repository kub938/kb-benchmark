# openmetadata-ui/src/main/resources/ui/src/utils/Alerts

알림(Alert) 폼 유틸리티. AlertSelectionUtil 이 소스별 선택 지원을 계산하고 AlertSourceSearch 가 이름 검색을 하며 AlertsUtil, ClassicAlertForm.utils 가 옵션과 폼 값을 만든다.

## AlertSelectionUtil.ts
- 이 파일을 씀 (6): ui:components/Alerts/AlertSourcePicker/ AlertSourcePicker.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/observability/Alerts/ AlertAiFormFields.component.tsx; ui:hooks/ useAlertSelection.ts; ui:hooks/observability/alerts/ useAlertResources.ts; ui:pages/AddObservabilityPage/components/ ObservabilityAlertFormFields.tsx
- 이 파일이 씀 (3): ui:utils/ AlertsClassBase.interface.ts, EntityNameUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:events/ eventSubscription.json; schema:events/api/ alertCapabilities.json, alertCapabilitiesRequest.json; schema:type/ changeEvent.json

## AlertSourceSearch.ts
- 이 파일을 씀 (5): ui:components/Alerts/FQNListSelect/ FQNListSelect.component.tsx; ui:components/observability/Alerts/ AlertAiFormFields.interface.ts, AlertAiFormFieldsSearchUtils.ts; ui:hooks/ useAlertSelection.ts; ui:utils/ AlertsClassBase.ts
- 이 파일이 씀 (8): ui:constants/ constants.ts, regex.constants.ts; ui:enums/ search.enum.ts; ui:rest/ searchAPI.ts; ui:utils/ AlertsClassBase.ts, SearchClassBase.ts, SearchPureUtils.ts; ui:utils/Alerts/ AlertsUtil.tsx

## AlertsUtil.tsx
- 이 파일을 씀 (10): ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/ DestinationSelectItem.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/DestinationConfigField/ DestinationConfigField.tsx; ui:components/Settings/Alerts/AlertsDetails/ AlertDetails.component.tsx; ui:components/WorkflowDefinitions/WorkflowBuilder/forms/ConditionBuilder/ conditionBuilderValueFetchers.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertArgFields.tsx, NotificationRecentEvents.tsx; ui:components/observability/Alerts/ AlertAiFormFieldsSearchUtils.ts; ui:pages/AlertDetailsPage/hooks/ useAlertDetailsPage.tsx; ui:utils/Alerts/ AlertSourceSearch.ts
- 이 파일이 씀 (30): ui-core:components/base/divider/ divider.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:icons/ Alert.tsx, AlertCircle.tsx, AppMicrosoftTeams.tsx, Check.tsx, CheckCircle.tsx, Clock02.tsx, GridView.tsx, Mail.tsx, Slack.tsx, Webhook.tsx; ui:components/Alerts/AlertPendingEvents/ AlertPendingEvents.tsx; ui:components/common/InlineAlert/ InlineAlert.interface.ts; ui:constants/ Teams.constants.ts, constants.ts, regex.constants.ts; ui:enums/ Alerts.enum.ts, entity.enum.ts, search.enum.ts; ui:interface/ search.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ AlertsClassBase.ts, DataAssetsHeader.utils.tsx, EntityNameUtils.ts, SearchClassBase.ts, SearchPureUtils.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:events/ eventSubscription.json, testDestinationStatus.json; schema:events/api/ eventsRecord.json, typedEvent.json

## AlertsUtilPure.ts
- 이 파일을 씀 (20): ui:components/Alerts/AlertDetails/AlertDiagnosticInfo/ AlertDiagnosticInfoTab.tsx; ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.tsx; ui:components/Alerts/AlertPendingEvents/ AlertPendingEvents.tsx; ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/ DestinationSelectItem.tsx; ui:components/Alerts/DestinationFormItem/DestinationSelectItem/DestinationConfigField/ DestinationConfigField.tsx; ui:components/Settings/Alerts/AlertsDetails/ AlertDetails.component.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx, NotificationDiagnosticInfo.tsx, NotificationRecentEvents.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiDestinationItem.component.tsx, AlertAiDestinationSection.component.tsx, AlertAiDiagnosticTab.tsx, AlertAiEventCounts.tsx, AlertAiFormFieldsSelectUtils.tsx, AlertAiFormFieldsValidationUtils.ts, AlertAiRecentEventsTab.tsx; ui:utils/ AlertsClassBase.ts; ui:utils/Alerts/ AlertsUtil.tsx
- 이 파일이 씀 (8): ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.interface.ts; ui:constants/ Alerts.constants.tsx, Secrets.constants.ts, Services.constant.ts, constants.ts; ui:enums/ Alerts.enum.ts; ui:utils/ AlertsClassBase.interface.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:events/api/ eventSubscriptionDiagnosticInfo.json, typedEvent.json

## ClassicAlertForm.utils.ts
- 이 파일을 씀 (3): ui:components/Alerts/AlertDetails/AlertConfigDetails/ AlertConfigDetails.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx
- 이 파일이 씀 (2): ui:utils/ AlertsClassBase.interface.ts, EntityNameUtils.ts
