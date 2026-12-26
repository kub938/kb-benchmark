# openmetadata-ui/src/main/resources/ui/src/pages/IncidentManager/IncidentManagerDetailPage

테스트 케이스 상세·인시던트 상세 페이지. useTestCaseDetailPage 와 useTestCaseStore 가 데이터를 관리하고, 다음 실행 시각을 조회한다.

## IncidentManagerDetailPage.constants.ts
- 이 파일을 씀 (3): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx, IncidentManagerDetailPage.utils.ts
- 이 파일이 씀 (1): ui:constants/ Ingestions.constant.ts

## IncidentManagerDetailPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AuthenticatedAppRouter.tsx; ui:pages/TestCaseVersionPage/ TestCaseVersionPage.tsx
- 이 파일이 씀 (35): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ RefreshCcw01.tsx, TestCase.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/DataAssets/DataAssetsHeader/ StatItem.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.component.tsx, TestCaseLastRunBanner.component.tsx, useTestCaseIncidentHeader.ts; ui:components/Entity/EntityDetailsPageSkeleton/ EntityDetailsPageSkeleton.tsx; ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeLine.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/Badge/ Badge.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:enums/ entity.enum.ts, service.enum.ts; ui:hooks/ useAppMode.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.constants.ts, IncidentManagerDetailPage.utils.ts, TestCaseHeaderTitle.component.tsx, TestCaseTabBarExtraContent.component.tsx, useTestCaseDetailPage.tsx; ui:utils/ FeedUtilsPure.ts, Fqn.ts, ObservabilityRouterClassBase.ts, RouterUtils.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts

## IncidentManagerDetailPage.utils.ts
- 이 파일을 씀 (2): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (6): ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.constants.ts, useTestCaseDetailPage.tsx; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ CronUtils.ts, EntityNameUtils.ts
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json

## TestCaseClassBase.ts
- 이 파일을 씀 (5): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestCaseFormDrawer.tsx, transformTestCaseFormData.ts; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx
- 이 파일이 씀 (13): ui-core:components/application/form-field/ form-field.types.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/IncidentManager/DimensionalityTab/ DimensionalityTab.tsx; ui:components/DataQuality/IncidentManager/SqlQueryTab/ SqlQueryTab.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:enums/ entity.enum.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:api/tests/ createTestCase.json; schema:tests/ testDefinition.json

## TestCaseHeaderTitle.component.tsx
- 이 파일을 씀 (2): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx; ui:utils/ EntitySearchUtils.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## TestCaseTabBarExtraContent.component.tsx
- 이 파일을 씀 (1): ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Collapse.tsx, Expand.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx

## useTestCase.store.ts
- 이 파일을 씀 (7): ui:components/DataQuality/IncidentManager/DimensionalityTab/ DimensionalityTab.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ useTestCaseIncidentHeader.ts; ui:components/DataQuality/IncidentManager/SqlQueryTab/ SqlQueryTab.component.tsx; ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal/ AddSqlQueryFormModal.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ useTestCaseResultTab.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCaseDetailPage.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/IncidentManager/ useTestCase.store.ts

## useTestCaseDetailPage.tsx
- 설명: 테스트 케이스 상세 훅. canRestorePermission 을 canEditAll 로 두고, handleRestore 가 restoreTestCase 호출 후 상태 갱신과 성공 토스트(server.restore-entity-success), 실패 시 showErrorToast 를 처리해 boolean 을 돌려준다. TestCaseDetail 이 ManageButton 에 이를 넘긴다.
- 이 파일을 씀 (5): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx, IncidentManagerDetailPage.utils.ts, TestCaseHeaderTitle.component.tsx, TestCaseTabBarExtraContent.component.tsx
- 이 파일이 씀 (22): ui-core:icons/ Dimension.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:constants/ Feeds.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useEntityFeedCounts.ts, useFqn.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:interface/ feed.interface.ts; ui:pages/IncidentManager/ IncidentManager.interface.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts, useTestCase.store.ts; ui:rest/ testAPI.ts; ui:rest/queries/ incidentManagerQuery.ts; ui:utils/ EntityVersionUtilsPure.ts, ObservabilityRouterClassBase.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json; schema:type/ entityHistory.json
