# openmetadata-ui/src/main/resources/ui/src

메인 UI 앱의 진입점. App.tsx, AppRoot.tsx, index.tsx와 react-query 클라이언트 queryClient, 인증 silent 콜백 진입 파일이 있다.

## App.tsx
- 이 파일을 씀 (1): ui:/ AppRoot.tsx
- 이 파일이 씀 (3): ui:/ queryClient.ts; ui:components/AppRouter/ AppRouter.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx

## AppRoot.tsx
- 이 파일을 씀 (1): ui:/ index.tsx
- 이 파일이 씀 (11): ui-core:components/application/toast/ toast-provider.tsx; ui:/ App.tsx; ui:components/common/DocumentTitle/ DocumentTitleProvider.tsx; ui:components/common/ErrorBoundary/ ErrorBoundary.tsx; ui:hooks/ useApplicationConfig.ts, useApplicationStore.ts, useThemeCssVariables.ts; ui:utils/ HistoryUtils.ts, PlaywrightUtils.ts; ui:utils/i18next/ LocalUtil.tsx, i18nextUtil.ts

## index.tsx
- 이 파일이 씀 (11): ui-core:components/application/owner/ owner-renderer.ts; ui-core:locale/ index.ts; ui:/ AppRoot.tsx; ui:components/SettingsSso/SsoTestLogin/ ssoTestCallbackBootstrap.ts; ui:styles/ globalStyles.ts; ui:utils/ HistoryUtils.ts, SsoTestLoginPopup.ts, ownerRenderUtils.tsx, ownerUtils.ts; ui:utils/Auth/AuthCoordinator/ index.ts; ui:utils/i18next/ LocalUtil.tsx

## queryClient.ts
- 이 파일을 씀 (30): ui:/ App.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx, CreateMemoryModal.utils.ts; ui:components/ContextCenter/DocumentsView/ DocumentFolderView.component.tsx; ui:components/ContextCenter/ExtractedMemoriesCard/ ExtractedMemoriesCard.component.tsx; ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/KnowledgeCenter/KnowledgePageListComponent/ KnowledgePageListComponent.tsx; ui:components/KnowledgeCenter/KnowledgePagesHierarchy/ KnowledgePagesHierarchy.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/Lineage/Lineage/ Lineage.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/common/LineageSection/ LineageSection.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:components/platform/ai-shell/GlobalSearch/ useAssetSummaryStats.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/governance/glossary/ useGlossaryProposals.ts; ui:hooks/useEntityPermissions/ cacheInlinePermissions.utils.ts; ui:pages/ContextCenterPage/ContextCenterArchivePage/ ContextCenterArchivePage.tsx; ui:pages/ContextCenterPage/ContextCenterArticlesPage/ ContextCenterArticlesPage.tsx; ui:pages/ContextCenterPage/ContextCenterDashboardPage/ ContextCenterDashboardPage.tsx; ui:pages/ContextCenterPage/ContextCenterDocumentsPage/ ContextCenterDocumentsPage.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx; ui:rest/queries/ lineageQuery.ts; ui:utils/ ContextCenterPureUtils.ts, CoverImageUploadUtils.tsx
- 이 파일이 씀 (1): ui:utils/ APIUtils.ts

## silentCallbackEntry.ts
- 이 파일이 씀 (1): ui:utils/ OidcTokenStorage.ts
