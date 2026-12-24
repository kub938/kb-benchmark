# openmetadata-ui/src/main/resources/ui/src/components/ServiceInsights

서비스 인사이트 탭 ServiceInsightsTab. 에이전트 상태, 플랫폼 인사이트, 전체 자산 위젯을 모아 보여준다.

## ServiceInsightsTab.interface.ts
- 이 파일을 씀 (9): ui:components/ServiceInsights/ ServiceInsightsTab.tsx; ui:components/ServiceInsights/AgentsStatusWidget/ AgentsStatusWidget.interface.ts; ui:components/ServiceInsights/PlatformInsightsWidget/ PlatformInsightsWidget.interface.ts; ui:components/ServiceInsights/TotalDataAssetsWidget/ TotalDataAssetsWidget.interface.ts; ui:components/integration/ConnectionServiceDetailsPage/ useServiceAgents.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx; ui:utils/ AgentsStatusWidgetUtils.tsx, ServiceInsightsTabPureUtils.ts, ServiceInsightsWidgets.tsx
- 이 파일이 씀 (4): ui:components/ServiceInsights/PlatformInsightsWidget/ PlatformInsightsWidget.interface.ts; ui:constants/ ServiceInsightsTab.constants.ts; ui:interface/ service.interface.ts; ui:rest/ applicationAPI.ts
- 쓰는 스키마 (4): schema:entity/applications/ appRunRecord.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:governance/workflows/ workflowInstance.json, workflowInstanceState.json

## ServiceInsightsTab.tsx
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (24): ui-core:components/base/grid/ grid.tsx; ui:components/ServiceInsights/ ServiceInsightsTab.interface.ts; ui:components/ServiceInsights/AgentsStatusWidget/ AgentsStatusWidget.interface.ts; ui:constants/ ServiceInsightsTab.constants.ts, constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:enums/ DataInsight.enum.ts, search.enum.ts; ui:rest/ DataInsightAPI.ts, applicationAPI.ts, searchAPI.ts; ui:utils/ AgentsStatusWidgetPureUtils.ts, AgentsStatusWidgetUtils.tsx, EntityIconUtils.tsx, EntityNameUtils.ts, EntityPureUtils.ts, ServiceInsightsTabPureUtils.ts, ServiceInsightsTabUtils.tsx, ServicePureUtils.ts, ServiceUtilClassBase.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/common/ layout.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/applications/ appRunRecord.json; schema:governance/workflows/ workflowInstance.json
