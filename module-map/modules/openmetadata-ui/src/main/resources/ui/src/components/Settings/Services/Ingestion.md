# openmetadata-ui/src/main/resources/ui/src/components/Settings/Services/Ingestion

서비스의 인제스천 탭. Ingestion 컴포넌트가 파이프라인 목록을 보여 주고 AddIngestionButton 이 파이프라인 유형별 추가 버튼을 제공한다.

## AddIngestionButton.component.tsx
- 이 파일을 씀 (2): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx; ui:components/Settings/Services/Ingestion/MetadataAgentsWidget/ MetadataAgentsWidget.tsx
- 이 파일이 씀 (10): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx, Plus.tsx; ui:components/ServiceAgents/hooks/ useAgentActionAvailability.ts; ui:components/Settings/Services/Ingestion/ AddIngestionButton.interface.ts; ui:hoc/ LimitWrapper.tsx; ui:utils/ IngestionConfigUtils.ts, IngestionUtils.tsx, RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## AddIngestionButton.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/ AddIngestionButton.component.tsx
- 이 파일이 씀 (3): ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:enums/ service.enum.ts; ui:interface/ service.interface.ts
- 쓰는 스키마 (2): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## Ingestion.component.tsx
- 이 파일을 씀 (1): ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (15): ui-core:components/application/tabs/ tabs.tsx; ui-core:icons/ Code01.tsx, Suggestions.tsx; ui:components/ServiceAgents/components/ DeploymentSummaryCard.component.tsx, MetadataAgentsView.component.tsx; ui:components/Settings/Services/Ingestion/ ingestion.interface.ts; ui:components/common/AirflowMessageBanner/ AirflowMessageBanner.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ service.enum.ts; ui:hooks/ useFqn.ts; ui:utils/ RouterUtils.ts, ServiceInsightsWidgets.tsx, ServiceUtilClassBase.ts, useRequiredParams.ts

## ingestion.interface.ts
- 이 파일을 씀 (4): ui:components/Settings/Services/Ingestion/ Ingestion.component.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActions.interface.ts, PipelineActionsDropdown.interface.ts
- 이 파일이 씀 (7): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.interface.ts; ui:enums/ service.enum.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ service.interface.ts; ui:rest/ applicationAPI.ts
- 쓰는 스키마 (3): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ paging.json
