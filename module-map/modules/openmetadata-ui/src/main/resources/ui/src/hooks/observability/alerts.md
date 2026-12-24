# openmetadata-ui/src/main/resources/ui/src/hooks/observability/alerts

옵저버빌리티 알림 상세와 폼에 쓰는 훅. useAlertDetailsData, useAlertDetailsPermissions, useAlertFormData, useAlertResources, useObservabilityAlertTemplates 가 상태·권한·템플릿·저장을 맡는다.

## useAlertDetailsData.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertDetailsPage.tsx; ui:pages/AlertDetailsPage/ AlertDetailsPage.interface.ts; ui:pages/AlertDetailsPage/hooks/ useAlertDetailsPage.tsx
- 이 파일이 씀 (12): ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:enums/ Alerts.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/observability/alerts/ useAlertDetailsPermissions.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ eventsRecord.json

## useAlertDetailsPermissions.ts
- 이 파일을 씀 (1): ui:hooks/observability/alerts/ useAlertDetailsData.ts
- 이 파일이 씀 (2): ui:enums/ permissions.enum.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts

## useAlertFormData.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertEditModal.component.tsx; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (15): ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:hooks/observability/alerts/ useAlertResources.ts, useObservabilityAlertTemplates.ts; ui:interface/observability/ alertForm.interface.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ AlertsClassBase.interface.ts, AlertsClassBase.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## useAlertResources.ts
- 이 파일을 씀 (1): ui:hooks/observability/alerts/ useAlertFormData.ts
- 이 파일이 씀 (3): ui:hooks/ useAlertSelection.ts; ui:interface/observability/ alertForm.interface.ts; ui:utils/Alerts/ AlertSelectionUtil.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ alertCapabilitiesRequest.json

## useObservabilityAlertTemplates.ts
- 이 파일을 씀 (1): ui:hooks/observability/alerts/ useAlertFormData.ts
- 이 파일이 씀 (7): ui:constants/ constants.ts; ui:enums/ permissions.enum.ts; ui:interface/observability/ alertForm.interface.ts; ui:rest/ notificationtemplateAPI.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json
