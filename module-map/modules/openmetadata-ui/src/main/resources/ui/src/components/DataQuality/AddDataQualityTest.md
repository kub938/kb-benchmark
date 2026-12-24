# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/AddDataQualityTest

테스트 케이스와 테스트 스위트 추가 화면의 공통 인터페이스. TestSuiteIngestion 과 rightPanelData 의 우측 패널 안내 문구를 둔다.

## AddDataQualityTest.interface.ts
- 이 파일을 씀 (8): ui:components/DataQuality/AddDataQualityTest/ TestSuiteIngestion.tsx; ui:components/DataQuality/AddDataQualityTest/components/ AddTestSuitePipeline.tsx, ParameterForm.tsx, RightPanel.tsx, TestCaseFormDrawer.tsx, transformTestCaseFormData.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 이 파일이 씀 (1): ui:rest/ testAPI.ts
- 쓰는 스키마 (6): schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json, testDefinition.json, testSuite.json

## TestSuiteIngestion.tsx
- 이 파일을 씀 (1): ui:pages/TestSuiteIngestionPage/ TestSuiteIngestionPage.tsx
- 이 파일이 씀 (17): ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/AddDataQualityTest/components/ AddTestSuitePipeline.tsx; ui:components/Modals/DeployIngestionLoaderModal/ DeployIngestionLoaderModal.tsx; ui:components/common/SuccessScreen/ SuccessScreen.tsx; ui:constants/ constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ form.enum.ts, ingestion.enum.ts; ui:hooks/ useFqn.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ CronExpressionUtils.ts, EntityNameUtils.ts, FqnUtils.ts, ServicePureUtils.ts, StringUtils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## rightPanelData.ts
- 이 파일을 씀 (1): ui:pages/TestSuiteIngestionPage/ TestSuiteIngestionPage.tsx
- 이 파일이 씀 (1): ui:utils/i18next/ LocalUtil.tsx
