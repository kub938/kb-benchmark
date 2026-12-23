# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage

관찰 가능성(Observability) 알림을 추가하는 페이지 AddObservabilityPage. 알림 폼 데이터와 리소스, 템플릿 관련 인터페이스를 함께 정의한다.

## AddObservabilityPage.interface.ts
- 이 파일을 씀 (19): ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx, DestinationFormItemFormBridge.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiForm.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsValidationUtils.ts, AlertEditModal.component.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts, useAlertResources.ts, useObservabilityAlertForm.ts, useObservabilityAlertResources.ts, useObservabilityAlertTemplates.ts; ui:utils/Alerts/ AlertsUtilPure.ts, ClassicAlertForm.utils.ts
- 이 파일이 씀 (6): ui:components/common/InlineAlert/ InlineAlert.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useAlertSelection.ts; ui:utils/ AlertsClassBase.interface.ts, AlertsClassBase.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json

## AddObservabilityPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AuthenticatedAppRouter.tsx, SettingsRouter.tsx
- 이 파일이 씀 (17): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ Bell01.tsx, Database01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:enums/ Axios.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useAppMode.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx; ui:pages/AddObservabilityPage/hooks/ useAlertFormAccess.ts, useObservabilityAlertForm.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json
