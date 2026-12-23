# openmetadata-ui/src/main/resources/ui/src/components/Metric/AddMetric

메트릭 추가 폼과 생성 드로어. AddMetricForm, transformMetricFormData(CreateMetric 변환), useMetricCreateDrawer 훅이 있다.

## AddMetricForm.tsx
- 이 파일을 씀 (1): ui:components/Metric/AddMetric/ useMetricCreateDrawer.tsx
- 이 파일이 씀 (18): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/Metric/AddMetric/ AddMetricForm.types.ts; ui:constants/ constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ searchAPI.ts; ui:utils/ APIUtils.ts, ColorUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts, SearchPureUtils.ts; ui:utils/MetricEntityUtils/ MetricDisplayUtils.ts
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/ type.json

## AddMetricForm.types.ts
- 이 파일을 씀 (3): ui:components/Metric/AddMetric/ AddMetricForm.tsx, AddMetricForm.utils.ts, useMetricCreateDrawer.tsx
- 이 파일이 씀 (1): ui-core:components/application/form-field/ form-field.types.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## AddMetricForm.utils.ts
- 이 파일을 씀 (1): ui:components/Metric/AddMetric/ useMetricCreateDrawer.tsx
- 이 파일이 씀 (1): ui:components/Metric/AddMetric/ AddMetricForm.types.ts
- 쓰는 스키마 (2): schema:api/data/ createMetric.json; schema:entity/ type.json

## useMetricCreateDrawer.tsx
- 이 파일을 씀 (2): ui:components/Metric/MetricHierarchyCard/ MetricHierarchyCard.tsx; ui:pages/MetricsPage/MetricListPage/ MetricListPage.tsx
- 이 파일이 씀 (9): ui:components/Metric/AddMetric/ AddMetricForm.tsx, AddMetricForm.types.ts, AddMetricForm.utils.ts; ui:components/common/atoms/drawer/ useFormDrawer.tsx; ui:enums/ entity.enum.ts; ui:rest/ metricsAPI.ts; ui:utils/ FormDrawerUtils.ts, RouterUtils.ts, ToastUtils.ts
