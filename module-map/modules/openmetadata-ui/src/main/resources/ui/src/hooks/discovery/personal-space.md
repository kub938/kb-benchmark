# openmetadata-ui/src/main/resources/ui/src/hooks/discovery/personal-space

개인 공간(프로필) 화면용 훅. useUserProfile 이 사용자를 불러와 패치하고, 사용자 커스텀 속성 편집(useCustomPropertyEditor)과 접근 권한, 이름 표시를 다룬다.

## useCustomPropertyEditor.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx, UserCustomPropertiesSection.tsx
- 이 파일이 씀 (4): ui:enums/ entity.enum.ts; ui:hooks/ useEntityTypeCustomProperties.ts; ui:utils/ CustomProperty.utils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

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
