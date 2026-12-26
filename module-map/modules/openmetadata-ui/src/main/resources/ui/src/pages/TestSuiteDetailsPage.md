# openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage

테스트 스위트 상세 화면 TestSuiteDetailsPage.component 와 동기화 판별 유틸. isUnfilteredTestCaseRequest, isTestCaseListSynchronized 로 테스트 케이스 목록 갱신 상태를 판단한다.

## TestSuiteDetailsPage.component.tsx
- 설명: 기본 테스트 스위트 상세 화면. useTestSuiteDetailsPage 반환값으로 헤더, 탭, 관리 버튼을 그린다. ManageButton 에 canDelete, deleted, 이름 변경 권한만 넘기고 canRestore 와 onRestoreEntity 는 넘기지 않는다.
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (35): ui-core:components/application/modals/ modal.tsx; ui-core:components/application/owner/ owner.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ TestSuite.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx; ui:components/DataQuality/TestSuite/TestSuitePipelineTab/ TestSuitePipelineTab.component.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/common/atoms/navigation/ useListSearchInput.tsx; ui:constants/ Learning.constants.ts; ui:enums/ entity.enum.ts; ui:pages/DataQuality/ DataQualityPage.interface.ts; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx; ui:utils/ DataAssetsHeader.utils.tsx, EntityNameUtils.ts, ObservabilityRouterClassBase.ts, PermissionDerivation.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/policies/ policy.json

## TestSuiteDetailsPage.constants.ts
- 이 파일을 씀 (2): ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.utils.ts; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (1): ui:rest/ testAPI.ts

## TestSuiteDetailsPage.interface.ts
- 이 파일을 씀 (2): ui:pages/TestSuiteDetailsPage/ useTestSuiteDetailsPage.tsx; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (7): ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:rest/ changeSummaryAPI.ts, testAPI.ts; ui:utils/ TestCaseUtils.tsx
- 쓰는 스키마 (2): schema:tests/ testCase.json, testSuite.json

## TestSuiteDetailsPage.utils.ts
- 이 파일을 씀 (1): ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
- 이 파일이 씀 (2): ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.constants.ts; ui:rest/ testAPI.ts

## useTestSuiteDetailsPage.tsx
- 이 파일을 씀 (1): ui:components/observability/TestSuiteDetail/ TestSuiteDetail.tsx
- 이 파일이 씀 (2): ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.interface.ts; ui:pages/TestSuiteDetailsPage/hooks/ useTestSuiteDetailsPage.tsx
