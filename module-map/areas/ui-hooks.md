# 영역: ui-hooks

UI 에서 공용으로 쓰는 React 훅 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:hooks
화면 전반에서 쓰는 React 훅과 zustand 스토어 모음. useApplicationStore, useAppMode, useDomainStore, useDataEstate, useWorkflowStore, useLineageStore, useFqn 등이 있다.
- 이 영역의 파일 86개 (폴더 전체 89개): useAlertCapabilities.ts, useAlertSelection.ts, useAppMode.ts, useApplicationStore.ts, useApprovalEnforcedEntityTypesStore.ts, useArticleDraftStore.ts, useAutosizeTextArea.ts, useCanvasEdgeRenderer.ts, useCanvasMouseEvents.ts, useChangeSummary.ts, useClipBoard.ts, useCodeMirrorEditor.ts, useCuratedAssets.ts, useCursorPagedList.ts, useCustomPages.ts, useDataEstate.ts, useDataProducts.ts, useDataQualityDimensions.ts, useDataQualitySummary.ts, useDomainOverview.ts, useDomainStore.ts, useDownloadProgressStore.ts, useEditableSection.ts, useElementInView.ts, useEntityApprovalTask.ts, useEntityFields.ts, useEntityLogs.ts, useEntityRules.ts, useEntityTypeCustomProperties.ts, useExploreCache.ts, useFieldFocusManagement.ts, useFilePreviewContent.ts, useFirstLoginWelcome.ts, useFqn.ts, useFqnDeepLink.ts, useGridEditController.ts, useGridLayoutDirection.ts, useImage.assets.ts, useImage.ts, useIngestionLogSource.ts, useIsTextClamped.ts, useKpiProgress.ts, useLineageEdgeColors.ts, useLineageStore.ts, useLogStream.ts, useLogsModal.tsx, useMapBasedNodesEdges.ts, useMarketplaceRecentSearches.ts, useMarketplaceStore.ts, useMetricHierarchy.ts, useMetricLinkedAssets.ts, useMetricObservability.ts, useMyTasks.ts, useOwnedAndFollowed.ts, usePaginatedLiveLog.ts, usePersonaUsersField.tsx, usePersonalSpaceStore.ts, usePipelineStatus.ts, usePollingEffect.ts, usePubSub.ts, useQuickFilterLabels.ts, useRailPager.ts, useRovingFocus.ts, useScheduleDescriptionTexts.ts, useScrollToElement.ts, useSearchStore.ts, useSettingsHash.ts, useSidebarItems.ts, useSparqlQueryLibrary.ts, useStagedPickerValue.ts, useSwitchActiveDomain.ts, useTableFilters.ts, useThemeCssVariables.ts, useTotalDataAssets.ts, useTreeTagFilter.ts, useUnreadInboxActivity.ts, useVisitedTabs.ts, useWelcomeStore.ts, useWorkflowActions.ts, useWorkflowEdgeManagement.ts, useWorkflowHistory.ts, useWorkflowLogic.ts, useWorkflowMode.ts, useWorkflowNavigationBlock.ts, useWorkflowState.ts, useWorkflowStore.ts
- 이어진 모듈: ui:utils, ui:rest, ui:enums, ui:constants

## ui:hooks/AbortController
컴포넌트 언마운트 시 진행 중인 API 요청을 취소하는 AbortController 를 제공하는 useAbortController 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/TestConnection

## ui:hooks/LocationSearch
URL 의 쿼리 문자열(location.search)을 파싱해 돌려주는 useLocationSearch 훅.
- 파일 1개
- 이어진 모듈: ui:hooks, ui:hooks/useCustomLocation, ui:pages/DatabaseDetailsPage, ui:pages/KnowledgeCenterFilterPage

## ui:hooks/common
값이 delayMs 동안 바뀌지 않을 때만 갱신된 값을 돌려주는 useDebouncedValue 훅. 검색 입력 등에 쓰는 공통 디바운스 훅이다.
- 파일 1개
- 이어진 모듈: ui:components/Certification, ui:components/Glossary/hooks, ui:components/IncidentManager, ui:components/observability/IncidentManager/IncidentGroups

## ui:hooks/currentUserStore
현재 사용자의 UI 설정을 저장하는 useCurrentUserPreferences 스토어. 최근 검색, 부팅 시 앱 모드 등을 로컬과 백엔드에 동기화한다(hydrateBackendSyncedPreferences).
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useCurrentUserStore.ts); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui:components/AppModeSwitcher, ui:components/Auth/AuthProviders

## ui:hooks/insights
데이터 인사이트 차트 색을 테마에서 구해 주는 useDataInsightChartColors 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useDataInsightChartColors.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataInsight, ui:context/UntitledUIThemeProvider, ui:utils/common

## ui:hooks/lineage
리니지 화면용 타입(LineagePlatformView, LineageTimeRange)과 전체 화면 리니지를 페이지 콘텐츠 영역에 맞추는 useFullScreenBounds 훅.
- 파일 2개
- 이어진 모듈: ui:components/Lineage/Lineage, ui:components/Entity/EntityLineage, ui:components/Entity/EntityLineage/LineageLayers, ui:components/Entity/EntityLineage/LineageSearchSelect

## ui:hooks/observability/alerts
알림 상세 화면의 데이터와 권한을 다루는 useAlertDetailsData, useAlertDetailsPermissions 훅. 탭 렌더링과 분리돼 AI 페이지에서도 쓴다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:rest

## ui:hooks/observability/data-quality
데이터 품질 테스트 케이스의 임계값 설정을 프로파일러 설정과 맞춰 미리보기에 쓰는 useThresholdProfilerConfig 훅.
- 파일 1개
- 이어진 모듈: schema:entity/data, schema:tests, ui:components/DataQuality/AddDataQualityTest/components, ui:rest

## ui:hooks/paging
목록 화면의 페이지네이션 상태(페이지 번호, 크기, 커서, 총 개수)를 관리하는 usePaging 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(usePaging.ts); 이름은 그대로
- 이어진 모듈: ui:components/TestLibrary/TestDefinitionList, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/integration/ConnectionServiceDetailsPage, ui:components/DataQuality/TestCases

## ui:hooks/platform
플랫폼 설정용 훅. 페르소나 문서와 보기 모드(usePersonaDocument, usePersonaViewMode), 설정 출처, 시스템 공지 조회와 저장(useSystemAnnouncements), 위젯 패널 간 드래그 이동을 다룬다.
- 파일 5개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:constants/platform, ui:rest, ui:utils/CustomizePage

## ui:hooks/popover
엔티티 소유자 팝오버에 필요한 데이터를 react-query 로 불러오는 useEntityPopoverData 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/PopOverCard, schema:entity/teams, ui:enums, ui:rest

## ui:hooks/useCustomLocation
react-router 의 location 을 감싸 현재 경로와 쿼리 상태를 돌려주는 useCustomLocation 훅.
- 파일 1개
- 이어진 모듈: ui:components/Database/TableQueries, ui:components/observability/IncidentManager/IncidentGroups, ui:pages/IncidentManager/IncidentManagerDetailPage, ui:components/AppContainer

## ui:hooks/useEntityPermissions
엔티티 권한 조회 훅. useEntityPermissions 와 useBulkEntityPermissions 가 권한을 React Query 로 캐시하고 permissionQueryKeys 로 무효화한다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, ui:enums, ui:pages/APICollectionPage

## ui:hooks/user-profile
사용자 프로필(이미지, 이름 등) 정보를 조회하고 캐시하는 useUserProfile 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useUserProfile.ts); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/discovery/personal-space/InboxPage/components, ui:enums, ui:utils
