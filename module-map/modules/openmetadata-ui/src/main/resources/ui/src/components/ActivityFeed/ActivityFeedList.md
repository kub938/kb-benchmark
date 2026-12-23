# openmetadata-ui/src/main/resources/ui/src/components/ActivityFeed/ActivityFeedList

활동 피드 목록. ActivityFeedListV1New 와 태스크 목록 TaskListV1 컴포넌트, 구분선용 FeedListSeparatorProp 타입이 있다.

## ActivityFeedList.interface.ts
- 이 파일을 씀 (1): ui:components/ActivityFeed/FeedListSeparator/ FeedListSeparator.tsx

## ActivityFeedListV1New.component.tsx
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/MyData/FeedWidget/ FeedWidget.component.tsx
- 이 파일이 씀 (5): ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/ActivityFeedPanel/ FeedPanelBodyV1New.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolderNew.tsx; ui:components/common/Loader/ Loader.tsx; ui:enums/ common.enum.ts
- 쓰는 스키마 (2): schema:entity/activity/ activityEvent.json; schema:entity/feed/ conversation.json

## TaskListV1.component.tsx
- 설명: 작업 카드 목록. isLoading 이면 Loader, taskList 가 비면 emptyPlaceholderText 안내, 아니면 TaskFeedCardFromTask 를 그린다. 선택된 작업이 없으면 첫 작업을 onTaskClick 으로 자동 선택한다. ActivityFeedTab 이 렌더한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (2): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseIncidentTab/ TestCaseIncidentTab.component.tsx
- 이 파일이 씀 (6): ui-core:components/foundations/ typography.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolderNew.tsx; ui:components/common/Loader/ Loader.tsx; ui:enums/ common.enum.ts; ui:rest/ tasksAPI.ts
