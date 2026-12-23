# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/notification

프로필의 알림 설정 화면. NotificationAlertsPanel, NotificationAlertForm, NotificationFiltersEditor, 대상 연결(NotificationDestinationBridge), 최근 이벤트로 알림 알럿을 관리한다.

## Notification.types.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.utils.ts, NotificationAlertDetail.tsx, NotificationAlertForm.tsx, NotificationAlertsPanel.tsx, NotificationDestinationBridge.tsx, NotificationLanding.tsx, NotificationPanel.tsx
- 이 파일이 씀 (1): ui:utils/ AlertsClassBase.interface.ts

## Notification.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts

## NotificationAlertArgFields.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationFiltersEditor.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/select/ select.tsx; ui:constants/ Alerts.constants.tsx; ui:enums/ entity.enum.ts; ui:utils/Alerts/ AlertsUtil.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:entity/data/ pipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json; schema:type/ changeEvent.json

## NotificationAlertConfigView.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx
- 이 파일이 씀 (18): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationDestinationBridge.tsx, NotificationFiltersEditor.tsx, NotificationSourceSelect.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:rest/ alertsAPI.ts, notificationtemplateAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/events/ notificationTemplate.json; schema:events/ eventFilterRule.json, eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json

## NotificationAlertDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (29): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Delete.tsx, Edit.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts, NotificationAlertConfigView.tsx, NotificationDiagnosticInfo.tsx, NotificationRecentEvents.tsx; ui:constants/ HelperTextUtil.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ Alerts.enum.ts, entity.enum.ts; ui:hooks/ useSettingsHash.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/DeleteWidget/ DeleteWidgetUtils.ts
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:events/ eventSubscription.json; schema:events/api/ eventSubscriptionDiagnosticInfo.json, eventsRecord.json

## NotificationAlertForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (19): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts; ui:components/observability/Alerts/ AlertAiForm.component.tsx, AlertAiFormFields.constants.ts; ui:constants/ Alerts.constants.tsx, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:rest/ alertsAPI.ts, notificationtemplateAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json

## NotificationAlertsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (23): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Delete.tsx, Edit.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ alertsAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, ToastUtils.ts; ui:utils/DeleteWidget/ DeleteWidgetUtils.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ paging.json

## NotificationDestinationBridge.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx
- 이 파일이 씀 (3): ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx, DestinationFormItem.interface.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts

## NotificationDiagnosticInfo.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:rest/ observabilityAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/api/ eventSubscriptionDiagnosticInfo.json

## NotificationFiltersEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertArgFields.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json; schema:type/ changeEvent.json

## NotificationLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts

## NotificationPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (19): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Lock.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts, Notification.utils.ts, NotificationAlertDetail.tsx, NotificationAlertForm.tsx, NotificationAlertsPanel.tsx, NotificationLanding.tsx; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ useSettingsHash.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## NotificationRecentEvents.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx
- 이 파일이 씀 (22): ui-core:components/application/accordion/ accordion.tsx; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:constants/ constants.ts; ui:enums/ Alerts.enum.ts, codemirror.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ alertsAPI.ts; ui:utils/ EntityNameUtils.ts, SearchClassBase.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtil.tsx, AlertsUtilPure.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:events/api/ typedEvent.json; schema:type/ paging.json

## NotificationSourceSelect.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui:utils/ EntityIconUtils.tsx, EntityNameUtils.ts, SearchClassBase.ts
- 쓰는 스키마 (1): schema:events/ filterResourceDescriptor.json
