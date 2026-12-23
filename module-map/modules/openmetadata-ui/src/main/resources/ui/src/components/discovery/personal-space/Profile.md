# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile

프로필 설정 페이지. ProfilePage, ProfileSideNav, profileNavConfig 가 계정과 자격 증명 등 그룹별 내비게이션을 만들고 ProfileDetailsPanel, canUserChangePassword 가 상세를 그린다.

## ProfileContentHeader.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfilePage.tsx
- 이 파일이 씀 (4): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx

## ProfileDetailsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (17): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.utils.ts; ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx, DefaultPersonaRow.tsx, DomainsRow.tsx, InlineEditCard.tsx, PersonaRow.tsx, RowSkeleton.tsx, SettingsSection.tsx; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## ProfileDetailsPanel.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 쓰는 스키마 (1): schema:settings/ settings.json

## ProfilePage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/PersonalSpaceModal/ PersonalSpaceModal.tsx
- 이 파일이 씀 (18): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ Link01.tsx, User01.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/ ProfileContentHeader.tsx, ProfileSideNav.tsx, profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, usePersonalSpaceStore.ts, useSettingsHash.ts; ui:rest/ userAPI.ts; ui:utils/ ExtensionPointTypes.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ include.json

## ProfileSideNav.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfilePage.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx

## profileNavConfig.tsx
- 이 파일을 씀 (14): ui:components/discovery/personal-space/Profile/ ProfilePage.tsx, ProfileSideNav.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ Applications.types.ts, ApplicationsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx; ui:utils/ ExtensionPointTypes.ts
- 이 파일이 씀 (32): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:icons/ Bell01.tsx, GridView.tsx, Key01.tsx, PermissionDebugger.tsx, Persona.tsx, Policy.tsx, Settings01.tsx, Settings02.tsx, ShieldTick.tsx, SingleSignOn.tsx, Sliders02.tsx, User01.tsx, Users01.tsx; ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx; ui:components/discovery/personal-space/Profile/components/ AccessTokenPanel.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/ PermissionsTab.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/preferences/ PreferencesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx; ui:constants/ Profile.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
