# openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/hooks

테스트 스위트 상세 화면의 훅 useTestSuiteDetailsPage. 번들 테스트 스위트의 데이터를 불러오고 핸들러를 제공한다.

## useTestSuiteDetailsPage.tsx
- 설명: 테스트 스위트 상세 화면 두 곳(TestSuiteDetailsPage.component, TestSuiteDetail)이 공유하는 훅. useEntityPermissions 로 권한을, testSuiteDetailsQueryFn(Include.All)로 스위트를, 검색 기반 쿼리로 테스트 케이스를 가져와 핸들러와 함께 돌려준다. 수정 핸들러는 queryClient.setQueryData(testSuiteQueryKey)로 캐시를 갱신한다. 복원 핸들러와 복원 권한은 반환하지 않는다.
- 이 파일을 씀 (2): ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.component.tsx, useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (25): ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:constants/ constants.ts, profiler.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useChangeSummary.ts, useEntityRules.ts, useFqn.ts; ui:hooks/paging/ usePaging.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.constants.ts, TestSuiteDetailsPage.interface.ts, TestSuiteDetailsPage.utils.ts; ui:rest/ testAPI.ts; ui:rest/queries/ testSuiteQuery.ts; ui:utils/ EntityNameUtils.ts, ObservabilityRouterClassBase.ts, PermissionsUtils.ts, TestCaseUtils.tsx, ToastUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/ policy.json; schema:tests/ testCase.json, testSuite.json
