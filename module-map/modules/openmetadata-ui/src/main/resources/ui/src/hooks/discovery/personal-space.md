# openmetadata-ui/src/main/resources/ui/src/hooks/discovery/personal-space

개인 공간 설정 훅. 커스텀 속성 인라인 편집, 사용자 프로필 조회와 패치(useUserProfile), SSO 폼 변경 여부, 미저장 이탈 방지(useUnsavedExitGuard)를 맡는다.

## useCustomPropertyEditor.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx, UserCustomPropertiesSection.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:hooks/ useEntityTypeCustomProperties.ts; ui:utils/ CustomProperty.utils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## useSsoFormDirty.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx

## useUnsavedChangesPrompt.ts
- 이 파일을 씀 (20): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAddPolicyForm.tsx, AccessControlAddRoleForm.tsx, AccessControlRuleFormPage.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppScheduleEdit.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotAddForm.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesAddPage.tsx, CustomPropertiesEditPage.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceGlossaryFormPage.tsx, GovernanceIntakeFormPage.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersImportForm.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaAddForm.tsx, PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx
- 이 파일이 씀 (1): ui:hooks/discovery/personal-space/ useUnsavedExitGuard.ts

## useUnsavedExitGuard.ts
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/ ProfilePage.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts
- 이 파일이 씀 (1): ui:hooks/ usePersonalSpaceStore.ts

## useUserCustomPropertyAccess.ts
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesList.tsx, UserCustomPropertiesSection.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ useMembersUserDetailAccess.ts
- 이 파일이 씀 (2): ui:enums/ permissions.enum.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## useUserProfile.ts
- 이 파일을 씀 (10): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx, ProfilePage.tsx; ui:components/discovery/personal-space/Profile/components/ DefaultPersonaRow.tsx, DomainsRow.tsx, PersonaRow.tsx, RolesRow.tsx, TeamsRow.tsx, UserDescriptionRow.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx; ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (6): ui:enums/ Axios.enum.ts, entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ userAPI.ts; ui:utils/ ToastUtils.ts, UsersPureUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ include.json

## useViewedUserFirstName.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx
- 이 파일이 씀 (2): ui:hooks/ useApplicationStore.ts; ui:utils/ UsersPureUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
