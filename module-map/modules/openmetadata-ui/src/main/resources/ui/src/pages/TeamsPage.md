# openmetadata-ui/src/main/resources/ui/src/pages/TeamsPage

팀(Team) 관리 화면 TeamsPage 와 팀 생성 폼 AddTeamForm. 팀 계층, 사용자, 역할을 보여 주고 팀을 만든다(AddTeamFormType).

## AddTeamForm.interface.ts
- 이 파일을 씀 (1): ui:pages/TeamsPage/ AddTeamForm.tsx
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## AddTeamForm.tsx
- 이 파일을 씀 (1): ui:pages/TeamsPage/ TeamsPage.tsx
- 이 파일이 씀 (21): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Plus.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:constants/ Form.constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useDomainStore.ts; ui:pages/TeamsPage/ AddTeamForm.interface.ts; ui:rest/ teamsAPI.ts; ui:utils/ TeamUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TeamsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (20): ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ Auth.constants.ts; ui:enums/ entity.enum.ts, permissions.enum.ts, search.enum.ts; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/TeamsPage/ AddTeamForm.tsx; ui:rest/ searchAPI.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityReferenceUtils.ts, RouterUtils.ts, SearchPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:api/teams/ createTeam.json; schema:entity/data/ table.json; schema:entity/teams/ team.json; schema:type/ include.json
