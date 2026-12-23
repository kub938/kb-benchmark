# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage/hooks

관찰성 알림 추가 페이지의 폼 훅. useAlertFormData, useAlertResources, useObservabilityAlertForm 이 알림 소스, 템플릿, 저장을 처리한다.

## useAlertFormData.ts
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertDetailsPage.tsx; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (10): ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useAlertResources.ts, useObservabilityAlertTemplates.ts; ui:rest/ observabilityAPI.ts; ui:utils/ AlertsClassBase.ts, ObservabilityRouterClassBase.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## useAlertResources.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts
- 이 파일이 씀 (5): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts, ObservabilityAlertForm.utils.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## useObservabilityAlertForm.ts
- 이 파일을 씀 (2): ui:components/observability/Alerts/ AlertEditModal.component.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx
- 이 파일이 씀 (3): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts, useObservabilityAlertResources.ts

## useObservabilityAlertResources.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (1): schema:events/api/ createEventSubscription.json

## useObservabilityAlertTemplates.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts
- 이 파일이 씀 (7): ui:constants/ constants.ts; ui:enums/ permissions.enum.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:rest/ notificationtemplateAPI.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/events/ notificationTemplate.json
