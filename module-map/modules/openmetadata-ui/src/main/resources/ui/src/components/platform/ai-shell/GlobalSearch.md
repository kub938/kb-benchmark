# openmetadata-ui/src/main/resources/ui/src/components/platform/ai-shell/GlobalSearch

AI 모드 전역 검색 GlobalSearchModal. 입력, 탭·필터 바, 결과 목록, 자산 요약 패널과 useGlobalSearchResults, 최근 항목 훅을 둔다.

## AssetSummaryPanel.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (27): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/tag/ classification-tag.tsx, glossary-tag.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx, Clock.tsx, Database.tsx, ShieldTick.tsx, Tag01.tsx, XClose.tsx; ui:components/common/DomainTags/ DomainTags.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts, useAssetSummaryStats.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityIconUtils.tsx, EntityNameUtils.ts, EntityUtilClassBase.ts, RichTextStringUtils.ts, SearchClassBase.ts, TagsPureUtils.ts
- 쓰는 스키마 (2): schema:type/ entityReference.json, tagLabel.json

## GlobalSearch.constants.ts
- 이 파일을 씀 (15): ui:components/GlobalSearchBar/ GlobalSearchBar.tsx; ui:components/NavBar/ NavBar.tsx; ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx, GlobalSearch.utils.ts, GlobalSearchFilterBar.utils.ts, GlobalSearchFooter.tsx, GlobalSearchPanel.tsx, GlobalSearchResultRow.tsx, GlobalSearchTabBar.tsx, GlobalSearchTaskBar.tsx, useGlobalSearchItems.tsx, useGlobalSearchResults.tsx; ui:components/platform/ai-shell/Sidebar/ Rail.tsx, SidebarSearchButton.tsx; ui:pages/governance/ai-registry/ RegistryAssetSearch.tsx
- 이 파일이 씀 (9): ui-core:icons/ KeyboardArrowDown.tsx, KeyboardArrowUp.tsx, KeyboardCommand.tsx, KeyboardControl.tsx, KeyboardEnter.tsx, KeyboardEsc.tsx, KeyboardK.tsx, KeyboardTab.tsx; ui:enums/ AdvancedSearch.enum.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## GlobalSearch.types.ts
- 이 파일을 씀 (15): ui:components/platform/ai-shell/ appModeExtensions.ts; ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx, GlobalSearch.utils.ts, GlobalSearchFilterBar.tsx, GlobalSearchFilterBar.utils.ts, GlobalSearchFooter.tsx, GlobalSearchMoreTabs.tsx, GlobalSearchPanel.tsx, GlobalSearchResultList.tsx, GlobalSearchResultRow.tsx, GlobalSearchTabBar.tsx, useGlobalSearchItems.tsx, useGlobalSearchResults.tsx, useGlobalSearchStore.ts, useSourceRecents.ts
- 이 파일이 씀 (2): ui:interface/ quickFilter.interface.ts, search.interface.ts

## GlobalSearch.utils.ts
- 이 파일을 씀 (5): ui:components/platform/ai-shell/ appModeExtensions.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx, GlobalSearchResultList.tsx, GlobalSearchResultRow.tsx, useGlobalSearchResults.tsx
- 이 파일이 씀 (6): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts; ui:enums/ entity.enum.ts; ui:interface/ queryFilter.interface.ts; ui:utils/ ExplorePureUtils.ts; ui:utils/ExplorePage/ ExplorePageUtils.ts

## GlobalSearchCustomPropertyFilter.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchFilterBar.tsx
- 이 파일이 씀 (2): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.component.tsx; ui:components/discovery/explore/CustomPropertyQuickFilter/ CustomPropertyQuickFilter.tsx

## GlobalSearchFilterBar.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/divider/ divider.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/ ExploreQuickFilters.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts, GlobalSearchCustomPropertyFilter.tsx, GlobalSearchFilterBar.utils.ts; ui:interface/ quickFilter.interface.ts

## GlobalSearchFilterBar.utils.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchFilterBar.tsx
- 이 파일이 씀 (6): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:utils/ SearchClassBase.ts; ui:utils/Domain/ DomainClassBase.ts

## GlobalSearchFooter.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ ArrowRight.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts, GlobalSearchKeyHint.tsx

## GlobalSearchInput.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Search.tsx, Suggestions02.tsx, SuggestionsActive.tsx, XClose.tsx

## GlobalSearchKeyHint.tsx
- 이 파일을 씀 (3): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchFooter.tsx, GlobalSearchResultRow.tsx, GlobalSearchTabBar.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx

## GlobalSearchModal.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/ AppShell.tsx
- 이 파일이 씀 (4): ui-core:components/application/modals/ modal.tsx; ui:components/platform/ai-shell/ appModeExtensions.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx, useGlobalSearchStore.ts

## GlobalSearchMoreTabs.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchTabBar.tsx
- 이 파일이 씀 (8): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts

## GlobalSearchPanel.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchModal.tsx
- 이 파일이 씀 (28): ui-core:components/base/box/ box.tsx; ui-core:components/base/divider/ divider.tsx; ui:components/AppBar/ Suggestions.tsx; ui:components/Explore/ExploreSortDropdown/ ExploreSortDropdown.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:components/platform/ai-shell/ appModeExtensions.ts; ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx, GlobalSearch.constants.ts, GlobalSearch.types.ts, GlobalSearch.utils.ts, GlobalSearchFilterBar.tsx, GlobalSearchFooter.tsx, GlobalSearchInput.tsx, GlobalSearchResultList.tsx, GlobalSearchTabBar.tsx, GlobalSearchTaskBar.tsx, useGlobalSearchItems.tsx, useGlobalSearchNlq.ts, useGlobalSearchResults.tsx, useGlobalSearchStore.ts, useSourceRecents.ts; ui:constants/ explore.constants.ts; ui:enums/ common.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:interface/ quickFilter.interface.ts; ui:utils/ RecentActivityUtils.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## GlobalSearchResultList.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EmptyPlaceholder/ NoSearchResultsPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts, GlobalSearch.utils.ts, GlobalSearchResultRow.tsx

## GlobalSearchResultRow.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchResultList.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts, GlobalSearch.utils.ts, GlobalSearchKeyHint.tsx

## GlobalSearchTabBar.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (11): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowRight.tsx; ui:components/common/DomainFilterChip/ DomainFilterChip.component.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts, GlobalSearchKeyHint.tsx, GlobalSearchMoreTabs.tsx

## GlobalSearchTaskBar.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui:components/discovery/personal-space/InboxPage/ taskLabel.utils.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useAssetSummaryStats.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx
- 이 파일이 씀 (8): ui:/ queryClient.ts; ui:constants/ profiler.constant.ts; ui:enums/ entity.enum.ts; ui:interface/ search.interface.ts; ui:rest/ incidentManagerAPI.ts; ui:rest/queries/ lineageQuery.ts; ui:utils/ EntityLineageNodeUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## useGlobalSearchItems.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx, useSourceRecents.ts
- 이 파일이 씀 (10): ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ClockRewind.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts, useGlobalSearchResults.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityIconUtils.tsx, EntityLinkUtils.ts, RecentActivityUtils.ts, SearchClassBase.ts

## useGlobalSearchNlq.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (1): ui:hooks/ useNlqSearchToggle.ts

## useGlobalSearchResults.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx, useGlobalSearchItems.tsx
- 이 파일이 씀 (20): ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ClipboardCheck.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:components/discovery/personal-space/InboxPage/ taskLabel.utils.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, GlobalSearch.types.ts, GlobalSearch.utils.ts; ui:enums/ common.enum.ts, entity.enum.ts, search.enum.ts; ui:hooks/ useApplicationStore.ts; ui:interface/ search.interface.ts; ui:rest/ searchAPI.ts, tasksAPI.ts; ui:utils/ EntityIconUtils.tsx, EntityNameUtils.ts, Fqn.ts, SearchClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:entity/tasks/ task.json

## useGlobalSearchStore.ts
- 이 파일을 씀 (4): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchModal.tsx, GlobalSearchPanel.tsx; ui:components/platform/ai-shell/Sidebar/ Rail.tsx, SidebarSearchButton.tsx
- 이 파일이 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts

## useSourceRecents.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchPanel.tsx
- 이 파일이 씀 (2): ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts, useGlobalSearchItems.tsx
