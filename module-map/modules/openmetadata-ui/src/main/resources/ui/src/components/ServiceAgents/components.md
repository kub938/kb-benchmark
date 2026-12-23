# openmetadata-ui/src/main/resources/ui/src/components/ServiceAgents/components

서비스 에이전트 화면 컴포넌트. MetadataAgentsView, AgentCard, AgentGroup, RunHistoryDrawer, RunStepRow, DeploymentSummaryCard 등을 둔다.

## AgentCard.component.tsx
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ AgentGroup.component.tsx
- 이 파일이 씀 (21): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ AlertCircle.tsx, AlertTriangle.tsx, AlignLeft.tsx, Calendar.tsx, Clock.tsx, Database01.tsx, Terminal.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/components/ AgentOverflowMenu.component.tsx; ui:components/ServiceAgents/components/shared/ Metric.component.tsx, ProgressBar.component.tsx, StatusPill.component.tsx; ui:components/ServiceAgents/hooks/ useAgentActionAvailability.ts; ui:components/ServiceAgents/utils/ agents.utils.ts; ui:hooks/ useScheduleDescriptionTexts.ts

## AgentCardSkeleton.component.tsx
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ AgentGroup.component.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## AgentGroup.component.tsx
- 설명: Agent 카드 목록을 그린다. isLoading 이면 스켈레톤, agents 가 비면 emptyPlaceholder, 아니면 agent.id 를 key 로 AgentCard 를 그린다. MetadataAgentsView 가 쓰고 Ingestion.component 의 isLoading 이 그대로 전달된다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx
- 이 파일이 씀 (13): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ ChevronDown.tsx, Plus.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/components/ AgentCard.component.tsx, AgentCardSkeleton.component.tsx; ui:components/ServiceAgents/hooks/ useAgentActionAvailability.ts; ui:components/common/Loader/ Loader.tsx

## AgentOverflowMenu.component.tsx
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ AgentCard.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ DotsVertical.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/utils/ agents.utils.ts; ui:components/common/Loader/ Loader.tsx

## DeploymentSummaryCard.component.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/ Ingestion.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:icons/ Check.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/utils/ agents.utils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## MetadataAgentsView.component.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/ Ingestion.component.tsx
- 이 파일이 씀 (22): ui-core:icons/ Code01.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/components/ AgentGroup.component.tsx, RunHistoryDrawer.component.tsx; ui:components/ServiceAgents/hooks/ useAgentActions.ts, useAgentLogs.ts, useAgentPermissions.ts; ui:components/Settings/Services/Ingestion/ AddIngestionButton.component.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/LogViewerModal/ LogViewerModal.component.tsx; ui:constants/ constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.tsx; ui:enums/ service.enum.ts; ui:hooks/ useApplicationStore.ts; ui:interface/ service.interface.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, EntityNameUtils.ts, IngestionUtils.tsx, ServiceUtilClassBase.ts, ToastUtils.ts; ui:utils/Export/ ExportUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## RunGlyph.component.tsx
- 이 파일을 씀 (2): ui:components/ServiceAgents/components/ RunHistoryDrawer.component.tsx, RunStepRow.component.tsx
- 이 파일이 씀 (1): ui:components/ServiceAgents/ AgentsPage.interface.ts

## RunHistoryDrawer.component.tsx
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx
- 이 파일이 씀 (16): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AlignLeft.tsx, LinkExternal02.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/components/ RunGlyph.component.tsx, RunStepRow.component.tsx; ui:components/ServiceAgents/hooks/ useAgentActionAvailability.ts, useAgentRuns.ts; ui:components/ServiceAgents/utils/ agents.utils.ts; ui:utils/date-time/ DateTimeUtils.ts

## RunStepRow.component.tsx
- 이 파일을 씀 (1): ui:components/ServiceAgents/components/ RunHistoryDrawer.component.tsx
- 이 파일이 씀 (10): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ AlertTriangle.tsx, ChevronRight.tsx, Copy01.tsx, Lightbulb03.tsx; ui:components/ServiceAgents/ AgentsPage.interface.ts; ui:components/ServiceAgents/components/ RunGlyph.component.tsx; ui:components/ServiceAgents/utils/ agents.utils.ts; ui:hooks/ useClipBoard.ts
