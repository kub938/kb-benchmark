# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage/hooks

관찰성 알림 추가 페이지의 폼 훅. useAlertFormData, useAlertResources, useObservabilityAlertForm 이 알림 소스, 템플릿, 저장을 처리한다.

## useAlertFormData.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertDetailsPage.tsx, AlertEditModal.component.tsx; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (14): ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useAlertResources.ts, useObservabilityAlertTemplates.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ AlertsClassBase.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## useAlertResources.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts
- 이 파일이 씀 (7): ui:hooks/ useAlertSelection.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts, ObservabilityAlertForm.utils.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Alerts/ AlertSelectionUtil.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ alertCapabilitiesRequest.json

## useObservabilityAlertForm.ts
- 이 파일을 씀 (3): ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx
- 이 파일이 씀 (4): ui:constants/ Alerts.constants.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts, useObservabilityAlertResources.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json

## useObservabilityAlertResources.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts

## useObservabilityAlertTemplates.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts
- 이 파일이 씀 (7): ui:constants/ constants.ts; ui:enums/ permissions.enum.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ notificationtemplateAPI.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json
