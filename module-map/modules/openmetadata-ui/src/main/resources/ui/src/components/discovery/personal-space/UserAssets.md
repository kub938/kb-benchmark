# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/UserAssets

사용자가 소유하거나 팔로우한 자산 보기 UserAssetsView. 통계 타일, 검색·유형 필터, 자산 카드 목록과 useUserAssetsList, useUserAssetStats 훅을 가진다.

## StatCard.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetStats.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ArrowUpRight.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssets.utils.ts

## UserAssetCard.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetCardList.tsx
- 이 파일이 씀 (12): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/application/owner/ owner.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssets.constants.ts; ui:interface/ search.interface.ts; ui:utils/ EntityNameUtils.ts, RichTextStringUtils.ts, SearchClassBase.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## UserAssetCardList.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetsView.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssetCard.tsx, UserAssets.constants.ts; ui:interface/ search.interface.ts

## UserAssetStats.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetsView.tsx
- 이 파일이 씀 (11): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:icons/ Alert.tsx, CodeSquare02.tsx, HeartRounded.tsx, Star04.tsx; ui:components/discovery/personal-space/UserAssets/ StatCard.tsx, useUserAssetStats.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:utils/ RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## UserAssets.constants.ts
- 이 파일을 씀 (5): ui:components/discovery/personal-space/UserAssets/ UserAssetCard.tsx, UserAssetCardList.tsx, UserAssetsEmpty.tsx, UserAssetsView.tsx, useUserAssetStats.ts
- 이 파일이 씀 (2): ui:components/discovery/personal-space/UserAssets/ UserAssets.utils.ts; ui:constants/ Assets.constants.ts

## UserAssets.utils.ts
- 이 파일을 씀 (8): ui:components/discovery/personal-space/MyData/ MyData.tsx; ui:components/discovery/personal-space/UserAssets/ StatCard.tsx, UserAssets.constants.ts, UserAssetsEmpty.tsx, UserAssetsView.tsx, useUserAssetCount.ts, useUserAssetStats.ts, useUserAssetsList.ts
- 이 파일이 씀 (2): ui:interface/ search.interface.ts; ui:utils/ SearchPureUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## UserAssetsEmpty.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetsView.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Database01.tsx, Eye.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssets.constants.ts, UserAssets.utils.ts; ui:constants/ constants.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ UsersPureUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## UserAssetsView.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/MyData/ MyData.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ UserDetailTabContent.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ FilterLines.tsx, Search.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx, EntitySummaryPanel.constants.ts; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssetCardList.tsx, UserAssetStats.tsx, UserAssets.constants.ts, UserAssets.utils.ts, UserAssetsEmpty.tsx, useUserAssetsList.ts; ui:hooks/common/ useDebouncedValue.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## useUserAssetCount.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ useMembersUserDetailHeader.tsx
- 이 파일이 씀 (3): ui:components/discovery/personal-space/UserAssets/ UserAssets.utils.ts; ui:enums/ search.enum.ts; ui:rest/ searchAPI.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## useUserAssetStats.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetStats.tsx
- 이 파일이 씀 (8): ui:components/discovery/personal-space/UserAssets/ UserAssets.constants.ts, UserAssets.utils.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ incidentManagerAPI.ts, searchAPI.ts; ui:utils/ SearchPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:tests/ testCaseResolutionStatus.json

## useUserAssetsList.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/UserAssets/ UserAssetsView.tsx
- 이 파일이 씀 (7): ui:components/SearchedData/ SearchedData.interface.ts; ui:components/discovery/personal-space/UserAssets/ UserAssets.utils.ts; ui:enums/ search.enum.ts; ui:interface/ search.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
