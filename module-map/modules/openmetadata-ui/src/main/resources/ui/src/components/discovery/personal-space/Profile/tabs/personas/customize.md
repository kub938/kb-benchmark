# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/personas/customize

페르소나 UI 커스터마이즈 편집기. 랜딩 페이지, 마켓플레이스, 내비게이션, AI 사이드바, 앱 레이아웃, 엔티티 페이지를 편집하고 savePersonaDocument 로 저장한다.

## AiSidebarEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ DotsGrid.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ customizeEditor.types.ts, customizeEditor.utils.ts; ui:components/platform/ai-shell/ sharedAppModules.ts; ui:components/platform/ai-shell/Sidebar/ appModeSidebar.constants.ts, navConfig.ts; ui:pages/CustomizeAppModeSidebarPage/ CustomizeAppModeSidebarPage.utils.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:system/ui/ uiCustomization.json

## AppLayoutEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx
- 이 파일이 씀 (18): ui-core:/ index.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ customizeEditor.types.ts, customizeEditor.utils.ts; ui:constants/platform/ personaAppLayout.constants.ts; ui:utils/ ToastUtils.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (1): schema:type/ personaPreferences.json

## EntityCustomizeOverlay.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx
- 이 파일이 씀 (8): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage/ CustomiseGlossaryTermDetailPage.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ customizeEditor.types.ts, customizeEditor.utils.ts; ui:pages/CustomizablePage/ CustomizeStore.ts; ui:pages/CustomizeDetailsPage/ CustomizeDetailsPage.tsx; ui:utils/ ToastUtils.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (1): schema:system/ui/ page.json

## LandingPageEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx
- 이 파일이 씀 (6): ui:components/MyData/CustomizableComponents/CustomizeMyData/ CustomizeMyData.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ customizeEditor.types.ts, customizeEditor.utils.ts; ui:pages/CustomizablePage/ CustomizeStore.ts; ui:utils/ ToastUtils.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts
- 쓰는 스키마 (2): schema:system/ui/ page.json; schema:type/ personaPreferences.json

## MarketplaceEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx
- 이 파일이 씀 (14): ui-core:components/base/box/ box.tsx; ui-core:icons/ DotsGrid.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ customizeEditor.types.ts, customizeEditor.utils.ts; ui:components/governance/marketplace/MarketplaceOverviewHeader/ MarketplaceOverviewHeader.tsx; ui:constants/ CustomizeWidgets.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useGridLayoutDirection.ts; ui:interface/ customization.interface.ts; ui:pages/CustomizablePage/ CustomizeStore.ts; ui:utils/ ToastUtils.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts; ui:utils/DataMarketplace/ DataMarketplaceClassBase.ts, DataMarketplaceUtils.tsx
- 쓰는 스키마 (1): schema:system/ui/ page.json

## NavigationEditor.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ DotsGrid.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ NavigationEditor.utils.ts, customizeEditor.types.ts, customizeEditor.utils.ts; ui:utils/ SettingsNavigationPageUtils.tsx, ToastUtils.ts; ui:utils/CustomizaNavigation/ CustomizeNavigation.ts
- 쓰는 스키마 (1): schema:system/ui/ uiCustomization.json

## NavigationEditor.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ NavigationEditor.tsx
- 이 파일이 씀 (1): ui:utils/CustomizaNavigation/ CustomizeNavigation.ts

## PersonaCustomizeView.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/PersonaFullscreenPortal/ PersonaFullscreenPortal.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx
- 이 파일이 씀 (20): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ Personas.utils.ts; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ AiSidebarEditor.tsx, AppLayoutEditor.tsx, EntityCustomizeOverlay.tsx, LandingPageEditor.tsx, MarketplaceEditor.tsx, NavigationEditor.tsx, customizeEditor.types.ts; ui:enums/ Axios.enum.ts, entity.enum.ts; ui:pages/CustomizablePage/ CustomizeStore.ts; ui:rest/ DocStoreAPI.ts, PersonaAPI.ts; ui:rest/queries/ docStoreQuery.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/docStore/ document.json; schema:entity/teams/ persona.json; schema:system/ui/ page.json

## SubCategoryGrid.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaDetail.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:pages/CustomizeDetailsPage/ CustomizeDetailPage.interface.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/Persona/ PersonaUtils.ts

## customizeEditor.types.ts
- 이 파일을 씀 (8): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ AiSidebarEditor.tsx, AppLayoutEditor.tsx, EntityCustomizeOverlay.tsx, LandingPageEditor.tsx, MarketplaceEditor.tsx, NavigationEditor.tsx, PersonaCustomizeView.tsx
- 쓰는 스키마 (2): schema:entity/docStore/ document.json; schema:entity/teams/ persona.json

## customizeEditor.utils.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/personas/customize/ AiSidebarEditor.tsx, AppLayoutEditor.tsx, EntityCustomizeOverlay.tsx, LandingPageEditor.tsx, MarketplaceEditor.tsx, NavigationEditor.tsx
- 이 파일이 씀 (1): ui:rest/ DocStoreAPI.ts
- 쓰는 스키마 (1): schema:entity/docStore/ document.json
