# openmetadata-ui/src/main/resources/ui/src/interface/observability

옵저버빌리티 관련 인터페이스 정의. 알림 폼 훅의 옵션과 반환 타입(UseAlertFormDataReturn 등), 데이터 품질 대시보드 차트 필터 DataQualityDashboardChartFilters 를 담는다.

## alertForm.interface.ts
- 이 파일을 씀 (4): ui:hooks/observability/alerts/ useAlertFormData.ts, useAlertResources.ts, useObservabilityAlertTemplates.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 이 파일이 씀 (6): ui:components/common/InlineAlert/ InlineAlert.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useAlertSelection.ts; ui:utils/ AlertsClassBase.interface.ts, AlertsClassBase.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json

## dataQuality.interface.ts
- 이 파일을 씀 (3): ui:components/DataQuality/ DataQuality.interface.ts; ui:rest/ dataQualityDashboardAPI.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 이 파일이 씀 (2): ui:enums/ TestSuite.enum.ts, entity.enum.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json
