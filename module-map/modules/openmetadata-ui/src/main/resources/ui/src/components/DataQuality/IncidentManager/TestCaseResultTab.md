# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/IncidentManager/TestCaseResultTab

인시던트 관리의 테스트 케이스 결과 탭. useTestCaseResultTab이 테스트 정의, 권한, 파라미터, 버전별 설명·태그를 준비하고 편집 가능 여부를 판단한다.

## TestCaseResultTab.component.tsx
- 이 파일을 씀 (1): ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts
- 이 파일이 씀 (18): ui-core:components/base/box/ box.tsx; ui:components/DataProducts/DataProductsContainer/ DataProductsContainer.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.interface.ts, TestCaseResultTab.utils.ts, useTestCaseResultTab.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard/ TestCaseConfigurationCard.tsx, TestCaseConfigurationCard.types.ts; ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseTestSuitesCard/ TestCaseTestSuitesCard.tsx; ui:components/Database/Profiler/TestSummary/ TestSummary.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Tag/TagsViewer/ TagsViewer.interface.ts; ui:components/common/EntityDescription/ Description.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useAppMode.ts, useEntityRules.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:utils/ EntityVersionUtils.tsx
- 쓰는 스키마 (2): schema:api/domains/ createDataProduct.json; schema:tests/ testCase.json

## TestCaseResultTab.interface.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (2): ui:components/DataQuality/IncidentManager/TestCaseResultTab/TestCaseConfigurationCard/ TestCaseConfigurationCard.types.ts; ui:rest/ changeSummaryAPI.ts
- 쓰는 스키마 (3): schema:entity/domains/ dataProduct.json; schema:tests/ testCase.json, testDefinition.json

## TestCaseResultTab.utils.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (2): ui:components/Database/Profiler/TestSummary/ TestSummary.utils.ts; ui:utils/DataQuality/ TestSummaryGraphUtils.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testDefinition.json

## TestCaseResultTabClassBase.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ useTestCaseResultTab.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData/ FailedTestCaseSampleData.component.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestCaseResultTab.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (14): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTabClassBase.ts; ui:constants/ Feeds.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useChangeSummary.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ changeSummaryAPI.ts, testAPI.ts; ui:utils/ EntityVersionUtils.interface.ts, EntityVersionUtils.tsx, EntityVersionUtilsPure.ts, PermissionDerivation.ts, TablePureUtils.ts, TagsPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/domains/ dataProduct.json; schema:tests/ testCase.json, testDefinition.json
