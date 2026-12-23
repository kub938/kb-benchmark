# openmetadata-ui/src/main/resources/ui/src/components/ServiceAgents/hooks

서비스 에이전트 훅. useMetadataAgents(SSE 실시간 갱신), useAgentRuns, useAgentLogs, useAgentActions, useAgentPermissions, useServiceProgressStream 을 둔다.

## useAgentActionAvailability.ts
- 이 파일을 씀 (5): ui:components/ServiceAgents/components/ AgentCard.component.tsx, AgentGroup.component.tsx, RunHistoryDrawer.component.tsx; ui:components/Settings/Services/Ingestion/ AddIngestionButton.component.tsx; ui:components/integration/ConnectionServiceDetailsPage/ useServiceAgents.ts
- 이 파일이 씀 (1): ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx

## useAgentActions.ts
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx
- 이 파일이 씀 (3): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ ToastUtils.ts

## useAgentLogs.ts
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx
- 이 파일이 씀 (4): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/utils/ agentsDataMapper.ts; ui:hooks/ useIngestionLogSource.ts; ui:utils/ SseStreamUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## useAgentPermissions.ts
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx
- 이 파일이 씀 (3): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:enums/ permissions.enum.ts; ui:hooks/useEntityPermissions/ useBulkEntityPermissions.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## useAgentRuns.ts
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ RunHistoryDrawer.component.tsx
- 이 파일이 씀 (4): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/utils/ agentsDataMapper.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ ToastUtils.ts

## useMetadataAgents.ts
- 설명: 서비스 페이지의 pipelines 를 Agent 배열로 바꾸고 서비스 SSE 진행 이벤트를 반영한다. [pipelines] effect 가 서버 목록과 스트림 발견 파이프라인을 합쳐 agents 를 통째로 다시 만들고, handleProgressEvent 는 이미 있는 Agent 필드만 바꾼다. ServiceDetailsPage 가 쓰고 useServiceProgressStream, agentsDataMapper 를 쓴다.
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ useServiceAgents.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (8): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/hooks/ useServiceProgressStream.ts; ui:components/ServiceAgents/utils/ agentsDataMapper.ts; ui:constants/ Services.constant.ts; ui:enums/ entity.enum.ts, service.enum.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ AgentsProgressPureUtils.ts
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json, serviceProgressEvent.json

## useServiceProgressStream.ts
- 설명: 서비스별 SSE 연결 하나를 구독자들이 공유하는 훅. fetchEventSource 로 연결하고 끊기면 지수 백오프로 재연결하며 메시지를 모든 구독자에게 전달한다. useMetadataAgents 가 쓰고 서버의 /services/ingestionPipelines/progress/service/{type}/{fqn}/stream 과 이어진다.
- 이 파일을 씀 (1): ui:components/ServiceAgents/hooks/ useMetadataAgents.ts
- 이 파일이 씀 (6): ui:enums/ service.enum.ts; ui:utils/ HistoryUtils.ts, ServicePureUtils.ts, SseStreamUtils.ts, StringUtils.ts, SwTokenStorageUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ serviceProgressEvent.json
