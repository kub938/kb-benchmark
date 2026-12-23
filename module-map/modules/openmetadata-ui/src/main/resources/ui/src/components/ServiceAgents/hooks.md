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
- 설명: 서비스의 메타데이터 Agent 뷰모델 배열을 만든다. pipelines prop 이 바뀌면 SSE 로 발견한 파이프라인과 합쳐 setAgents 로 통째로 다시 만들고, handleProgressEvent 가 진행 이벤트를 반영한다. 종료 이벤트 뒤 실행 중 Agent 가 없을 때만 완료 Agent 를 재조회한다. ServiceDetailsPage 가 호출하고 useServiceProgressStream, agentsDataMapper, AgentsProgressPureUtils 를 쓴다.
- 이 파일을 씀 (2): ui:components/integration/ConnectionServiceDetailsPage/ useServiceAgents.ts; ui:pages/ServiceDetailsPage/ ServiceDetailsPage.tsx
- 이 파일이 씀 (8): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/hooks/ useServiceProgressStream.ts; ui:components/ServiceAgents/utils/ agentsDataMapper.ts; ui:constants/ Services.constant.ts; ui:enums/ entity.enum.ts, service.enum.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ AgentsProgressPureUtils.ts
- 쓰는 스키마 (2): schema:entity/services/ingestionPipelines/ ingestionPipeline.json, serviceProgressEvent.json

## useServiceProgressStream.ts
- 이 파일을 씀 (1): ui:components/ServiceAgents/hooks/ useMetadataAgents.ts
- 이 파일이 씀 (6): ui:enums/ service.enum.ts; ui:utils/ HistoryUtils.ts, ServicePureUtils.ts, SseStreamUtils.ts, StringUtils.ts, SwTokenStorageUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ serviceProgressEvent.json
