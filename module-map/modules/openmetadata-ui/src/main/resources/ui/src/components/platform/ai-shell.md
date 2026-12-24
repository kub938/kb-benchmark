# openmetadata-ui/src/main/resources/ui/src/components/platform/ai-shell

AI 앱 모드의 바깥 틀. AppShell 이 사이드바, 배너, 라우트 콘텐츠, 오버레이를 배치하고 sharedAppModules 와 useIntent 가 모듈 목록과 인텐트를 다룬다.

## AppModule.types.ts
- 이 파일을 씀 (20): ui:components/ContextCenter/ContextCenterLayout/ ContextCenterLayout.tsx; ui:components/discovery/context-center/ contextCenter.module.tsx; ui:components/discovery/entity/ entity.module.tsx; ui:components/discovery/explore/ explore.module.tsx; ui:components/discovery/home/ home.module.tsx; ui:components/discovery/lineage/ lineage.module.tsx; ui:components/discovery/personal-space/ personalSpace.module.tsx; ui:components/governance/govern/ govern.module.tsx; ui:components/governance/marketplace/ marketplace.module.tsx; ui:components/integration/ connections.module.tsx; ui:components/observability/ObservabilityLayout/ ObservabilityLayout.tsx; ui:components/observability/ObservabilityModule/ observability.module.tsx; ui:components/platform/ai-shell/ sharedAppModules.ts; ui:components/platform/ai-shell/AppModeRoutes/ AppModeRoutes.utils.ts; ui:components/platform/ai-shell/Sidebar/ NavItem.tsx, Rail.tsx, Sidebar.tsx, navConfig.ts; ui:components/platform/ai-shell/state/ useActiveModule.ts; ui:utils/ LeftSidebarClassBase.ts
- 이 파일이 씀 (1): ui:interface/ app-module.interface.ts

## AppShell.tsx
- 이 파일을 씀 (1): ui:components/platform/ai-shell/AppModeRoutes/ AppModeRoutes.tsx
- 이 파일이 씀 (14): ui-core:components/application/app-navigation/base-components/ mobile-header.tsx; ui-core:components/application/page-layout/ page-layout.tsx; ui-core:hooks/ use-breakpoint.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/discovery/personal-space/PersonaFullscreenPortal/ PersonaFullscreenPortal.tsx; ui:components/discovery/personal-space/PersonalSpaceModal/ PersonalSpaceModal.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ Personas.utils.ts; ui:components/platform/ai-shell/ appModeExtensions.ts; ui:components/platform/ai-shell/AiModeIntroVideo/ AiModeIntroVideo.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchModal.tsx; ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx; ui:hooks/ useAppConfigurations.ts, useSettingsHash.ts, useSettingsModalHost.ts

## appModeExtensions.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:components/platform/ai-shell/ AppShell.tsx; ui:components/platform/ai-shell/AppModeRoutes/ AppModeRoutes.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchModal.tsx, GlobalSearchPanel.tsx; ui:components/platform/ai-shell/Sidebar/ MainPanel.tsx, Rail.tsx
- 이 파일이 씀 (4): ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.types.ts, GlobalSearch.utils.ts; ui:utils/ ExtensionPointTypes.ts

## sharedAppModules.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ AiSidebarEditor.tsx; ui:components/platform/ai-shell/AppModeRoutes/ AppModeRoutes.tsx; ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx, useActiveNavKey.ts; ui:components/platform/ai-shell/state/ useActiveModule.ts; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.tsx
- 이 파일이 씀 (3): ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/platform/ai-shell/ AppModule.types.ts; ui:utils/ LeftSidebarClassBase.ts

## useIntent.ts
- 이 파일을 씀 (4): ui:components/ContextCenter/ContextCenterLayout/ ContextCenterLayout.tsx; ui:components/observability/ObservabilityLayout/ ObservabilityLayout.tsx; ui:components/platform/ai-shell/Sidebar/ Sidebar.tsx, SubPanel.tsx
