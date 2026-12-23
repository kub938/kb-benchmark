# openmetadata-ui/src/main/resources/ui/src/components/ServiceAgents/utils

서비스 에이전트 유틸. agents.utils 의 권한, ETA 계산, shouldShowLastRunMetric, getFinishedSuffix 와 agentsDataMapper 의 mapPipelineToAgent, mapPipelineStatusToRun, parseLogLines 변환을 둔다.

## agents.utils.ts
- 이 파일을 씀 (7): ui:components/ServiceAgents/components/ AgentCard.component.tsx, AgentOverflowMenu.component.tsx, DeploymentSummaryCard.component.tsx, MetadataAgentsView.component.tsx, RunHistoryDrawer.component.tsx, RunStepRow.component.tsx; ui:components/ServiceAgents/components/shared/ StatusPill.component.tsx
- 이 파일이 씀 (11): ui-core:icons/ BookClosed.tsx, Code01.tsx, Database.tsx, Grid01.tsx, LayersThree01.tsx, PlatformLineage.tsx, Shield01.tsx, Sparkle.tsx, Zap.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:utils/date-time/ DateTimeUtils.ts

## agentsDataMapper.ts
- 설명: mapPipelineToAgent 가 IngestionPipeline 을 화면용 Agent 로 바꾼다. pipelineStatuses[0] 의 상태로 진행률과 최근 실행을 계산하며 목록에서 빼는 필터는 없다. useMetadataAgents 가 쓴다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (3): ui:components/ServiceAgents/hooks/ useAgentLogs.ts, useAgentRuns.ts, useMetadataAgents.ts
- 이 파일이 씀 (6): ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:constants/ Schedular.constants.ts; ui:enums/ ServiceInsights.enum.ts; ui:utils/ AgentsStatusWidgetPureUtils.ts, IngestionLogsUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json
