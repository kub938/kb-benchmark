# openmetadata-ui/src/main/resources/ui/src/components/Settings/Team/TeamDetails/UserTab

팀 상세의 사용자 탭. UserTab 컴포넌트가 팀 소속 사용자를 조회해 표로 보여 주고 사용자 추가와 제거를 처리한다.

## UserTab.component.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (37): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ Download01.tsx, MinusCircle.tsx, Plus.tsx, Upload01.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.constants.ts; ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.interface.ts; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx, NoDataPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/common/UserSelectableList/ UserSelectableList.component.tsx; ui:constants/ Export.constants.ts, GlobalSettings.constants.ts, constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/paging/ usePaging.ts; ui:pages/TeamsPage/ImportTeamsPage/ ImportTeamsPage.interface.ts; ui:rest/ searchAPI.ts, teamsAPI.ts, userAPI.ts; ui:utils/ APIUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts, PermissionDerivation.ts, RouterUtils.ts, Users.util.tsx
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/teams/ team.json, user.json; schema:type/ paging.json

## UserTab.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.component.tsx
- 이 파일이 씀 (1): ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (2): schema:entity/teams/ team.json; schema:type/ entityReference.json
