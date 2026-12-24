# openmetadata-ui/src/main/resources/ui/src/components/MyData/Widgets/MyTasksWidget

내 태스크 위젯(MyTasksWidget). 열린 태스크와 인시던트 요약, 행 선택과 useBulkResolveTasks 일괄 승인·거절, 태스크 목록 경로를 맡는다.

## MyTaskRow.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx
- 이 파일이 씀 (10): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ MessageSquare01.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ topicRowStyles.ts; ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.constants.ts; ui:utils/ EntityNameUtils.ts, myTaskBuckets.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## MyTasksSelectionBar.tsx
- 이 파일을 씀 (1): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Widgets/MyTasksWidget/ useBulkResolveTasks.ts; ui:utils/ myTaskBuckets.ts

## MyTasksWidget.constants.ts
- 이 파일을 씀 (3): ui:components/MyData/Widgets/MyTasksWidget/ MyTaskRow.tsx, MyTasksWidget.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ useMembersUserDetailHeader.tsx
- 이 파일이 씀 (7): ui-core:icons/ Alert.tsx, CheckCircle.tsx, ClipboardCheck.tsx, Key01.tsx; ui-core:icons-static/ types.ts; ui:components/MyData/Widgets/Common/TopicWidget/ topicRowStyles.ts; ui:utils/ myTaskBuckets.ts

## MyTasksWidget.tsx
- 이 파일을 씀 (1): ui:utils/ CustomizeMyDataPageWidgetUtils.tsx
- 이 파일이 씀 (14): ui:components/MyData/Widgets/Common/TopicWidget/ TopicCard.tsx, TopicFilterChips.tsx, topicRowStyles.ts, topics.types.ts; ui:components/MyData/Widgets/MyTasksWidget/ MyTaskRow.tsx, MyTasksSelectionBar.tsx, MyTasksWidget.constants.ts, useBulkResolveTasks.ts, useMyTasksHeadline.ts, useMyTasksPath.ts; ui:components/discovery/personal-space/InboxPage/ taskTitle.utils.ts; ui:hooks/ useMyTasks.ts; ui:interface/ customization.interface.ts; ui:utils/ myTaskBuckets.ts

## useBulkResolveTasks.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksSelectionBar.tsx, MyTasksWidget.tsx
- 이 파일이 씀 (5): ui:components/discovery/personal-space/ inbox.constants.ts; ui:components/discovery/personal-space/InboxPage/ taskResolve.utils.ts; ui:hooks/ useMyTasks.ts; ui:rest/ tasksAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useMyTasksHeadline.ts
- 이 파일을 씀 (1): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx
- 이 파일이 씀 (1): ui:components/MyData/Widgets/Common/TopicWidget/ topics.types.ts

## useMyTasksPath.ts
- 이 파일을 씀 (2): ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.tsx; ui:pages/governance/ai-registry/ RegistryTopBar.tsx
- 이 파일이 씀 (7): ui:components/Settings/Users/ Users.interface.ts; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ RouterUtils.ts, SettingsModalLinkUtils.ts, TaskNavigationUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json
