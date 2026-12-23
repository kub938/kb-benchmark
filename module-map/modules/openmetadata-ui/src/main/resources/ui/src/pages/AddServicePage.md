# openmetadata-ui/src/main/resources/ui/src/pages/AddServicePage

새 데이터 서비스를 만드는 AddServicePage. 서비스 종류 선택, 이름 검증(useServiceNameValidation), 연결 설정 단계를 진행한다.

## AddServicePage.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (38): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Settings/Services/AddService/ServiceFlowStepper/ ServiceFlowStepper.tsx; ui:components/Settings/Services/AddService/ServiceNameCard/ ServiceNameCard.tsx; ui:components/Settings/Services/AddService/Steps/ SelectServiceType.tsx; ui:components/Settings/Services/ServiceConfig/ ConnectionConfigForm.interface.ts, ConnectionConfigForm.tsx, FiltersConfigForm.interface.ts, FiltersConfigForm.tsx; ui:components/common/FormPanelBody/ FormPanelBody.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/NavigationBlocker/ NavigationBlocker.tsx; ui:components/common/NavigationGuardModal/ NavigationGuardModal.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/ServiceDocPanel/ ServiceDocPanel.tsx; ui:constants/ Applications.constant.ts, Services.constant.ts; ui:enums/ service.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useApplicationStore.ts, useDomainStore.ts, useFieldFocusManagement.ts; ui:interface/ service.interface.ts; ui:pages/AddServicePage/ AddServicePage.interface.ts, useServiceNameValidation.ts; ui:rest/ applicationAPI.ts, serviceAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, EntityDisplayUtils.tsx, EntityPureUtils.ts, ServicePureUtils.ts, ServiceUtilClassBase.ts, ServiceUtils.tsx, ToastUtils.ts, formUtils.tsx, useRequiredParams.ts; ui:utils/i18next/ LocalUtil.tsx

## AddServicePage.interface.ts
- 이 파일을 씀 (2): ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (1): ui:interface/ service.interface.ts

## useServiceNameValidation.ts
- 이 파일을 씀 (2): ui:pages/AddServicePage/ AddServicePage.component.tsx; ui:pages/EmbeddedAddServicePage/ EmbeddedAddServicePage.component.tsx
- 이 파일이 씀 (2): ui:enums/ service.enum.ts; ui:rest/ serviceAPI.ts
