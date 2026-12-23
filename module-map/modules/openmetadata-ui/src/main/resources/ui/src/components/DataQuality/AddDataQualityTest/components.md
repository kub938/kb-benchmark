# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/AddDataQualityTest/components

테스트 케이스 생성/수정 폼. TestCaseFormDrawer, TestCaseFormBody, ParameterForm, TableDiffFields 와 transformTestCaseFormData 로 payload 를 만든다.

## AddTestSuitePipeline.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/AddDataQualityTest/ TestSuiteIngestion.tsx
- 이 파일이 씀 (13): ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx, AddTestCaseListForm.utils.ts; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.interface.ts, ScheduleInterval.tsx; ui:constants/ Schedular.constants.ts; ui:hooks/ useFqn.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/ FormUtils.interface.ts; ui:rest/ testAPI.ts; ui:utils/ SchedularUtils.tsx, StringUtils.ts, formUtils.tsx

## ParameterFields.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx
- 이 파일이 씀 (17): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TableDiffFields.tsx, TestCaseFormV1.interface.ts; ui:components/Database/SchemaEditor/ CodeEditor.tsx; ui:constants/ TestSuite.constant.ts, profiler.constant.ts; ui:enums/ codemirror.enum.ts; ui:utils/ EntityNameUtils.ts; ui:utils/ParameterForm/ ParameterFieldsUtils.ts, ParameterFormUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ testDefinition.json

## ParameterForm.tsx
- 이 파일이 씀 (14): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/Database/SchemaEditor/ CodeEditor.tsx; ui:constants/ TestSuite.constant.ts, char.constants.ts, constants.ts, profiler.constant.ts; ui:enums/ codemirror.enum.ts, search.enum.ts; ui:interface/ search.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts, formPureUtils.ts; ui:utils/ParameterForm/ ParameterFormUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ testDefinition.json

## RightPanel.tsx
- 이 파일을 씀 (2): ui:pages/AddCustomMetricPage/ AddCustomMetricPage.tsx; ui:pages/TestSuiteIngestionPage/ TestSuiteIngestionPage.tsx
- 이 파일이 씀 (1): ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts

## TableDiffFields.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, transformTestCaseFormData.ts
- 이 파일이 씀 (12): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormV1.interface.ts; ui:constants/ char.constants.ts, constants.ts; ui:enums/ search.enum.ts; ui:interface/ search.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/ParameterForm/ ParameterFieldsUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:tests/ testDefinition.json

## TestCaseFormBody.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx
- 이 파일이 씀 (32): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, TestCaseFormV1.interface.ts, TestCaseSchedulerSection.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/common/SelectionCardGroup/ SelectionCardGroup.tsx; ui:components/common/TagSuggestion/ TagSuggestion.tsx; ui:constants/ constants.ts, regex.constants.ts, service-guide.constant.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ search.enum.ts; ui:interface/ search.interface.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:rest/ ingestionPipelineAPI.ts, searchAPI.ts, tableAPI.ts, testAPI.ts; ui:utils/ CronExpressionUtils.ts, EntityNameUtils.ts, formPureUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts, FormFieldDocs.ts; ui:utils/ParameterForm/ ParameterFieldsUtils.ts
- 쓰는 스키마 (4): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/data/ container.json, table.json; schema:tests/ testDefinition.json

## TestCaseFormDrawer.tsx
- 이 파일을 씀 (6): ui:components/DataContract/ContractQualityFormTab/ ContractQualityFormTab.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/Database/Profiler/TableProfiler/ TableProfilerProvider.tsx; ui:pages/DataQuality/ DataQualityPage.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx
- 이 파일이 씀 (31): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx, TestCaseFormV1.interface.ts, transformTestCaseFormData.ts; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/ServiceDocPanel/ ServiceDocPanel.tsx; ui:components/common/atoms/drawer/ AiFormModal.tsx, useFormDrawer.tsx; ui:constants/ Schedular.constants.ts, service-guide.constant.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, service.enum.ts; ui:interface/ search.interface.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:rest/ ingestionPipelineAPI.ts, testAPI.ts; ui:utils/ EntityNameUtils.ts, FormDrawerUtils.ts, ToastUtils.ts, formPureUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts, FormHintDocUtils.ts, TestCaseFormVariantUtils.ts
- 쓰는 스키마 (3): schema:tests/ testCase.json, testDefinition.json, testSuite.json

## TestCaseFormV1.interface.ts
- 이 파일을 씀 (10): ui:components/DataContract/ContractQualityFormTab/ ContractQualityFormTab.tsx; ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, TableDiffFields.tsx, TestCaseFormBody.tsx, TestCaseFormDrawer.tsx, TestCaseSchedulerSection.tsx, transformTestCaseFormData.ts; ui:components/Database/Profiler/DataObservability/TabFilters/ TabFilters.tsx; ui:components/Database/Profiler/TableProfiler/ TableProfiler.interface.ts, TableProfilerProvider.tsx
- 이 파일이 씀 (3): ui-core:components/application/form-field/ form-field.types.ts; ui:components/common/SelectionCardGroup/ SelectionCardGroup.interface.ts; ui:interface/ search.interface.ts
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:tests/ testCase.json, testDefinition.json, testSuite.json

## TestCaseSchedulerSection.tsx
- 이 파일을 씀 (1): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormBody.tsx
- 이 파일이 씀 (12): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormV1.interface.ts; ui:components/DataQuality/AddTestCaseList/ AddTestCaseList.component.tsx, AddTestCaseList.interface.ts; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleIntervalV1.tsx; ui:constants/ Schedular.constants.ts; ui:utils/ StringUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## transformTestCaseFormData.ts
- 이 파일을 씀 (1): ui:components/DataQuality/AddDataQualityTest/components/ TestCaseFormDrawer.tsx
- 이 파일이 씀 (14): ui-core:components/application/form-field/ form-field.types.ts; ui:components/DataQuality/AddDataQualityTest/ AddDataQualityTest.interface.ts; ui:components/DataQuality/AddDataQualityTest/components/ TableDiffFields.tsx, TestCaseFormV1.interface.ts; ui:components/DataQuality/AddTestCaseList/ AddTestCaseListForm.utils.ts; ui:constants/ TestSuite.constant.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ TestCaseClassBase.ts; ui:utils/ EntityPureUtils.ts, FeedUtilsPure.ts, ServicePureUtils.ts, StringUtils.ts, TablePureUtils.ts; ui:utils/ParameterForm/ ParameterFieldsUtils.ts; ui:utils/TableTags/ TableTags.utils.tsx
- 쓰는 스키마 (8): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:api/tests/ createTestCase.json; schema:entity/data/ table.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json, testDefinition.json, testSuite.json; schema:type/ tagLabel.json
