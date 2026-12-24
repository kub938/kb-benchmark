# openmetadata-ui/src/main/resources/ui/src/pages/ServiceVersionPage

서비스의 이전 버전을 비교해 보여 주는 ServiceVersionPage 와 ServiceVersionMainTabContent. 버전 간 변경된 자산 목록을 표시한다.

## ServiceVersionMainTabContent.interface.ts
- 이 파일을 씀 (1): ui:pages/ServiceVersionPage/ ServiceVersionMainTabContent.tsx
- 이 파일이 씀 (4): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ service.interface.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.interface.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ paging.json

## ServiceVersionMainTabContent.tsx
- 이 파일을 씀 (1): ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx
- 이 파일이 씀 (13): ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Tag/TagsViewer/ TagsViewer.interface.ts; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Table/ Table.tsx; ui:constants/ Table.constants.ts, constants.ts; ui:hooks/ useFqn.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.interface.ts; ui:pages/ServiceVersionPage/ ServiceVersionMainTabContent.interface.ts; ui:utils/ EntityVersionUtilsPure.ts, ServiceMainTabContentUtils.tsx, useRequiredParams.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## ServiceVersionPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (35): ui:components/DataAssets/DataAssetsVersionHeader/ DataAssetsVersionHeader.tsx; ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeLine.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:constants/ Feeds.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ common.enum.ts, entity.enum.ts, service.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.interface.ts; ui:pages/ServiceVersionPage/ ServiceVersionMainTabContent.tsx; ui:rest/ SearchIndexAPI.ts, apiCollectionsAPI.ts, dashboardAPI.ts, databaseAPI.ts, driveAPI.ts, mlModelAPI.ts, pipelineAPI.ts, serviceAPI.ts, storageAPI.ts, topicsAPI.ts; ui:utils/ DatasetDetailsUtils.ts, EntityNameUtils.ts, EntityVersionUtilsPure.ts, PermissionsUtils.ts, RouterUtils.ts, ServicePureUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/data/ directory.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ entityHistory.json, include.json
