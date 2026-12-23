# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/notification

프로필 모달의 Notification 탭. 알림 규칙 목록·상세·폼, 대상(destination) 설정, 필터 편집기, 최근 이벤트, 진단 정보와 알림 섹션 구성을 맡는다.

## Notification.types.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.utils.ts, NotificationAlertDetail.tsx, NotificationAlertForm.tsx, NotificationAlertsPanel.tsx, NotificationDestinationBridge.tsx, NotificationLanding.tsx, NotificationPanel.tsx
- 이 파일이 씀 (1): ui:utils/ AlertsClassBase.interface.ts

## Notification.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationLanding.tsx, NotificationPanel.tsx
- 이 파일이 씀 (7): ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts; ui:constants/ GlobalSettings.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:utils/ ExtensionPointTypes.ts, GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, SettingsHashUtils.ts

## NotificationAlertArgFields.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationFiltersEditor.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/select/ select.tsx; ui:enums/ entity.enum.ts, search.enum.ts; ui:utils/Alerts/ AlertsUtil.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## NotificationAlertConfigView.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx
- 이 파일이 씀 (18): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationDestinationBridge.tsx, NotificationFiltersEditor.tsx, NotificationSourceSelect.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ useAlertSelection.ts; ui:rest/ notificationtemplateAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/events/ notificationTemplate.json; schema:events/ eventFilterRule.json, eventSubscription.json; schema:events/api/ alertCapabilitiesRequest.json, createEventSubscription.json

## NotificationAlertDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (33): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, RefreshCw01.tsx, Trash01.tsx; ui:components/Alerts/AlertPendingEvents/ AlertPendingEvents.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts, NotificationAlertConfigView.tsx, NotificationDiagnosticInfo.tsx, NotificationRecentEvents.tsx; ui:constants/ HelperTextUtil.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ Alerts.enum.ts, entity.enum.ts; ui:hooks/ useSettingsHash.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, SettingsHistory.utils.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:events/ eventSubscription.json; schema:events/api/ eventSubscriptionDiagnosticInfo.json, eventsRecord.json

## NotificationAlertForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (25): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts; ui:components/observability/Alerts/ AlertAiForm.component.tsx, AlertAiFormFields.constants.ts; ui:constants/ Alerts.constants.tsx, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ useAlertSelection.ts, useApplicationStore.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ alertsAPI.ts, notificationtemplateAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts; ui:utils/Alerts/ AlertSelectionUtil.ts
- 쓰는 스키마 (3): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:events/api/ alertCapabilitiesRequest.json

## NotificationAlertsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (24): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/Alerts/AlertStatusBadge/ AlertStatusBadge.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ alertsAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:type/ paging.json

## NotificationDestinationBridge.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx
- 이 파일이 씀 (4): ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx, DestinationFormItem.constants.ts, DestinationFormItem.interface.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts

## NotificationDiagnosticInfo.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ InfoCircle.tsx; ui:rest/ observabilityAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertsUtilPure.ts
- 쓰는 스키마 (1): schema:events/api/ eventSubscriptionDiagnosticInfo.json

## NotificationFiltersEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertArgFields.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:events/api/ createEventSubscription.json; schema:type/ changeEvent.json

## NotificationLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx
- 이 파일이 씀 (13): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Bell01.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/discovery/personal-space/Profile/components/ LandingIcon.constants.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts, Notification.utils.ts, nativeNotificationSections.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ authHooks.ts; ui:utils/ ExtensionPointTypes.ts

## NotificationPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (27): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Bell01.tsx, Lightbulb05.tsx, Lock01.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ Notification.types.ts, Notification.utils.ts, NotificationAlertDetail.tsx, NotificationAlertForm.tsx, NotificationAlertsPanel.tsx, NotificationLanding.tsx, nativeNotificationSections.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:utils/ ExtensionPointTypes.ts, PermissionsUtils.ts, SettingsHistory.utils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## NotificationRecentEvents.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx
- 이 파일이 씀 (27): ui-core:components/application/accordion/ accordion.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Bell01.tsx, FilterLines.tsx, NoFilterFunnel.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx; ui:constants/ constants.ts; ui:enums/ Alerts.enum.ts, codemirror.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ alertsAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, SearchClassBase.ts, ToastUtils.ts; ui:utils/Alerts/ AlertsUtil.tsx, AlertsUtilPure.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:events/ eventSubscription.json; schema:events/api/ typedEvent.json; schema:type/ paging.json

## NotificationSourceSelect.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertConfigView.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Alerts/AlertSourcePicker/ AlertSourcePicker.tsx; ui:hooks/ useAlertCapabilities.ts

## nativeNotificationSections.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationLanding.tsx, NotificationPanel.tsx
- 이 파일이 씀 (5): ui-core:icons/ Announcement02.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/platform/settings/announcements/AnnouncementsNotificationSection/ AnnouncementsNotificationSection.tsx; ui:constants/ GlobalSettings.constants.ts; ui:utils/ ExtensionPointTypes.ts
