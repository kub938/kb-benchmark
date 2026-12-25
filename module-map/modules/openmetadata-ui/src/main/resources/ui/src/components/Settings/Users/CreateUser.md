# openmetadata-ui/src/main/resources/ui/src/components/Settings/Users/CreateUser

사용자 생성 폼. CreateUser 컴포넌트가 이메일, 팀, 역할, 봇 여부 등 CreateUserFormData 를 받아 제출한다.

## CreateUser.component.tsx
- 이 파일을 씀 (1): ui:pages/CreateUserPage/ CreateUserPage.component.tsx
- 이 파일이 씀 (36): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Plus.tsx, RefreshCw01.tsx; ui:components/Settings/Team/TeamsSelectable/ TeamsSelectable.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.interface.ts; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts; ui:constants/ constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts, user.enum.ts; ui:hooks/ useApplicationStore.ts, useDomainStore.ts, useRoleSearch.ts, useSearchPicker.ts; ui:rest/ PersonaAPI.ts, auth-API.ts; ui:utils/ AuthProvider.util.ts, BotsUtils.tsx, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:api/teams/ createUser.json; schema:entity/ type.json; schema:entity/teams/ role.json, user.json

## CreateUser.interface.ts
- 이 파일을 씀 (3): ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersCreateUserForm.tsx; ui:pages/CreateUserPage/ CreateUserPage.component.tsx
- 쓰는 스키마 (1): schema:api/teams/ createUser.json
