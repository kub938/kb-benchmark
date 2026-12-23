# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/components

개인 프로필 설정 페이지의 행 컴포넌트. 페르소나·팀·역할·도메인 행, 비밀번호 변경과 강도(PasswordStrength), 액세스 토큰, 미저장 변경 안내를 다룬다.

## AccessTokenPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ AccessTokenRow.tsx

## AccessTokenRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/components/ AccessTokenPanel.tsx
- 이 파일이 씀 (24): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Eye.tsx, EyeOff.tsx, Key01.tsx, Plus.tsx, RefreshCcw02.tsx, Trash01.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:context/LimitsProvider/ useLimitsStore.ts; ui:rest/ axiosClient.ts, userAPI.ts; ui:utils/ BotsUtils.tsx, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:auth/ personalAccessToken.json; schema:entity/teams/ user.json

## ChangePasswordRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ password-input.tsx; ui:components/discovery/personal-space/Profile/components/ FieldRow.tsx, PasswordStrength.utils.ts, PasswordStrengthMeter.tsx, UnsavedChangesPrompt.tsx; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ auth-API.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:auth/ changePasswordRequest.json

## ChipBadgeList.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/components/ RolesRow.tsx, TeamsRow.tsx; ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## ChipView.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/components/ DefaultPersonaRow.tsx, DomainsRow.tsx, PersonaRow.tsx
- 이 파일이 씀 (3): ui-core:components/base/tags/ tags.tsx; ui-core:components/foundations/ typography.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## DefaultPersonaRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipView.tsx, InlineEditCard.tsx; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## DomainsRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (6): ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/discovery/personal-space/Profile/components/ ChipView.tsx, InlineEditCard.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts; ui:hooks/ authHooks.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ user.json

## FieldRow.tsx
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx, InlineEditCard.tsx, SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx

## InlineEditCard.tsx
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/components/ DefaultPersonaRow.tsx, DomainsRow.tsx, PersonaRow.tsx, PreferredNameRow.tsx, RolesRow.tsx, TeamsRow.tsx, UserDescriptionRow.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Lock01.tsx; ui:components/discovery/personal-space/Profile/components/ FieldRow.tsx; ui:utils/ ToastUtils.ts

## LandingIcon.constants.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlLanding.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceLanding.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersLanding.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationLanding.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaCustomizeGrid.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsLanding.tsx

## PasswordStrength.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx, PasswordStrengthMeter.tsx
- 이 파일이 씀 (1): ui:constants/ regex.constants.ts

## PasswordStrengthMeter.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ PasswordStrength.utils.ts

## PersonaRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipView.tsx, InlineEditCard.tsx; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts; ui:rest/ PersonaAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ persona.json, user.json

## PreferredNameRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (4): ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ InlineEditCard.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## RolesRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipBadgeList.tsx, InlineEditCard.tsx; ui:constants/ constants.ts; ui:hooks/ authHooks.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ role.json, user.json

## RowSkeleton.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## SettingsSection.tsx
- 이 파일을 씀 (14): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, BrandUrlSettings.tsx, EmailSettings.tsx, LineageSettings.tsx, LoginSettings.tsx, ProfilerSettings.tsx, TableSchemaSettings.tsx, ThemeSettings.tsx, TimeFormatSettings.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ GlobalSearchSettings.tsx, NumberSettingRow.tsx; ui:components/discovery/personal-space/Profile/tabs/preferences/ PreferencesPanel.tsx; ui:components/governance/glossary/ GlossarySettings.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ FieldRow.tsx

## TeamsRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipBadgeList.tsx, InlineEditCard.tsx; ui:hooks/ authHooks.ts; ui:hooks/discovery/personal-space/ useUserProfile.ts; ui:rest/ teamsAPI.ts; ui:utils/ EntityNameUtils.ts, TeamUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ teamHierarchy.json, user.json

## UnsavedChangesPrompt.tsx
- 이 파일을 씀 (20): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAddPolicyForm.tsx, AccessControlAddRoleForm.tsx, AccessControlRuleFormPage.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppScheduleEdit.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotAddForm.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesAddPage.tsx, CustomPropertiesEditPage.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceGlossaryFormPage.tsx, GovernanceIntakeFormPage.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersImportForm.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertForm.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaAddForm.tsx, PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx; ui:components/platform/settings/announcements/SystemAnnouncementForm/ SystemAnnouncementForm.tsx
- 이 파일이 씀 (1): ui-core:components/application/confirm-popover/ confirm-popover.tsx

## UserDescriptionRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (5): ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/components/ InlineEditCard.tsx; ui:hooks/discovery/personal-space/ useUserProfile.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
