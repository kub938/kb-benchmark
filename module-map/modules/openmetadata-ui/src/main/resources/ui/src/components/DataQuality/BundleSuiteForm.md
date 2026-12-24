# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/BundleSuiteForm

번들 테스트 스위트 생성 폼. BundleSuiteFormDrawer 와 BundleSuiteFormBody, buildCreateTestSuite·buildBundlePipelinePayload 로 요청 데이터를 만든다.

## BundleSuiteForm.interface.ts
- 이 파일을 씀 (3): ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormBody.tsx, BundleSuiteFormDrawer.tsx, transformBundleSuiteFormData.ts
- 이 파일이 씀 (1): ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.interface.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json, testSuite.json

## BundleSuiteFormBody.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx
- 이 파일이 씀 (19): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx, AddTestCaseList.interface.ts; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteForm.interface.ts; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:constants/ DataQuality.constants.ts, Schedular.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:utils/ CronExpressionUtils.ts, formPureUtils.ts

## BundleSuiteFormDrawer.tsx
- 이 파일을 씀 (4): ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/observability/DataQuality/ DataQualityPage.tsx; ui:components/observability/ObservabilityLayout/ ObservabilityLayout.tsx; ui:pages/DataQuality/ DataQualityPage.tsx
- 이 파일이 씀 (17): ui-core:components/base/form/ hook-form.tsx; ui:components/DataQuality/BundleSuiteForm/ BundleSuiteForm.interface.ts, BundleSuiteFormBody.tsx, transformBundleSuiteFormData.ts; ui:components/common/atoms/drawer/ useFormDrawer.tsx; ui:constants/ Schedular.constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ Axios.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ ingestionPipelineAPI.ts, miscAPI.ts, testAPI.ts; ui:utils/ EntityNameUtils.ts, FormDrawerUtils.ts, ToastUtils.ts, formPureUtils.ts
- 쓰는 스키마 (2): schema:api/tests/ createTestSuite.json; schema:tests/ testSuite.json

## transformBundleSuiteFormData.ts
- 이 파일을 씀 (1): ui:components/DataQuality/BundleSuiteForm/ BundleSuiteFormDrawer.tsx
- 이 파일이 씀 (5): ui:components/DataQuality/BundleSuiteForm/ BundleSuiteForm.interface.ts; ui:enums/ user.enum.ts; ui:utils/ FqnUtils.ts, ServicePureUtils.ts, StringUtils.ts
- 쓰는 스키마 (4): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:api/tests/ createTestSuite.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testSuite.json
