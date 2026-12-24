# openmetadata-ui/src/main/resources/ui/src/pages/AddNotificationPage

알림(Notification Alert)을 새로 만들거나 수정하는 AddNotificationPage 와 로딩 상태 인터페이스.

## AddNotificationPage.interface.ts
- 이 파일을 씀 (3): ui:pages/AddNotificationPage/ AddNotificationPage.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts

## AddNotificationPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (28): ui:components/Alerts/AlertFormSourceItem/ AlertFormSourceItem.tsx; ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx; ui:components/Alerts/ObservabilityFormFiltersItem/ ObservabilityFormFiltersItem.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ Form.constants.ts, GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ common.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:pages/AddNotificationPage/ AddNotificationPage.interface.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ alertsAPI.ts, notificationtemplateAPI.ts; ui:utils/ AlertsClassBase.ts, EntityNameUtils.ts, PermissionsUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/events/ notificationTemplate.json; schema:entity/policies/ policy.json; schema:events/ eventSubscription.json, filterResourceDescriptor.json; schema:events/api/ createEventSubscription.json
