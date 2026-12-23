# 영역: ui-hooks

UI 에서 공용으로 쓰는 React 훅 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:hooks
앱 전역 React 훅과 zustand 스토어. useApplicationStore, useAppMode(앱 모드), useDomainStore, useLineageStore, useFqn, usePollingEffect, 로그 조회, 워크플로 훅 등.
- 이 영역의 파일 50개 (폴더 전체 53개): useAppMode.ts, useAppRoutesRegistry.ts, useApplicationStore.ts, useArticleDraftStore.ts, useAutosizeTextArea.ts, useCanvasEdgeRenderer.ts, useCanvasMouseEvents.ts, useChangeSummary.ts, useClipBoard.ts, useCustomPages.ts, useDomainStore.ts, useDownloadProgressStore.ts, useEditableSection.ts, useElementInView.ts, useEntityFields.ts, useEntityLogs.ts, useEntityRules.ts, useExploreCache.ts, useFieldFocusManagement.ts, useFqn.ts, useFqnDeepLink.ts, useGridEditController.ts, useGridLayoutDirection.ts, useImage.ts, useIngestionLogSource.ts, useLineageEdgeColors.ts, useLineageStore.ts, useLogsModal.tsx, useMapBasedNodesEdges.ts, useMarketplaceRecentSearches.ts, useMarketplaceStore.ts, usePaginatedLiveLog.ts, usePollingEffect.ts, usePubSub.ts, useResolvedAppMode.ts, useRovingFocus.ts, useScheduleDescriptionTexts.ts, useScrollToElement.ts, useSearchStore.ts, useSidebarItems.ts, useTableFilters.ts, useTreeTagFilter.ts, useWelcomeStore.ts, useWorkflowActions.ts, useWorkflowEdgeManagement.ts, useWorkflowHistory.ts, useWorkflowLogic.ts, useWorkflowMode.ts, useWorkflowNavigationBlock.ts, useWorkflowState.ts
- 이어진 모듈: ui:utils, ui:components/Entity/EntityLineage, ui:components/AppRouter, ui:constants

## ui:hooks/AbortController
컴포넌트 언마운트 시 진행 중인 API 요청을 취소하는 AbortController 를 제공하는 useAbortController 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/TestConnection

## ui:hooks/LocationSearch
URL 의 쿼리 문자열(location.search)을 파싱해 돌려주는 useLocationSearch 훅.
- 파일 1개
- 이어진 모듈: ui:hooks, ui:hooks/useCustomLocation, ui:pages/DatabaseDetailsPage, ui:pages/KnowledgeCenterFilterPage

## ui:hooks/currentUserStore
현재 사용자의 UI 설정을 저장하는 useCurrentUserPreferences 스토어. 최근 검색, 부팅 시 앱 모드 등을 로컬과 백엔드에 동기화한다(hydrateBackendSyncedPreferences).
- 파일 1개
- 이어진 모듈: ui:hooks, ui:utils, ui:components/common/Table, ui:components/Auth/AuthProviders

## ui:hooks/paging
목록 화면의 페이지네이션 상태(페이지 번호, 크기, 커서, 총 개수)를 관리하는 usePaging 훅.
- 파일 1개
- 이어진 모듈: ui:components/TestLibrary/TestDefinitionList, ui:components/DataQuality/TestCases, ui:components/DataQuality/TestSuite/TestSuiteList, ui:components/Database/Profiler/TableProfiler

## ui:hooks/popover
엔티티 소유자 팝오버에 필요한 데이터를 react-query 로 불러오는 useEntityPopoverData 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/PopOverCard, schema:entity/teams, ui:enums, ui:rest

## ui:hooks/useCustomLocation
react-router 의 location 을 감싸 현재 경로와 쿼리 상태를 돌려주는 useCustomLocation 훅.
- 파일 1개
- 이어진 모듈: ui:components/Database/TableQueries, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:components/AppContainer, ui:components/AppRouter

## ui:hooks/user-profile
사용자 프로필(이미지, 이름 등) 정보를 조회하고 캐시하는 useUserProfile 훅.
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/ActivityFeed/TaskFeedCard, ui:enums, ui:utils
