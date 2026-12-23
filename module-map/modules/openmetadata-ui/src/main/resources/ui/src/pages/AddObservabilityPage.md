# openmetadata-ui/src/main/resources/ui/src/pages/AddObservabilityPage

관찰 가능성(Observability) 알림을 추가하는 페이지 AddObservabilityPage. 알림 폼 데이터와 리소스, 템플릿 관련 인터페이스를 함께 정의한다.

## AddObservabilityPage.interface.ts
- 이 파일을 씀 (5): ui:pages/AddObservabilityPage/ AddObservabilityPage.tsx; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx; ui:pages/AddObservabilityPage/hooks/ useObservabilityAlertForm.ts, useObservabilityAlertResources.ts
- 이 파일이 씀 (2): ui:interface/observability/ alertForm.interface.ts; ui:utils/ AlertsClassBase.interface.ts
- 쓰는 스키마 (1): schema:events/ eventSubscription.json

## AddObservabilityPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AuthenticatedAppRouter.tsx, SettingsRouter.tsx
- 이 파일이 씀 (17): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ Bell01.tsx, Database01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:enums/ Axios.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useAppMode.ts; ui:pages/AddObservabilityPage/ AddObservabilityPage.interface.ts; ui:pages/AddObservabilityPage/components/ ObservabilityAlertForm.tsx; ui:pages/AddObservabilityPage/hooks/ useAlertFormAccess.ts, useObservabilityAlertForm.ts
- 쓰는 스키마 (2): schema:entity/events/ notificationTemplate.json; schema:events/ eventSubscription.json
