# openmetadata-ui/src/main/resources/ui/src/components/Metric/AddMetric

메트릭 추가 폼과 생성 서랍(AddMetricForm, useMetricCreateDrawer). transformMetricFormData 가 폼 값을 CreateMetric payload 로 바꾸고 접수 폼을 불러온다.

## AddMetricForm.tsx
- 이 파일을 씀 (1): ui:components/Metric/AddMetric/ useMetricCreateDrawer.tsx
- 이 파일이 씀 (16): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/Domain/AddDomainForm/ AddDomainForm.interface.ts, AddDomainFormExtensionFields.tsx; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:components/Metric/AddMetric/ AddMetricForm.types.ts, useMetricOptions.ts; ui:components/common/Loader/ Loader.tsx; ui:constants/ regex.constants.ts; ui:hooks/ useApplicationStore.ts; ui:utils/MetricEntityUtils/ MetricDisplayUtils.ts, MetricSettingsUtils.ts
- 쓰는 스키마 (1): schema:api/data/ createMetric.json

## AddMetricForm.types.ts
- 이 파일을 씀 (4): ui:components/Metric/AddMetric/ AddMetricForm.tsx, AddMetricForm.utils.ts, useMetricCreateDrawer.tsx, useMetricOptions.ts
- 이 파일이 씀 (2): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Metric/AddMetric/ useMetricIntakeForm.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## AddMetricForm.utils.ts
- 이 파일을 씀 (1): ui:components/Metric/AddMetric/ useMetricCreateDrawer.tsx
- 이 파일이 씀 (3): ui:components/Metric/AddMetric/ AddMetricForm.types.ts; ui:utils/ IntakeFormExtensionUtils.ts; ui:utils/MetricEntityUtils/ MetricSettingsUtils.ts
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/ type.json

## useMetricCreateDrawer.tsx
- 이 파일을 씀 (2): ui:components/Metric/MetricHierarchyCard/ MetricHierarchyCard.tsx; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx
- 이 파일이 씀 (14): ui:components/Glossary/AddGlossary/ AddGlossary.utils.ts; ui:components/Metric/AddMetric/ AddMetricForm.tsx, AddMetricForm.types.ts, AddMetricForm.utils.ts, useMetricIntakeForm.ts; ui:components/common/atoms/drawer/ useFormDrawer.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts; ui:rest/ metricsAPI.ts; ui:utils/ FormDrawerUtils.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/MetricEntityUtils/ MetricSettingsUtils.ts

## useMetricIntakeForm.ts
- 이 파일을 씀 (2): ui:components/Metric/AddMetric/ AddMetricForm.types.ts, useMetricCreateDrawer.tsx
- 이 파일이 씀 (3): ui:rest/ intakeFormsAPI.ts, metadataTypeAPI.ts; ui:utils/ IntakeFormUtils.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## useMetricOptions.ts
- 이 파일을 씀 (1): ui:components/Metric/AddMetric/ AddMetricForm.tsx
- 이 파일이 씀 (7): ui:components/Metric/AddMetric/ AddMetricForm.types.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ useSearchPicker.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts
