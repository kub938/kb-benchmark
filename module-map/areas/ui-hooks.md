# 영역: ui-hooks

UI 에서 공용으로 쓰는 React 훅 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:hooks
UI 공용 훅 모음. 권한·인증, 앱 모드(useAppMode), FQN, 리니지 저장소, 탐색 캐시, 도메인 저장소, 워크플로 상태, 커스텀 속성, 도메인·데이터 제품 개요, 데이터 품질 요약 훅을 담는다.
- 이 영역의 파일 96개 (폴더 전체 99개): useAlertCapabilities.ts, useAlertSelection.ts, useAppMode.ts, useApplicationStore.ts, useApprovalEnforcedEntityTypesStore.ts, useArticleDraftStore.ts, useAutosizeTextArea.ts, useCanvasEdgeRenderer.ts, useCanvasMouseEvents.ts, useChangeSummary.ts, useClipBoard.ts, useCloseOnNavigation.ts, useCodeMirrorEditor.ts, useCommentFormatBar.ts, useCuratedAssets.ts, useCursorPagedList.ts, useCustomPages.ts, useDataEstate.ts, useDataProducts.ts, useDataQualityDimensions.ts, useDataQualitySummary.ts, useDomainOverview.ts, useDomainStore.ts, useDownloadProgressStore.ts, useEditableSection.ts, useElementInView.ts, useEntityApprovalTask.ts, useEntityFeedLink.ts, useEntityFields.ts, useEntityLogs.ts, useEntityRules.ts, useEntityTypeCustomProperties.ts, useExploreCache.ts, useFieldFocusManagement.ts, useFilePreviewContent.ts, useFirstLineEnd.ts, useFirstLoginWelcome.ts, useFormFieldDocs.ts, useFqn.ts, useFqnDeepLink.ts, useGridEditController.ts, useGridLayoutDirection.ts, useImage.assets.ts, useImage.ts, useIngestionLogSource.ts, useIsTextClamped.ts, useKpiProgress.ts, useLineageEdgeColors.ts, useLineageStore.ts, useLogStream.ts, useLogsModal.tsx, useMapBasedNodesEdges.ts, useMarketplaceRecentSearches.ts, useMarketplaceStore.ts, useMetricHierarchy.ts, useMetricLinkedAssets.ts, useMetricObservability.ts, useMyTasks.ts, useOwnedAndFollowed.ts, usePageScrollPane.ts, usePaginatedLiveLog.ts, usePersonaUsersField.tsx, usePersonalSpaceStore.ts, usePipelineStatus.ts, usePollingEffect.ts, useProductTourStore.ts, usePubSub.ts, useQuickFilterLabels.ts, useRailPager.ts, useRovingFocus.ts, useScheduleDescriptionTexts.ts, useScrollToElement.ts, useSearchStore.ts, useSeedFirstFieldDoc.ts, useSettingsHash.ts, useSettingsLinkInterceptor.ts, useSidebarItems.ts, useSparqlQueryLibrary.ts, useStagedPickerValue.ts, useSwitchActiveDomain.ts, useSyncedListData.ts, useTableFilters.ts, useThemeCssVariables.ts, useTotalDataAssets.ts, useTreeTagFilter.ts, useUnreadInboxActivity.ts, useVisitedTabs.ts, useWelcomeStore.ts, useWorkflowActions.ts, useWorkflowEdgeManagement.ts, useWorkflowHistory.ts, useWorkflowLogic.ts, useWorkflowMode.ts, useWorkflowNavigationBlock.ts, useWorkflowState.ts, useWorkflowStore.ts
- 이어진 모듈: ui:utils, ui:rest, ui:enums, ui:constants

## ui:hooks/AbortController
컴포넌트 언마운트 시 진행 중인 API 요청을 취소하는 AbortController 를 제공하는 useAbortController 훅.
- 파일 1개
- 이어진 모듈: ui:components/common/TestConnection

## ui:hooks/LocationSearch
URL 의 쿼리 문자열(location.search)을 파싱해 돌려주는 useLocationSearch 훅.
- 파일 1개
- 이어진 모듈: ui:components/observability/IncidentManager, ui:hooks, ui:hooks/useCustomLocation, ui:pages/DatabaseDetailsPage

## ui:hooks/common
여러 화면에서 쓰는 범용 훅. useDebouncedValue 는 값이 멈춘 뒤에 반영하고, useReportDirty 는 편집 초안이 원본과 다른지 알려 준다.
- 파일 2개
- 이어진 모듈: ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers, ui:components/Certification, ui:components/DataAssets/EntityHeaderProperties, ui:components/Glossary/hooks

## ui:hooks/currentUserStore
현재 사용자의 UI 설정을 저장하는 useCurrentUserPreferences 스토어. 최근 검색, 부팅 시 앱 모드 등을 로컬과 백엔드에 동기화한다(hydrateBackendSyncedPreferences).
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useCurrentUserStore.ts); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui:components/AppModeSwitcher, ui:components/Auth/AuthProviders

## ui:hooks/governance/dataContract
엔티티의 데이터 계약을 조회하는 훅. useEntityDataContract 가 계약과 실행 상태를 폴링하고 권한이 없는 경우(isContractForbidden)를 구분한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, schema:type, ui:components/DataAssets/AssetHealthWidget, ui:components/DataAssets/DataAssetsHeader

## ui:hooks/governance/domain
도메인과 데이터 제품의 색상·아이콘 스타일을 id 별로 불러오는 useDomainStyles.
- 파일 1개
- 이어진 모듈: schema:api/domains, schema:type, ui:components/DataProducts/DataProductsContainer, ui:components/common/DataProductsSection

## ui:hooks/governance/glossary
용어집 용어 제안(proposal) 검토용 훅. useGlossaryProposal 과 useDecideProposal 이 제안을 조회하고 결정하며 useTermDerivations 로 파생 관계를 가져온다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useGlossaryProposals.ts); 이름은 그대로
- 이어진 모듈: ui:rest, ui:utils/GlossaryReview, schema:entity/context, schema:entity/data

## ui:hooks/governance/ontology
온톨로지 편집 화면의 임시 저장 초안을 보호하는 훅 모음. useOntologyDraftGuard, useOntologyDirtyForm, useOntologyDraftLock 이 변경 여부와 잠금을 다룬다.
- 파일 1개
- 이어진 모듈: ui:components/OntologyExplorer, ui:context/OntologyDraft

## ui:hooks/insights
데이터 인사이트 차트 색을 테마에서 구해 주는 useDataInsightChartColors 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useDataInsightChartColors.ts); 이름은 그대로
- 이어진 모듈: ui:components/DataInsight, ui:context/UntitledUIThemeProvider, ui:utils/common

## ui:hooks/lineage
리니지 화면용 훅과 타입. useFullScreenBounds 는 전체 화면 리니지를 페이지 콘텐츠 영역에 맞추고, useUncontrolledNodeDrag 는 드래그 중 노드 위치를 React Flow 에 맡긴다.
- 파일 3개
- 이어진 모듈: ui:components/Entity/EntityLineage, ui:components/Lineage/Lineage, ui:components/Entity/EntityLineage/LineageLayers, ui:components/Entity/EntityLineage/LineageSearchSelect

## ui:hooks/observability/alerts
옵저버빌리티 알림 상세와 폼에 쓰는 훅. useAlertDetailsData, useAlertDetailsPermissions, useAlertFormData, useAlertResources, useObservabilityAlertTemplates 가 상태·권한·템플릿·저장을 맡는다.
- 파일 5개
- 이어진 모듈: ui:utils, ui:constants, ui:rest, ui:hooks

## ui:hooks/observability/data-quality
데이터 품질 화면용 훅. useTabSearchMemory 는 탭별 마지막 URL 검색값을 기억해 복원하고, useThresholdProfilerConfig 는 임계값 미리보기가 샘플 기준인지 알려 준다.
- 파일 2개
- 이어진 모듈: schema:entity/data, schema:tests, ui:components/DataQuality/AddDataQualityTest/components, ui:components/observability/DataQuality

## ui:hooks/paging
목록 페이징 훅 모음. usePaging 이 페이지 크기와 URL 을 관리하고, useSavedPageSize, usePageSizeState, usePageForSize, useCursorPageJump 가 크기 저장과 커서 목록의 페이지 이동을 맡는다.
- 파일 5개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/members, ui:components/integration/ConnectionServiceDetailsPage, ui:components/TestLibrary/TestDefinitionList, ui:constants

## ui:hooks/platform
플랫폼 설정용 훅. 페르소나 문서와 보기 모드(usePersonaDocument, usePersonaViewMode), 설정 출처, 시스템 공지 조회와 저장(useSystemAnnouncements), 위젯 패널 간 드래그 이동을 다룬다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(useLeftPanelCrossDrop.ts, useSystemAnnouncements.ts); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/platform-settings, ui:constants/platform, ui:rest, ui:rest/queries

## ui:hooks/popover
팝오버용 훅. useAnchoredConfirm 은 버튼에 붙는 삭제 확인 팝오버 상태를, useEntityPopoverData 는 소유자 팝오버 데이터를 react-query 로 가져온다.
- 파일 2개
- 이어진 모듈: ui:components/common/PopOverCard, schema:entity/teams, ui:components/discovery/personal-space/Profile/tabs/governance, ui:enums

## ui:hooks/useCustomLocation
react-router 의 location 을 감싸 현재 경로와 쿼리 상태를 돌려주는 useCustomLocation 훅.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useCustomLocation.ts); 이름은 그대로
- 이어진 모듈: ui:components/Database/TableQueries, ui:components/observability/IncidentManager/IncidentGroups, ui:pages/DataQuality, ui:pages/IncidentManager/IncidentManagerDetailPage

## ui:hooks/useEntityPermissions
엔티티 권한 조회 훅. useEntityPermissions 와 useBulkEntityPermissions 가 권한을 React Query 로 캐시하고 permissionQueryKeys 로 무효화한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(permissionQueryKeys.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, ui:enums, ui:components/discovery/personal-space/Profile/tabs/members

## ui:hooks/user-profile
사용자 프로필 훅. useUserProfile 이 사용자 정보를 가져오고, useUserLabel 은 displayName, 확인된 표시 이름, 로그인 이름 순으로 사용자 표시 라벨을 정한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/discovery/personal-space/InboxPage/components, ui:enums
