# openmetadata-ui/src/main/resources/ui/src/components/Settings/Team/TeamDetails

팀 상세 화면 TeamDetailsV1. 팀 탭, TeamHierarchy 드래그 이동 계층 표, RolesAndPoliciesList 역할·정책 목록, getTabs 를 담당한다.

## RolesAndPoliciesList.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ MinusCircle.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ HelperTextUtil.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, TableColumn.util.tsx
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TeamDetailsV1.constants.ts
- 이 파일을 씀 (2): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.component.tsx

## TeamDetailsV1.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (3): ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ common.enum.ts, entity.enum.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ team.json

## TeamDetailsV1.tsx
- 이 파일을 씀 (1): ui:pages/TeamsPage/ TeamsPage.tsx
- 이 파일이 씀 (70): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Download01.tsx, LockUnlocked01.tsx, Plus.tsx, Restore.tsx, Teams.tsx, Upload01.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Team/TeamDetails/ RolesAndPoliciesList.tsx, TeamDetailsV1.constants.ts, TeamDetailsV1.interface.ts, TeamDetailsV1.utils.tsx, TeamHierarchy.tsx, team.interface.ts; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsHeadingLabel.component.tsx, TeamsInfo.component.tsx; ui:components/Settings/Team/TeamDetails/UserTab/ UserTab.component.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx, NoDataPlaceholder.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx, ManageMenu.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx, TitleBreadcrumb.interface.ts; ui:constants/ Export.constants.ts, GlobalSettings.constants.ts, Learning.constants.ts, constants.ts, docs.constants.ts; ui:enums/ Assets.enum.ts, common.enum.ts, entity.enum.ts, search.enum.ts, user.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/RolesPage/AddAttributeModal/ AddAttributeModal.tsx; ui:pages/TeamsPage/ImportTeamsPage/ ImportTeamsPage.interface.ts; ui:rest/ searchAPI.ts, teamsAPI.ts; ui:utils/ EntityNameUtils.ts, ExtensionPointTypes.ts, GlobalSettingsUtils.tsx, PermissionDerivation.ts, RouterUtils.ts, SearchPureUtils.ts, TeamUtils.ts, ToastUtils.ts; ui:utils/common/ layout.utils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:entity/teams/ team.json, user.json; schema:type/ entityReference.json

## TeamDetailsV1.utils.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (2): ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TeamHierarchy.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (20): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Reorder.tsx; ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamHierarchyNameCell.tsx; ui:components/common/EmptyPlaceholder/ NoSearchResultsPlaceholder.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:enums/ entity.enum.ts; ui:rest/ teamsAPI.ts; ui:utils/ EntityNameUtils.ts, TableColumn.util.tsx, TableUtils.tsx, TeamUtils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/teams/ team.json; schema:type/ include.json

## team.interface.ts
- 이 파일을 씀 (7): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx, TeamDetailsV1.utils.tsx, TeamHierarchy.tsx; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsHeadingLabel.component.tsx, TeamsInfo.component.tsx, TeamsSubscription.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamInfoWidgets.tsx
- 이 파일이 씀 (1): ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json
