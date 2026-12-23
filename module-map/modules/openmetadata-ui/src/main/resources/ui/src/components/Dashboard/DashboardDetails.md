# openmetadata-ui/src/main/resources/ui/src/components/Dashboard/DashboardDetails

대시보드 엔티티의 상세 화면 DashboardDetails. ChartType 과 ChartsPermissions 로 차트와 권한을 다룬다.

## DashboardDetails.component.tsx
- 이 파일을 씀 (1): ui:pages/DashboardDetailsPage/ DashboardDetailsPage.component.tsx
- 이 파일이 씀 (33): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Collapse.tsx, Expand.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.interface.ts; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ entity.constants.ts; ui:enums/ entity.enum.ts, permissions.enum.ts, service.enum.ts; ui:hoc/ LimitWrapper.tsx; ui:hooks/ useApplicationStore.ts, useCustomPages.ts, useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:interface/ feed.interface.ts; ui:rest/ dashboardAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, DashboardDetailsClassBase.ts, EntityNameUtils.ts, FeedUtilsPure.ts, FqnUtils.ts, RouterUtils.ts, TagsPureUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (3): schema:entity/classification/ tag.json; schema:entity/data/ dashboard.json; schema:system/ui/ uiCustomization.json

## DashboardDetails.interface.ts
- 이 파일을 씀 (3): ui:components/Dashboard/DashboardChartTable/ DashboardChartTable.tsx; ui:components/Dashboard/DashboardDetails/ DashboardDetails.component.tsx; ui:utils/ DashboardDetailsUtils.tsx
- 이 파일이 씀 (3): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (3): schema:entity/data/ chart.json, dashboard.json; schema:type/ entityReference.json
