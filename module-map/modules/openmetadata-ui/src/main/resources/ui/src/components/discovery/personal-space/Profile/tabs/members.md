# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members

프로필 모달의 Members 탭. 사용자와 팀 목록, 팀 계층과 드래그 이동, 사용자 생성, 팀 추가, CSV 가져오기 결과, 온라인 사용자 패널을 맡는다.

## Members.constants.ts
- 이 파일을 씀 (5): ui:components/discovery/personal-space/Profile/tabs/members/ MembersImportForm.tsx, MembersImportResultTable.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersTeamInfoWidgets.tsx
- 이 파일이 씀 (5): ui-core:icons/ Clock.tsx, ShieldTick.tsx, User01.tsx, Users01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts

## Members.types.ts
- 이 파일을 씀 (14): ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.utils.ts, MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersImportForm.tsx, MembersImportResultTable.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersPanel.tsx, MembersTeamDetail.tsx, MembersTeamDetail.types.ts, MembersTeamDetail.utils.tsx, MembersUsersPanel.tsx, ProfileHashLink.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ profileHash.utils.ts
- 쓰는 스키마 (2): schema:entity/teams/ team.json; schema:type/ csvImportResult.json

## Members.utils.ts
- 이 파일을 씀 (9): ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/discovery/personal-space/Profile/ ProfilePage.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersCreateUserForm.tsx, MembersImportForm.tsx, MembersImportResultTable.tsx, MembersOnlineUsersPanel.tsx, MembersPanel.tsx, MembersTeamInfoWidgets.tsx, profileHash.utils.ts
- 이 파일이 씀 (9): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/select/ select.tsx; ui-core:icons/ Clock.tsx, ShieldTick.tsx, User01.tsx, Users01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:constants/ GlobalSettings.constants.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## MembersAddTeamForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (17): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:constants/ constants.ts, regex.constants.ts; ui:rest/ teamsAPI.ts; ui:utils/ APIUtils.ts, TeamUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/teams/ createTeam.json; schema:entity/ type.json

## MembersAssetsTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts; ui:enums/ Assets.enum.ts

## MembersCreateUserForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (37): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Copy01.tsx, Eye.tsx, EyeOff.tsx, RefreshCw01.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.interface.ts; ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, Members.utils.ts; ui:constants/ constants.ts, regex.constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts, user.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ PersonaAPI.ts, auth-API.ts, rolesAPIV1.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts, UsersPureUtils.ts
- 쓰는 스키마 (3): schema:api/teams/ createUser.json; schema:entity/ type.json; schema:settings/ settings.json

## MembersImportForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (27): ui-core:components/application/file-upload/ file-upload.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ AlertTriangle.tsx, Check.tsx, CheckCircle.tsx, ChevronRight.tsx, File06.tsx, RefreshCw01.tsx, XClose.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts, MembersImportResultTable.tsx; ui:constants/ BulkImport.constant.ts, constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:interface/entity/ csv.interface.ts; ui:rest/ csvAPI.ts, teamsAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## MembersImportResultTable.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersImportForm.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## MembersInlineEntityTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts

## MembersLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Users01.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts; ui:utils/ ExtensionPointTypes.ts, extensionPoints.ts

## MembersOnlineUsersPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (23): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts, MembersUserColumns.tsx, profileHash.utils.ts; ui:constants/ constants.ts; ui:enums/ pagination.enum.ts, search.enum.ts; ui:hooks/ useSettingsHash.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ searchAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, SearchPureUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## MembersPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (21): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ Lock01.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, Members.utils.ts, MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersImportForm.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersTeamDetail.tsx, MembersUsersPanel.tsx; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:utils/ ExtensionPointTypes.ts, PermissionsUtils.ts, extensionPoints.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## MembersTeamDescription.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts

## MembersTeamDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (52): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/select/ select.tsx; ui-core:icons/ Reorder.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts; ui:components/common/Table/ Table.interface.ts; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersAssetsTab.tsx, MembersInlineEntityTab.tsx, MembersTeamDescription.tsx, MembersTeamDetail.types.ts, MembersTeamDetail.utils.tsx, MembersTeamInfoWidgets.tsx, MembersTeamsTab.tsx, MembersUsersTab.tsx, profileHash.utils.ts, useMembersTeamHeader.tsx; ui:constants/ Export.constants.ts, char.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, pagination.enum.ts, search.enum.ts; ui:hooks/ useApplicationStore.ts, usePersonalSpaceStore.ts, useSettingsHash.ts; ui:hooks/paging/ usePaging.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ rolesAPIV1.ts, searchAPI.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, ExtensionPointTypes.ts, PermissionDerivation.ts, PermissionsUtils.ts, SearchPureUtils.ts, TableUtils.tsx, TeamUtils.ts, ToastUtils.ts, extensionPoints.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/teams/ team.json, user.json; schema:type/ include.json

## MembersTeamDetail.types.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/members/ MembersAssetsTab.tsx, MembersInlineEntityTab.tsx, MembersTeamDescription.tsx, MembersTeamDetail.tsx, MembersTeamDetail.utils.tsx, MembersTeamInfoWidgets.tsx, MembersTeamsTab.tsx, MembersUsersTab.tsx, useMembersTeamHeader.tsx
- 이 파일이 씀 (7): ui-core:components/base/select/ select.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts; ui:components/common/Table/ Table.interface.ts; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:utils/ SearchPureUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/teams/ team.json, user.json

## MembersTeamDetail.utils.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx, MembersTeamsTab.tsx
- 이 파일이 씀 (12): ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/Table/ Table.interface.ts; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersTeamDetail.types.ts, MembersUserColumns.tsx, profileHash.utils.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/teams/ team.json, user.json

## MembersTeamInfoWidgets.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (27): ui-core:/ index.ts; ui-core:components/application/owner/ owner.tsx; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, InfoCircle.tsx; ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:components/common/DomainSelect/ DomainSelect.tsx, DomainSelectTrigger.tsx; ui:components/common/DomainTags/ DomainTags.tsx; ui:components/common/PersonaSelect/ PersonaSelect.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.utils.ts, MembersTeamDetail.types.ts; ui:constants/ Teams.constants.ts, regex.constants.ts; ui:utils/ EntityNameUtils.ts, TeamUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## MembersTeamsTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (13): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ArrowRight.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts, MembersTeamDetail.utils.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## MembersUserColumns.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/tabs/members/ MembersOnlineUsersPanel.tsx, MembersTeamDetail.utils.tsx, MembersUsersPanel.tsx
- 이 파일이 씀 (9): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ ProfileHashLink.tsx, profileHash.utils.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ user.json

## MembersUsersPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (33): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ RefreshCcw01.tsx, Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersUserColumns.tsx, profileHash.utils.ts; ui:constants/ HelperTextUtil.ts, char.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, pagination.enum.ts, search.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ searchAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts, SearchPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/policies/ policy.json; schema:entity/teams/ user.json; schema:type/ include.json

## MembersUsersTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (11): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ Download01.tsx, Upload01.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts; ui:constants/ constants.ts

## ProfileHashLink.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserColumns.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, profileHash.utils.ts

## profileHash.utils.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersOnlineUsersPanel.tsx, MembersTeamDetail.tsx, MembersTeamDetail.utils.tsx, MembersUserColumns.tsx, MembersUsersPanel.tsx, ProfileHashLink.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.utils.ts; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts

## useMembersTeamHeader.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (14): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Download01.tsx, Edit01.tsx, Lock01.tsx, Restore.tsx, Trash01.tsx, Upload01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json
