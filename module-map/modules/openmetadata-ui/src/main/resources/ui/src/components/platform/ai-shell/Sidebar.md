# openmetadata-ui/src/main/resources/ui/src/components/platform/ai-shell/Sidebar

AI 모드 사이드바. Sidebar, Rail, MainPanel, SubPanel 과 navConfig 가 메뉴를 구성하고 sidebarCustomization 이 페르소나별 메뉴 순서와 More 그룹을 적용한다.

## ContextCenterSubNavSections.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (18): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ File06.tsx, Link03.tsx, Plus.tsx; ui:constants/ char.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:interface/ knowledge-center.interface.ts; ui:rest/ knowledgeCenterAPI.ts, tagAPI.ts, userAPI.ts; ui:utils/ ContextCenterClassBase.ts, EntityNameUtils.ts, StringUtils.ts

## MainPanel.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (11): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ CollapsePanel.tsx; ui:components/platform/ai-shell/ appModeExtensions.ts; ui:components/platform/ai-shell/Sidebar/ MoreNavPopover.tsx, NavItem.tsx, SidebarBrand.tsx, SidebarSearchButton.tsx, UserProfileCard.tsx, navConfig.ts, sidebarCustomization.ts, useActiveNavKey.ts

## MoreNavPopover.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, Rail.tsx
- 이 파일이 씀 (6): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ DotsHorizontal.tsx; ui:components/platform/ai-shell/Sidebar/ NavItem.tsx, navConfig.ts, useActiveNavKey.ts

## NavItem.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, MoreNavPopover.tsx
- 이 파일이 씀 (1): ui:components/platform/ai-shell/ AppModule.types.ts

## Rail.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx, SubRail.tsx
- 이 파일이 씀 (14): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ ExpandPanel.tsx, Search.tsx; ui:components/platform/ai-shell/ AppModule.types.ts, appModeExtensions.ts; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, useGlobalSearchStore.ts; ui:components/platform/ai-shell/Sidebar/ MoreNavPopover.tsx, SidebarBrand.tsx, UserProfileCard.tsx, navConfig.ts, sidebarCustomization.ts, useActiveNavKey.ts

## Sidebar.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/ AppShell.tsx
- 이 파일이 씀 (15): ui:components/platform/ai-shell/ AppModule.types.ts, sharedAppModules.ts, useIntent.ts; ui:components/platform/ai-shell/Sidebar/ ContextCenterSubNavSections.tsx, MainPanel.tsx, Rail.tsx, SubPanel.tsx, SubRail.tsx, navConfig.ts, sidebarCustomization.ts, useContextCenterBadges.ts, useCustomizedMainNav.ts, useSidebarState.ts; ui:components/platform/ai-shell/state/ useActiveModule.ts; ui:context/PermissionProvider/ PermissionProvider.tsx

## SidebarBrand.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, Rail.tsx
- 이 파일이 씀 (5): ui:components/common/BrandImage/ BrandImage.tsx; ui:constants/ constants.ts; ui:context/UntitledUIThemeProvider/ theme-provider.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/BrandData/ BrandClassBase.ts

## SidebarSearchButton.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx
- 이 파일이 씀 (5): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Search.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts, useGlobalSearchStore.ts

## SubPanel.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ CollapsePanel.tsx; ui:components/platform/ai-shell/ useIntent.ts; ui:components/platform/ai-shell/Sidebar/ navConfig.ts; ui:context/PermissionProvider/ PermissionProvider.tsx

## SubRail.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (4): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ ExpandPanel.tsx; ui:components/platform/ai-shell/Sidebar/ Rail.tsx

## UserProfileCard.tsx
- 이 파일을 씀 (2): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, Rail.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui:components/AppModeSwitcher/ AppModeSwitcher.tsx; ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/discovery/personal-space/InboxIconButton/ InboxIconButton.tsx

## appModeSidebar.constants.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ AiSidebarEditor.tsx; ui:components/platform/ai-shell/Sidebar/ sidebarPreference.utils.ts, useCustomizedMainNav.ts, useSidebarState.ts; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.tsx; ui:utils/Persona/ PersonaUtils.ts

## navConfig.ts
- 이 파일을 씀 (10): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ AiSidebarEditor.tsx; ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, MoreNavPopover.tsx, Rail.tsx, Sidebar.tsx, SubPanel.tsx, sidebarCustomization.ts, useCustomizedMainNav.ts; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.tsx, CustomizeAppModeSidebarPage.utils.ts
- 이 파일이 씀 (1): ui:components/platform/ai-shell/ AppModule.types.ts

## sidebarCustomization.ts
- 이 파일을 씀 (5): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, Rail.tsx, Sidebar.tsx, useCustomizedMainNav.ts; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.utils.ts
- 이 파일이 씀 (1): ui:components/platform/ai-shell/Sidebar/ navConfig.ts
- 쓰는 스키마 (1): schema:system/ui/ uiCustomization.json

## sidebarPreference.utils.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ useSidebarState.ts
- 이 파일이 씀 (1): ui:components/platform/ai-shell/Sidebar/ appModeSidebar.constants.ts

## useActiveNavKey.ts
- 이 파일을 씀 (3): ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, MoreNavPopover.tsx, Rail.tsx
- 이 파일이 씀 (2): ui:components/platform/ai-shell/ sharedAppModules.ts; ui:components/platform/ai-shell/state/ useActiveModule.ts

## useContextCenterBadges.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (5): ui:constants/ ContextCenter.constants.ts; ui:rest/ assetAPI.ts, contextMemoryAPI.ts, knowledgeCenterAPI.ts; ui:utils/ ContextCenterQueryKeys.ts
- 쓰는 스키마 (1): schema:type/ include.json

## useCustomizedMainNav.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (9): ui:components/platform/ai-shell/Sidebar/ appModeSidebar.constants.ts, navConfig.ts, sidebarCustomization.ts; ui:constants/ char.constants.ts; ui:enums/ Axios.enum.ts, entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ DocStoreAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:system/ui/ uiCustomization.json

## useSidebarState.ts
- 이 파일을 씀 (1): ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx
- 이 파일이 씀 (2): ui:components/platform/ai-shell/Sidebar/ appModeSidebar.constants.ts, sidebarPreference.utils.ts
