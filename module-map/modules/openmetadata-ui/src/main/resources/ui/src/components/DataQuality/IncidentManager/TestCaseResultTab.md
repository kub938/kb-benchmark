# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/IncidentManager/TestCaseResultTab

테스트 케이스 상세의 결과 탭. TestCaseResultTab 과 useTestCaseResultTab 훅이 정의, 파라미터, 설명, 태그를 불러와 보여준다.

## TestCaseResultTab.component.tsx
- 이 파일을 씀 (1): ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts
- 이 파일이 씀 (16): ui-core:components/foundations/ typography.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataProducts/DataProductsContainer/ DataProductsContainer.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ useTestCaseResultTab.tsx; ui:components/Database/Profiler/TestSummary/ TestSummary.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Tag/TagsViewer/ TagsViewer.interface.ts; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:enums/ codemirror.enum.ts, entity.enum.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:utils/ EntityVersionUtils.tsx; ui:utils/DataQuality/ TestCaseFormVariantUtils.ts
- 쓰는 스키마 (2): schema:api/domains/ createDataProduct.json; schema:tests/ testCase.json

## TestCaseResultTabClassBase.ts
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ useTestCaseResultTab.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData/ FailedTestCaseSampleData.component.tsx
- 쓰는 스키마 (1): schema:tests/ testCase.json

## useTestCaseResultTab.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx
- 이 파일이 씀 (14): ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTabClassBase.ts; ui:constants/ Feeds.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useChangeSummary.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ useTestCase.store.ts; ui:rest/ changeSummaryAPI.ts, testAPI.ts; ui:utils/ EntityVersionUtils.interface.ts, EntityVersionUtils.tsx, EntityVersionUtilsPure.ts, PermissionsUtils.ts, TablePureUtils.ts, TagsPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:entity/domains/ dataProduct.json; schema:entity/policies/ policy.json; schema:tests/ testCase.json, testDefinition.json
