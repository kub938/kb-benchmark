# openmetadata-ui/src/main/resources/ui/src/hooks/platform

플랫폼 설정용 훅. 페르소나 문서와 보기 모드(usePersonaDocument, usePersonaViewMode), 설정 출처, 시스템 공지 조회와 저장(useSystemAnnouncements), 위젯 패널 간 드래그 이동을 다룬다.

## useLeftPanelCrossDrop.ts
- 이 파일을 씀 (1): ui:components/Customization/CustomizeTabWidget/ CustomizeTabWidget.tsx
- 이 파일이 씀 (3): ui:constants/ CustomizeWidgets.constants.ts; ui:interface/ customization.interface.ts; ui:utils/CustomizePage/ GridLayoutDragUtils.ts

## usePersonaDocument.ts
- 이 파일을 씀 (2): ui:components/platform/persona/PersonaLandingRedirect/ PersonaLandingRedirect.tsx; ui:hooks/platform/ usePersonaViewMode.ts
- 이 파일이 씀 (2): ui:hooks/ useApplicationStore.ts; ui:rest/queries/ docStoreQuery.ts

## usePersonaViewMode.ts
- 이 파일을 씀 (5): ui:components/DataProduct/ DataProductListPage.tsx; ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LearningResourcesSettings.tsx; ui:pages/LearningResourcesPage/ LearningResourcesPage.tsx
- 이 파일이 씀 (3): ui:constants/platform/ personaAppLayout.constants.ts; ui:hooks/platform/ usePersonaDocument.ts; ui:utils/CustomizePage/ PersonaPage.utils.ts

## useSettingsSource.ts
- 이 파일을 씀 (8): ui:components/Settings/Applications/McpApplicationConfiguration/ useMcpConfiguration.ts; ui:components/SettingsSso/ useSecuritySettingsSource.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ useDeploymentManagedFields.ts; ui:pages/Configuration/EditUrlConfiguration/ EditUrlConfigurationPage.tsx; ui:pages/Configuration/UrlConfiguration/ UrlConfigurationPage.tsx; ui:pages/EditEmailConfigPage/ EditEmailConfigPage.component.tsx; ui:pages/EmailConfigSettingsPage/ EmailConfigSettingsPage.component.tsx; ui:pages/Settings/DefaultAppModePage/ DefaultAppModePage.tsx
- 이 파일이 씀 (1): ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:settings/ settings.json; schema:system/ settingsSourceResponse.json

## useSystemAnnouncements.ts
- 이 파일을 씀 (5): ui:components/platform/settings/announcements/AnnouncementsNotificationSection/ AnnouncementsNotificationSection.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx; ui:components/platform/settings/announcements/SystemAnnouncementFormLoader/ SystemAnnouncementFormLoader.tsx; ui:components/platform/settings/announcements/SystemAnnouncementsTable/ SystemAnnouncementsTable.tsx; ui:pages/platform/settings/SystemAnnouncementsPage/ SystemAnnouncementsPage.tsx
- 이 파일이 씀 (6): ui:constants/platform/ systemAnnouncements.constants.ts; ui:hooks/paging/ usePageSizeState.ts; ui:rest/ announcementsAPI.ts; ui:rest/queries/ criticalAnnouncementsQuery.ts; ui:utils/ ToastUtils.ts; ui:utils/platform/ systemAnnouncements.utils.ts
- 쓰는 스키마 (1): schema:entity/feed/ announcement.json
