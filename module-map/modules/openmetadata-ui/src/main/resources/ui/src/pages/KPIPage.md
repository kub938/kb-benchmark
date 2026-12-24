# openmetadata-ui/src/main/resources/ui/src/pages/KPIPage

KPI 추가·수정 페이지. AddKPIPage 와 EditKPIPage 가 KPIFormValues 폼으로 KPI 목표를 만들고 고친다.

## AddKPIPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (16): ui:components/common/DatePicker/ DatePicker.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ Breadcrumb.constants.ts, DataInsight.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withPageLayout.tsx; ui:interface/ FormUtils.interface.ts; ui:pages/KPIPage/ KPIPage.interface.ts; ui:rest/ KpiAPI.ts; ui:utils/ DataInsightPureUtils.ts, ToastUtils.ts, formUtils.tsx; ui:utils/KPI/ KPIUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/kpi/ kpi.json

## EditKPIPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (18): ui:components/common/DatePicker/ DatePicker.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ DataInsight.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ authHooks.ts, useFqn.ts; ui:interface/ FormUtils.interface.ts; ui:pages/KPIPage/ KPIPage.interface.ts; ui:rest/ KpiAPI.ts; ui:utils/ DataInsightPureUtils.ts, ToastUtils.ts, formUtils.tsx; ui:utils/KPI/ KPIUtils.ts
- 쓰는 스키마 (2): schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/kpi/ kpi.json

## KPIPage.interface.ts
- 이 파일을 씀 (2): ui:pages/KPIPage/ AddKPIPage.tsx, EditKPIPage.tsx
