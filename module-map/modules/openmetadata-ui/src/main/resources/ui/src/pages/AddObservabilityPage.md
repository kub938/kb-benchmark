# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage

관측성(Observability) 알림을 추가하는 AddObservabilityPage. 리소스 설명자 변환 유틸과 폼 관련 타입을 포함한다.

## AddObservabilityPage.interface.ts
- 이 파일을 씀 (21): ui:components/Alerts/DestinationFormItem/ DestinationFormItem.component.tsx, DestinationFormItemFormBridge.tsx; ui:components/observability/Alerts/ AlertAiDestinationConfigFields.component.tsx, AlertAiForm.component.tsx, AlertAiFormFields.constants.ts, AlertAiFormFields.interface.ts, AlertAiFormFieldsPureUtils.ts, AlertAiFormFieldsSearchUtils.ts, AlertAiFormFieldsValidationUtils.ts, AlertEditModal.component.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx, ObservabilityAlertForm.utils.ts; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx; ui:pages/AddObservabilityPage/hooks/ useAlertFormData.ts, useAlertResources.ts, useObservabilityAlertForm.ts, useObservabilityAlertResources.ts, useObservabilityAlertTemplates.ts; ui:utils/Alerts/ AlertsUtilPure.ts, ClassicAlertForm.utils.ts
- 이 파일이 씀 (6): ui:components/common/InlineAlert/ InlineAlert.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:hooks/ useAlertSelection.ts; ui:utils/ AlertsClassBase.interface.ts, AlertsClassBase.ts
- 쓰는 스키마 (3): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json; schema:type/ changeEvent.json

## AddObservabilityPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AuthenticatedAppRouter.tsx, SettingsRouter.tsx
- 이 파일이 씀 (10): ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:enums/ common.enum.ts; ui:hoc/ withPageLayout.tsx; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json

## ObservabilityAlertForm.utils.ts
- 이 파일을 씀 (1): ui:pages/AddObservabilityPage/hooks/ useAlertResources.ts
- 이 파일이 씀 (1): ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts
- 쓰는 스키마 (2): schema:events/ eventSubscription.json, filterResourceDescriptor.json
