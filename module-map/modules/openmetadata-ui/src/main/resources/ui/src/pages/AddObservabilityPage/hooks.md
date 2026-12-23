# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage/hooks

알림 추가·수정 페이지(AddObservabilityPage)의 훅. useObservabilityAlertForm 이 폼 상태를, useAlertFormAccess 가 접근 권한을, useSelectedAlertSources 가 선택한 소스를 다룬다.

## useAlertFormAccess.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx
- 이 파일이 씀 (5): ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## useObservabilityAlertForm.ts
- 이 파일을 씀 (3): ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx
- 이 파일이 씀 (4): ui:constants/ Alerts.constants.tsx; ui:hooks/observability/alerts/ useAlertFormData.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertResources.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json

## useObservabilityAlertResources.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 이 파일이 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
