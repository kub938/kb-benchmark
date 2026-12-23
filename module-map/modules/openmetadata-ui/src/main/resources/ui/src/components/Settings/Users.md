# openmetadata-ui/src/main/resources/ui/src/components/Settings/Users

사용자 프로필 화면. Users 컴포넌트가 UserPageTabs 탭으로 활동, 자산, 토큰을 보여 주고 ChangePasswordForm 이 비밀번호 변경을 받는다.

## ChangePasswordForm.tsx
- 이 파일을 씀 (1): ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx
- 이 파일이 씀 (5): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ password-input.tsx; ui:constants/ regex.constants.ts
- 쓰는 스키마 (1): schema:auth/ changePasswordRequest.json

## Users.component.tsx
- 이 파일을 씀 (1): ui:pages/UserPage/ UserPage.component.tsx
- 이 파일이 씀 (40): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx, AssetsTabs.interface.ts; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Users/ Users.interface.ts; ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx; ui:components/Settings/Users/UserProfilePersona/ UserProfilePersona.component.tsx; ui:components/Settings/Users/UsersProfile/UserPermissions/ UserPermissions.component.tsx; ui:components/Settings/Users/UsersProfile/UserProfileRoles/ UserProfileRoles.component.tsx; ui:components/Settings/Users/UsersProfile/UserProfileTeams/ UserProfileTeams.component.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:constants/ constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ Assets.enum.ts, entity.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts, useFqn.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ userAPI.ts; ui:utils/ ExtensionPointTypes.ts, PermissionsUtils.ts, RouterUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## Users.interface.ts
- 이 파일을 씀 (5): ui:components/MyData/RightSidebar/ FollowingWidget.tsx; ui:components/MyData/Widgets/MyTasksWidget/ useMyTasksPath.ts; ui:components/MyData/Widgets/YoursAndFollowedWidget/ YoursAndFollowedWidget.constants.ts; ui:components/Settings/Users/ Users.component.tsx; ui:utils/ SettingsModalLinkUtils.ts
- 쓰는 스키마 (2): schema:auth/ personalAccessToken.json; schema:entity/teams/ user.json
