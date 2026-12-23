# openmetadata-ui/src/main/resources/ui/src/hooks/observability/alerts

알림 상세 화면의 데이터와 권한을 다루는 useAlertDetailsData, useAlertDetailsPermissions 훅. 탭 렌더링과 분리돼 AI 페이지에서도 쓴다.

## useAlertDetailsData.ts
- 이 파일을 씀 (3): ui:components/observability/Alerts/ AlertDetailsPage.tsx; ui:pages/AlertDetailsPage/ AlertDetailsPage.interface.ts; ui:pages/AlertDetailsPage/hooks/ useAlertDetailsPage.tsx
- 이 파일이 씀 (12): ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:enums/ Alerts.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/observability/alerts/ useAlertDetailsPermissions.ts; ui:rest/ alertsAPI.ts, observabilityAPI.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json; schema:events/api/ eventsRecord.json

## useAlertDetailsPermissions.ts
- 이 파일을 씀 (1): ui:hooks/observability/alerts/ useAlertDetailsData.ts
- 이 파일이 씀 (2): ui:enums/ permissions.enum.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts
