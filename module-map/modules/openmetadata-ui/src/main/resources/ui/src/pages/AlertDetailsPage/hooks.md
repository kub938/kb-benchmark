# openmetadata-ui/src/main/resources/ui/src/pages/AlertDetailsPage/hooks

알림 상세 페이지의 데이터 조회와 상태를 맡는 useAlertDetailsPage, 권한 계산을 맡는 useAlertDetailsPermissions 훅.

## useAlertDetailsPage.tsx
- 이 파일을 씀 (1): ui:pages/AlertDetailsPage/ AlertDetailsPage.tsx
- 이 파일이 씀 (20): ui:components/Alerts/AlertDetails/AlertConfigDetails/ AlertConfigDetails.tsx; ui:components/Alerts/AlertDetails/AlertDiagnosticInfo/ AlertDiagnosticInfoTab.tsx; ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:enums/ Alerts.enum.ts, entity.enum.ts; ui:hooks/ useFqn.ts; ui:pages/AlertDetailsPage/ AlertDetailsPage.interface.ts; ui:pages/AlertDetailsPage/hooks/ useAlertDetailsPermissions.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts, SearchClassBase.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/Alerts/ AlertsUtil.tsx
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ eventsRecord.json

## useAlertDetailsPermissions.ts
- 이 파일을 씀 (1): ui:pages/AlertDetailsPage/hooks/ useAlertDetailsPage.tsx
- 이 파일이 씀 (4): ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:pages/AlertDetailsPage/ AlertDetailsPage.interface.ts; ui:utils/ PermissionsUtils.ts
