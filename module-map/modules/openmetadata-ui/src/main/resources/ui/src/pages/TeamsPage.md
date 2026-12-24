# openmetadata-ui/src/main/resources/ui/src/pages/TeamsPage

팀(Team) 관리 화면 TeamsPage 와 팀 생성 폼 AddTeamForm. 팀 계층, 사용자, 역할을 보여 주고 팀을 만든다(AddTeamFormType).

## AddTeamForm.interface.ts
- 이 파일을 씀 (1): ui:pages/TeamsPage/ AddTeamForm.tsx
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## AddTeamForm.tsx
- 이 파일을 씀 (1): ui:pages/TeamsPage/ TeamsPage.tsx
- 이 파일이 씀 (11): ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:constants/ Form.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useDomainStore.ts; ui:interface/ FormUtils.interface.ts; ui:pages/TeamsPage/ AddTeamForm.interface.ts; ui:rest/ teamsAPI.ts; ui:utils/ TeamUtils.ts, ToastUtils.ts, formUtils.tsx
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TeamsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (21): ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ Auth.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ common.enum.ts, entity.enum.ts, search.enum.ts; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:pages/TeamsPage/ AddTeamForm.tsx; ui:rest/ searchAPI.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityReferenceUtils.ts, PermissionsUtils.ts, RouterUtils.ts, SearchPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:api/teams/ createTeam.json; schema:entity/data/ table.json; schema:entity/teams/ team.json; schema:type/ include.json
