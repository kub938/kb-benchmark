# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage/hooks

관측성 알림 폼의 상태, 대상 리소스 목록, 알림 템플릿을 다루는 useObservabilityAlertForm, useObservabilityAlertResources, useObservabilityAlertTemplates 훅.

## useObservabilityAlertForm.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx
- 이 파일이 씀 (11): ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:pages/AddNotificationPage/ AddNotificationPage.interface.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertResources.ts, useObservabilityAlertTemplates.ts; ui:rest/ observabilityAPI.ts; ui:utils/ AlertsClassBase.ts, ObservabilityRouterClassBase.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## useObservabilityAlertResources.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (4): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts, ObservabilityAlertForm.utils.ts; ui:rest/ observabilityAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:events/api/ createEventSubscription.json

## useObservabilityAlertTemplates.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (6): ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ notificationtemplateAPI.ts; ui:utils/ PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:entity/policies/ policy.json
