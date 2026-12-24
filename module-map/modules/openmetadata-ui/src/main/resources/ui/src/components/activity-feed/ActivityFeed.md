# openmetadata-ui/src/main/resources/ui/src/components/activity-feed/ActivityFeed

엔티티 페이지의 Activity Feeds & Tasks 탭. ActivityFeed, ActivityFeedTasks, 날짜·상태 URL 파라미터 훅과 활동·태스크 개수 훅(useActivityFeedCounts)을 둔다.

## ActivityDateFilter.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbar.tsx
- 이 파일이 씀 (4): ui-core:icons/ Calendar.tsx, Clock.tsx; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbarMenu.tsx

## ActivityFeed.tsx
- 이 파일을 씀 (1): ui:components/activity-feed/ActivityFeed/ ActivityFeedEntityTab.tsx
- 이 파일이 씀 (11): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui:components/activity-feed/ActivityFeed/ ActivityFeed.utils.ts, ActivityFeedTasks.tsx, useActivityFeedCounts.ts; ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts, taskScope.utils.ts, useInboxActivity.ts; ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx; ui:hooks/ usePageScrollPane.ts

## ActivityFeed.utils.ts
- 이 파일을 씀 (2): ui:components/activity-feed/ActivityFeed/ ActivityFeed.tsx, ActivityFeedTabLabel.tsx

## ActivityFeedEntityTab.tsx
- 이 파일을 씀 (1): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx
- 이 파일이 씀 (12): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts, ActivityFeedTab.utils.ts; ui:components/activity-feed/ActivityFeed/ ActivityFeed.tsx, useActivityDatePresetParam.ts, useTaskStatusParam.ts; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:components/discovery/personal-space/InboxPage/ useLinkedTaskId.ts; ui:enums/ entity.enum.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityLink.ts, EntityUtilClassBase.ts

## ActivityFeedTabLabel.tsx
- 이 파일을 씀 (25): ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:pages/TagPage/ TagPage.tsx; ui:utils/ ChartDetailsUtils.tsx, ContainerDetailUtils.tsx, DashboardDataModelUtils.tsx, DashboardDetailsUtils.tsx, DataProductUtils.tsx, DatabaseSchemaTabsUtils.tsx, DirectoryDetailsUtils.tsx, DomainUtils.tsx, FileDetailsUtils.tsx, MlModelDetailsUtils.tsx, PipelineDetailsUtils.tsx, SearchIndexUtils.tsx, SpreadsheetDetailsUtils.tsx, StoredProceduresUtils.tsx, TableTabsUtils.tsx, TopicDetailsUtils.tsx, WorksheetDetailsUtils.tsx; ui:utils/APICollection/ APICollectionUtils.tsx; ui:utils/APIEndpoints/ APIEndpointUtils.tsx; ui:utils/Database/ DatabaseTabsUtils.tsx; ui:utils/Glossary/ GlossaryTermUtils.tsx; ui:utils/MetricEntityUtils/ MetricUtils.tsx
- 이 파일이 씀 (9): ui:components/activity-feed/ActivityFeed/ ActivityFeed.utils.ts, useActivityDatePresetParam.ts, useActivityFeedCounts.ts, useTaskStatusParam.ts; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:enums/ entity.enum.ts; ui:hooks/ useAppMode.ts, useEntityFeedLink.ts

## ActivityFeedTasks.tsx
- 이 파일을 씀 (1): ui:components/activity-feed/ActivityFeed/ ActivityFeed.tsx
- 이 파일이 씀 (14): ui-core:/ index.ts; ui-core:components/application/filter-select/ filter-select.shared.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ CheckCircle.tsx, FilterLines.tsx, LayersTwo01.tsx; ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/ taskScope.utils.ts, useTaskQueue.ts; ui:components/discovery/personal-space/InboxPage/components/ ActivityToolbarMenu.tsx, InboxTaskListToolbar.tsx, TaskQueueBody.tsx

## useActivityDatePresetParam.ts
- 이 파일을 씀 (3): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/activity-feed/ActivityFeed/ ActivityFeedEntityTab.tsx, ActivityFeedTabLabel.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/InboxPage/ inbox.utils.ts

## useActivityFeedCounts.ts
- 이 파일을 씀 (2): ui:components/activity-feed/ActivityFeed/ ActivityFeed.tsx, ActivityFeedTabLabel.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/InboxPage/ activityScope.ts, inbox.utils.ts, useInboxActivity.ts, useTaskStatusCounts.ts

## useTaskStatusParam.ts
- 이 파일을 씀 (2): ui:components/activity-feed/ActivityFeed/ ActivityFeedEntityTab.tsx, ActivityFeedTabLabel.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/InboxPage/ taskScope.utils.ts
