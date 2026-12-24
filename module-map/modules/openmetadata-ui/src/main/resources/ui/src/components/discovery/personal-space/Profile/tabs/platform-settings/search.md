# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/platform-settings/search

플랫폼 설정의 검색 설정. 전역 검색 설정, 엔티티별 랭킹과 필드 값 부스트 표, 용어 부스트, 하이브리드 가중치, 매칭 필드, 검색 미리보기를 편집한다.

## EntitySearchSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (22): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ Plus.tsx, RefreshCcw01.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostTable.tsx, MatchingFieldCard.tsx, RankingSection.tsx, SearchPreviewPanel.tsx, SearchSection.tsx, SearchSettings.utils.ts, TermBoostCard.tsx; ui:constants/ constants.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ metadataTypeAPI.ts, settingConfigAPI.ts; ui:utils/ SearchSettingsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:settings/ settings.json

## FieldValueBoostDialog.tsx
- 이 파일을 씀 (2): ui:components/SearchSettings/EntitySeachSettings/ EntitySearchSettings.tsx; ui:pages/SearchSettingsPage/ SearchSettingsPage.tsx
- 이 파일이 씀 (9): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/slider/ slider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ TermBoostCard.tsx
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## FieldValueBoostFields.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostForm.tsx
- 이 파일이 씀 (8): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/slider/ slider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSettings.utils.ts, TermBoostCard.tsx
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## FieldValueBoostForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (9): ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostFields.tsx, SearchSettings.utils.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:settings/ settings.json

## FieldValueBoostTable.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostTable.tsx

## FieldValueBoostTable.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, SearchSettingsView.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostTable.constants.ts, SearchSection.tsx
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## GlobalSearchSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSettingsView.tsx
- 이 파일이 씀 (5): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/toggle/ toggle.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ NumberSettingRow.tsx; ui:constants/ SearchSettings.constant.ts
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## HybridWeightsSection.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSettingsView.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/slider/ slider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSection.tsx, SearchSettings.utils.ts

## MatchingFieldCard.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/slider/ slider.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, ChevronUp.tsx, Trash01.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ TermBoostCard.tsx
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## NumberSettingRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ GlobalSearchSettings.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, Edit01.tsx, XClose.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx

## RankingSection.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSettings.utils.ts
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## SearchEntityCards.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSettingsView.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSection.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ authHooks.ts; ui:utils/ SearchSettingsUtils.ts; ui:utils/Assets/ AssetsUtils.tsx

## SearchPreviewPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Search.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSection.tsx; ui:constants/ SearchSettings.constant.ts; ui:hooks/paging/ usePageSizeState.ts; ui:rest/ searchAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## SearchSection.tsx
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostTable.tsx, HybridWeightsSection.tsx, SearchEntityCards.tsx, SearchPreviewPanel.tsx, SearchSettingsView.tsx
- 이 파일이 씀 (3): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx

## SearchSettings.utils.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostFields.tsx, FieldValueBoostForm.tsx, HybridWeightsSection.tsx, RankingSection.tsx, SearchSettingsView.tsx
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json

## SearchSettingsView.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (19): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Plus.tsx, RefreshCcw01.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostTable.tsx, GlobalSearchSettings.tsx, HybridWeightsSection.tsx, SearchEntityCards.tsx, SearchSection.tsx, SearchSettings.utils.ts, TermBoostCard.tsx; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ SearchSettingsClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:settings/ settings.json

## TermBoostCard.tsx
- 이 파일을 씀 (6): ui:components/SearchSettings/TermBoostList/ TermBoostList.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostDialog.tsx, FieldValueBoostFields.tsx, MatchingFieldCard.tsx, SearchSettingsView.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/slider/ slider.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:utils/ TagClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
