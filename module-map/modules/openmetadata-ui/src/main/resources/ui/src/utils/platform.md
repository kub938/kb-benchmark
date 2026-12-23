# openmetadata-ui/src/main/resources/ui/src/utils/platform

플랫폼 설정 유틸리티. 설정 출처의 배포 관리 필드 판별(settingsSource.utils), 학습 리소스 링크 열기(learning.utils), 시스템 공지 브레드크럼과 검색(systemAnnouncements.utils)을 제공한다.

## learning.utils.ts
- 이 파일을 씀 (4): ui:components/Learning/LearningDrawer/ LearningDrawer.component.tsx; ui:components/Learning/LearningResourceCard/ LearningResourceCard.component.tsx; ui:components/Learning/ResourcePlayer/ ResourcePlayerModal.component.tsx; ui:pages/LearningResourcesPage/hooks/ useLearningResourceActions.ts
- 이 파일이 씀 (1): ui:utils/ StringUtils.ts
- 쓰는 스키마 (1): schema:entity/learning/ learningResource.json

## settingsSource.utils.ts
- 이 파일을 씀 (11): ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx; ui:components/SettingsSso/ useSecuritySettingsSource.ts, useSsoConfiguration.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ EmailSettingsForm.tsx, useDeploymentManagedFields.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:pages/Configuration/EditUrlConfiguration/ EditUrlConfigurationPage.tsx; ui:pages/Configuration/UrlConfiguration/ UrlConfigurationPage.tsx; ui:pages/EditEmailConfigPage/ EditEmailConfigPage.component.tsx; ui:pages/EmailConfigSettingsPage/ EmailConfigSettingsPage.component.tsx; ui:pages/Settings/DefaultAppModePage/ DefaultAppModePage.tsx
- 쓰는 스키마 (1): schema:system/ settingsSourceResponse.json

## systemAnnouncements.utils.ts
- 이 파일을 씀 (3): ui:hooks/platform/ useSystemAnnouncements.ts; ui:pages/platform/settings/SystemAnnouncementFormPage/ SystemAnnouncementFormPage.tsx; ui:pages/platform/settings/SystemAnnouncementsPage/ SystemAnnouncementsPage.tsx
- 이 파일이 씀 (6): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:rest/ announcementsAPI.ts; ui:utils/ GlobalSettingsUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
