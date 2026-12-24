# openmetadata-ui/src/main/resources/ui/src/pages/KPIPage

KPI 추가/수정 페이지. AddKPIPage, EditKPIPage 와 공통 입력 필드인 KPIFormFields 로 구성되며 KPIFormValues 폼 값을 쓴다. 차트와 지표 유형은 생성 후 고정된다.

## AddKPIPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (19): ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ Breadcrumb.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withPageLayout.tsx; ui:pages/KPIPage/ KPIFormFields.tsx, KPIPage.interface.ts; ui:rest/ KpiAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/KPI/ KPIUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/kpi/ kpi.json

## EditKPIPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (23): ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/KPIPage/ KPIFormFields.tsx, KPIPage.interface.ts; ui:rest/ KpiAPI.ts; ui:utils/ DataInsightPureUtils.ts, ToastUtils.ts; ui:utils/KPI/ KPIUtils.ts
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json

## KPIFormFields.tsx
- 이 파일을 씀 (2): ui:pages/KPIPage/ AddKPIPage.tsx, EditKPIPage.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/application/date-picker/ date-picker.tsx; ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ hint-text.tsx, input.tsx; ui-core:components/base/slider/ slider.tsx; ui:hooks/ useStagedPickerValue.ts; ui:pages/KPIPage/ KPIPage.interface.ts; ui:utils/KPI/ KPIUtils.ts; ui:utils/date-time/ calendarDate.utils.ts
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json

## KPIPage.interface.ts
- 이 파일을 씀 (3): ui:pages/KPIPage/ AddKPIPage.tsx, EditKPIPage.tsx, KPIFormFields.tsx
- 쓰는 스키마 (1): schema:dataInsight/kpi/ kpi.json
