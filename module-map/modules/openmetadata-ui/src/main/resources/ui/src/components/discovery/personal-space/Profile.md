# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile

개인 공간 프로필 페이지. ProfilePage 와 사이드 내비(profileNavConfig), OwnProfile 내 프로필, OtherUserProfile, ProfileDetailsPanel, 비밀번호 변경 가능 판별을 다룬다.

## OtherUserProfile.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileTabPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:icons/ User01.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, Members.utils.ts, MembersUserDetail.tsx, membersRoute.utils.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts

## OwnProfile.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileTabPanel.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx, profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ useMembersUserDetailHeader.tsx

## ProfileContentHeader.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfilePage.tsx
- 이 파일이 씀 (4): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx

## ProfileDetailsPanel.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/ OwnProfile.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ UserDetailTabContent.tsx
- 이 파일이 씀 (24): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.utils.ts; ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx, ChipBadgeList.tsx, DefaultPersonaRow.tsx, DomainsRow.tsx, PersonaRow.tsx, PreferredNameRow.tsx, RowSkeleton.tsx, SettingsSection.tsx, UserDescriptionRow.tsx; ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesSection.tsx; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, ExtensionPointTypes.ts, UsersPureUtils.ts, extensionPoints.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## ProfileDetailsPanel.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (1): ui:utils/ ExtensionPointTypes.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## ProfilePage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/PersonalSpaceModal/ PersonalSpaceModal.tsx
- 이 파일이 씀 (19): ui-core:components/base/box/ box.tsx; ui-core:icons/ Link01.tsx, User01.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/ ProfileContentHeader.tsx, ProfileSideNav.tsx, profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts, membersRoute.utils.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ useApplicationStore.ts, usePersonalSpaceStore.ts, useSettingsHash.ts; ui:hooks/discovery/personal-space/ useUnsavedExitGuard.ts, useUserProfile.ts; ui:utils/ ExtensionPointTypes.ts

## ProfileSideNav.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfilePage.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx

## ProfileTabPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (5): ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx, OwnProfile.tsx, profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ membersRoute.utils.ts; ui:hooks/ useSettingsHash.ts

## profileNavConfig.tsx
- 이 파일을 씀 (19): ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx, OwnProfile.tsx, ProfilePage.tsx, ProfileSideNav.tsx, ProfileTabPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ Applications.types.ts, ApplicationsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersPanel.tsx, useMembersUserDetailHeader.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx; ui:utils/ ExtensionPointTypes.ts
- 이 파일이 씀 (35): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:icons/ Bell01.tsx, Bot.tsx, Customize.tsx, GridView.tsx, Key01.tsx, PermissionDebugger.tsx, Persona.tsx, Policy.tsx, Settings01.tsx, ShieldTick.tsx, SingleSignOn.tsx, Sliders02.tsx, User01.tsx, Users01.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/discovery/personal-space/Profile/ ProfileTabPanel.tsx; ui:components/discovery/personal-space/Profile/components/ AccessTokenPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/ PermissionsTab.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts, MembersPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/preferences/ PreferencesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx; ui:constants/ Profile.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
