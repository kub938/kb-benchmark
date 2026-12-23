# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/components

프로필 편집 행 컴포넌트. 역할, 팀, 도메인, 페르소나, 비밀번호 변경, 액세스 토큰 행과 InlineEditCard, PasswordStrengthMeter, RemovableChip 을 둔다.

## AccessTokenPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ AccessTokenRow.tsx

## AccessTokenRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/components/ AccessTokenPanel.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui:rest/ axiosClient.ts, userAPI.ts; ui:utils/ BotsUtils.tsx, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:auth/ personalAccessToken.json; schema:entity/teams/ user.json

## ChangePasswordRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ password-input.tsx; ui:components/discovery/personal-space/Profile/components/ FieldRow.tsx, PasswordStrength.utils.ts, PasswordStrengthMeter.tsx; ui:rest/ auth-API.ts; ui:utils/ ToastUtils.ts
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
- 이 파일이 씀 (6): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipView.tsx, InlineEditCard.tsx; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## DomainsRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipView.tsx, InlineEditCard.tsx, RemovableChip.tsx; ui:hooks/ authHooks.ts; ui:rest/ domainAPI.ts; ui:utils/ EntityNameUtils.ts, StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/domains/ domain.json; schema:entity/teams/ user.json

## FieldRow.tsx
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx; ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx, InlineEditCard.tsx; ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx

## InlineEditCard.tsx
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx; ui:components/discovery/personal-space/Profile/components/ DefaultPersonaRow.tsx, DomainsRow.tsx, PersonaRow.tsx, RolesRow.tsx, TeamsRow.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ FieldRow.tsx; ui:utils/ ToastUtils.ts

## PasswordStrength.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx, PasswordStrengthMeter.tsx

## PasswordStrengthMeter.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/components/ ChangePasswordRow.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ PasswordStrength.utils.ts

## PersonaRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipView.tsx, InlineEditCard.tsx, RemovableChip.tsx; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts; ui:rest/ PersonaAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ persona.json, user.json

## RemovableChip.tsx
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/components/ DomainsRow.tsx, PersonaRow.tsx, RolesRow.tsx, TeamsRow.tsx
- 이 파일이 씀 (2): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx

## RolesRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipBadgeList.tsx, InlineEditCard.tsx, RemovableChip.tsx; ui:constants/ constants.ts; ui:hooks/ authHooks.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ role.json, user.json

## RowSkeleton.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (2): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx

## TeamsRow.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/permissions/ MembershipSection.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui:components/discovery/personal-space/Profile/components/ ChipBadgeList.tsx, InlineEditCard.tsx, RemovableChip.tsx; ui:hooks/ authHooks.ts; ui:rest/ teamsAPI.ts; ui:utils/ EntityNameUtils.ts, TeamUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ teamHierarchy.json, user.json
