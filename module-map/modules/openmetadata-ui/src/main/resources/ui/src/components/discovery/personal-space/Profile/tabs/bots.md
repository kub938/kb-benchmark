# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/bots

프로필 모달의 Bots 탭. 봇 목록, 추가 폼(BotAddForm), 상세, 토큰 발급과 만료 기간 선택(BotTokenSection)을 맡는다.

## BotAddForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx
- 이 파일이 씀 (18): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotToken.constants.ts, BotsPanel.types.ts; ui:constants/ regex.constants.ts; ui:hooks/ authHooks.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ botsAPI.ts, userAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/teams/ createUser.json; schema:entity/teams/ user.json

## BotDetailPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx
- 이 파일이 씀 (35): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, RefreshCcw01.tsx, Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotTokenSection.tsx, BotsPanel.types.ts; ui:constants/ HelperTextUtil.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts, useRoleSearch.ts, useSearchPicker.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ botsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, SettingsHistory.utils.ts, ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/ bot.json, type.json; schema:entity/teams/ role.json, user.json; schema:type/ include.json

## BotToken.constants.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/bots/ BotAddForm.tsx, BotTokenSection.tsx
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## BotTokenSection.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/bots/ BotDetailPanel.tsx
- 이 파일이 씀 (14): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotToken.constants.ts; ui:rest/ userAPI.ts; ui:utils/ BotsUtils.tsx, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## BotsListPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx
- 이 파일이 씀 (35): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CpuChip01.tsx, NoSearch.tsx, Plus.tsx, RefreshCcw01.tsx, Search.tsx, Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.types.ts; ui:constants/ constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:rest/ botsAPI.ts, searchAPI.ts; ui:utils/ APIUtils.ts, EntityNameUtils.ts, PaginationUtils.ts, StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:entity/ bot.json; schema:entity/teams/ user.json; schema:type/ include.json, paging.json

## BotsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (12): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Bot.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotAddForm.tsx, BotDetailPanel.tsx, BotsListPanel.tsx, BotsPanel.types.ts; ui:hoc/ LimitWrapper.tsx; ui:hooks/ useSettingsHash.ts; ui:utils/ SettingsHashUtils.ts, SettingsHistory.utils.ts

## BotsPanel.types.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/tabs/bots/ BotAddForm.tsx, BotDetailPanel.tsx, BotsListPanel.tsx, BotsPanel.tsx
