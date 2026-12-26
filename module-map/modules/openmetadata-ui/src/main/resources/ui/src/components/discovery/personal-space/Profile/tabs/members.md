# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members

프로필 설정의 멤버(Members) 탭. 사용자와 팀 목록·상세, 사용자 생성과 CSV 가져오기, 온라인 사용자, 팀 계층 드래그, 사용자 상세 접근 권한과 헤더 훅을 다룬다.

## Members.constants.ts
- 이 파일을 씀 (10): ui:components/discovery/personal-space/Profile/tabs/members/ MembersImportForm.tsx, MembersImportResultTable.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersTeamDetail.tsx, MembersTeamInfoWidgets.tsx, MembersTeamsTab.tsx, MembersUserDetail.tsx, membersRoute.utils.ts, useMembersUserDetailHeader.tsx
- 이 파일이 씀 (6): ui-core:icons/ ActivityOwnerChanged.tsx, OnlineUsers.tsx, Teams.tsx, User01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:constants/ constants.ts

## Members.types.ts
- 이 파일을 씀 (22): ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.utils.ts, MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersImportForm.tsx, MembersImportResultTable.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersPanel.tsx, MembersTeamDetail.tsx, MembersTeamDetail.types.ts, MembersTeamDetail.utils.tsx, MembersUserDetail.tsx, MembersUserDetailBanners.tsx, MembersUsersPanel.tsx, ProfileHashLink.tsx, UserDetailTabContent.tsx, membersRoute.utils.ts, useMembersUserDetailAccess.ts, useMembersUserDetailHeader.tsx; ui:utils/ SettingsModalLinkUtils.ts
- 이 파일이 씀 (3): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ profileHash.utils.ts; ui:utils/ SettingsHistory.utils.ts
- 쓰는 스키마 (2): schema:entity/teams/ team.json; schema:type/ csvImportResult.json

## Members.utils.ts
- 이 파일을 씀 (15): ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx, ProfilePage.tsx, profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/components/ DomainsRow.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersCreateUserForm.tsx, MembersImportForm.tsx, MembersImportResultTable.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersPanel.tsx, MembersTeamInfoWidgets.tsx, MembersUserColumns.tsx, useMembersUserDetailAccess.ts, useMembersUserDetailHeader.tsx
- 이 파일이 씀 (13): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/select/ select.tsx; ui-core:icons/ ActivityOwnerChanged.tsx, OnlineUsers.tsx, Teams.tsx, User01.tsx, Users01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, membersRoute.utils.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ permissions.enum.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## MembersAddTeamForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (19): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:constants/ constants.ts, regex.constants.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ teamsAPI.ts; ui:utils/ APIUtils.ts, TeamUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/teams/ createTeam.json; schema:entity/ type.json

## MembersAssetsTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts; ui:enums/ Assets.enum.ts

## MembersCreateUserForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (41): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Eye.tsx, EyeOff.tsx, RefreshCw01.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.interface.ts; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, Members.utils.ts; ui:constants/ constants.ts, regex.constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts, user.enum.ts; ui:hooks/ useApplicationStore.ts, useRoleSearch.ts, useSearchPicker.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ PersonaAPI.ts, auth-API.ts, teamsAPI.ts, userAPI.ts; ui:utils/ AuthProvider.util.ts, EntityNameUtils.ts, ToastUtils.ts, UsersPureUtils.ts
- 쓰는 스키마 (3): schema:api/teams/ createUser.json; schema:entity/ type.json; schema:entity/teams/ role.json

## MembersImportForm.tsx
- 설명: 멤버 화면의 사용자·팀 CSV 가져오기 3단계 폼. importUserInTeam/importTeam 응답의 jobId 를 registerJob 으로 activeJobRef 에 넣고, csvImportChannel 웹소켓 메시지는 jobId 가 같을 때만 processImportResponse 로 처리한다. 응답보다 먼저 온 메시지는 한 칸짜리 pendingResponseRef 에 jobId 비교 없이 덮어써 보관하므로 다른 작업의 메시지가 오면 유실된다. 같은 채널을 구독하는 CsvJobsTray 와 구독을 공유하며 resolveCsvImportResult 로 결과를 가져온다.
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (30): ui-core:components/application/file-upload/ file-upload.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Alert.tsx, Check.tsx, CheckCircle.tsx, ChevronRight.tsx, File06.tsx, RefreshCw01.tsx, XClose.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts, MembersImportResultTable.tsx; ui:constants/ BulkImport.constant.ts, constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:interface/entity/ csv.interface.ts; ui:rest/ csvAPI.ts, teamsAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## MembersImportResultTable.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersImportForm.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## MembersInlineEntityTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts

## MembersLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (13): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Users01.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts; ui:constants/ LandingIcon.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ authHooks.ts; ui:utils/ ExtensionPointTypes.ts, extensionPoints.ts

## MembersOnlineUsersPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (26): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ User01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts, MembersUserColumns.tsx, profileHash.utils.ts; ui:constants/ char.constants.ts, constants.ts; ui:enums/ search.enum.ts; ui:hooks/ useSettingsHash.ts; ui:hooks/paging/ useCursorPageJump.ts; ui:rest/ searchAPI.ts, userAPI.ts; ui:utils/ PaginationUtils.ts, SearchPureUtils.ts, ToastUtils.ts, UserRoleUtils.ts, UsersPureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ user.json; schema:type/ paging.json

## MembersPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (25): ui-core:components/base/box/ box.tsx; ui-core:icons/ Lock01.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, Members.utils.ts, MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersImportForm.tsx, MembersLanding.tsx, MembersOnlineUsersPanel.tsx, MembersTeamDetail.tsx, MembersUserDetail.tsx, MembersUsersPanel.tsx, membersRoute.utils.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:utils/ ExtensionPointTypes.ts, PermissionsUtils.ts, SettingsHistory.utils.ts, extensionPoints.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## MembersTeamDescription.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts

## MembersTeamDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (56): ui-core:/ index.ts; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/select/ select.tsx; ui-core:icons/ Policy.tsx, Role.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts; ui:components/common/Table/ Table.interface.ts; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, MembersAssetsTab.tsx, MembersInlineEntityTab.tsx, MembersTeamDescription.tsx, MembersTeamDetail.types.ts, MembersTeamDetail.utils.tsx, MembersTeamInfoWidgets.tsx, MembersTeamsTab.tsx, MembersUsersTab.tsx, profileHash.utils.ts, useMembersTeamHeader.tsx; ui:constants/ Export.constants.ts, char.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, pagination.enum.ts, search.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts, usePersonalSpaceStore.ts, useSettingsHash.ts; ui:hooks/paging/ usePageSizeState.ts, usePaging.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ rolesAPIV1.ts, searchAPI.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, ExtensionPointTypes.ts, PermissionDerivation.ts, PermissionsUtils.ts, SearchPureUtils.ts, StringUtils.ts, TableUtils.tsx, TeamUtils.ts, ToastUtils.ts, extensionPoints.ts
- 쓰는 스키마 (6): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/teams/ team.json, user.json; schema:type/ include.json, paging.json

## MembersTeamDetail.types.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/members/ MembersAssetsTab.tsx, MembersInlineEntityTab.tsx, MembersTeamDescription.tsx, MembersTeamDetail.tsx, MembersTeamDetail.utils.tsx, MembersTeamInfoWidgets.tsx, MembersTeamsTab.tsx, MembersUsersTab.tsx, useMembersTeamHeader.tsx
- 이 파일이 씀 (7): ui-core:components/base/select/ select.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts; ui:components/common/Table/ Table.interface.ts; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:utils/ SearchPureUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/teams/ team.json, user.json

## MembersTeamDetail.utils.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx, MembersTeamsTab.tsx
- 이 파일이 씀 (16): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/Table/ Table.interface.ts; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersTeamDetail.types.ts, MembersUserColumns.tsx, profileHash.utils.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, UserRoleUtils.ts, UsersPureUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/teams/ team.json, user.json

## MembersTeamInfoWidgets.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (29): ui-core:/ index.ts; ui-core:components/application/owner/ owner.tsx; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, InfoCircle.tsx; ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:components/common/DomainSelect/ DomainSelect.tsx, DomainSelectTrigger.tsx; ui:components/common/DomainTags/ DomainTags.tsx; ui:components/common/PersonaSelect/ PersonaSelect.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.utils.ts, MembersTeamDetail.types.ts; ui:constants/ Secrets.constants.ts, Teams.constants.ts, regex.constants.ts; ui:hooks/ authHooks.ts; ui:utils/ EntityNameUtils.ts, TeamUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## MembersTeamsTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (13): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Users01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, MembersTeamDetail.types.ts, MembersTeamDetail.utils.tsx; ui:utils/ EntityNameUtils.ts; ui:utils/i18next/ LocalUtil.tsx

## MembersUserColumns.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/tabs/members/ MembersOnlineUsersPanel.tsx, MembersTeamDetail.utils.tsx, MembersUsersPanel.tsx
- 이 파일이 씀 (13): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts, ProfileHashLink.tsx, profileHash.utils.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ authHooks.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ user.json

## MembersUserDetail.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (17): ui-core:components/base/box/ box.tsx; ui-core:icons/ User01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPage.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, MembersUserDetailBanners.tsx, MembersUserDetailSkeleton.tsx, UserDetailTabContent.tsx, useMembersUserDetailAccess.ts, useMembersUserDetailHeader.tsx; ui:hooks/discovery/personal-space/ useUserProfile.ts; ui:rest/ userAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts

## MembersUserDetailBanners.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx
- 이 파일이 씀 (13): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowUpRight.tsx, InfoCircle.tsx, Server01.tsx, Trash01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:utils/ EntityNameUtils.ts, UsersPureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## MembersUserDetailSkeleton.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx

## MembersUsersPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersPanel.tsx
- 이 파일이 씀 (36): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ RefreshCcw01.tsx, Trash01.tsx, User01.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersUserColumns.tsx, profileHash.utils.ts; ui:constants/ HelperTextUtil.ts, char.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:hooks/paging/ useCursorPageJump.ts; ui:rest/ searchAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, PermissionsUtils.ts, SearchPureUtils.ts, ToastUtils.ts, UserRoleUtils.ts, UsersPureUtils.ts
- 쓰는 스키마 (4): schema:entity/policies/ policy.json; schema:entity/teams/ user.json; schema:type/ include.json, paging.json

## MembersUsersTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (12): ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ Download01.tsx, Upload01.tsx, User01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts; ui:constants/ constants.ts

## ProfileHashLink.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserColumns.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, profileHash.utils.ts

## UserDetailTabContent.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx
- 이 파일이 씀 (7): ui:components/discovery/personal-space/InboxPage/tabs/ ActivityTab.tsx, TasksTab.tsx; ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx; ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesList.tsx; ui:components/discovery/personal-space/Profile/tabs/ PermissionsTab.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts; ui:components/discovery/personal-space/UserAssets/ UserAssetsView.tsx
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## membersRoute.utils.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/ OtherUserProfile.tsx, ProfilePage.tsx, ProfileTabPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.utils.ts, MembersPanel.tsx, profileHash.utils.ts; ui:utils/ SettingsModalLinkUtils.ts
- 이 파일이 씀 (4): ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts; ui:constants/ GlobalSettings.constants.ts; ui:utils/ SettingsHashUtils.ts

## profileHash.utils.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, MembersOnlineUsersPanel.tsx, MembersTeamDetail.tsx, MembersTeamDetail.utils.tsx, MembersUserColumns.tsx, MembersUsersPanel.tsx, ProfileHashLink.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.utils.ts; ui:components/discovery/personal-space/Profile/tabs/members/ membersRoute.utils.ts

## useMembersTeamHeader.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (14): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Download01.tsx, Edit01.tsx, Lock01.tsx, Restore.tsx, Trash01.tsx, Upload01.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.types.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## useMembersUserDetailAccess.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx
- 이 파일이 씀 (8): ui:components/discovery/personal-space/Profile/tabs/members/ Members.types.ts, Members.utils.ts; ui:enums/ permissions.enum.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:hooks/discovery/personal-space/ useUserCustomPropertyAccess.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:utils/ PermissionDerivation.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## useMembersUserDetailHeader.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/ OwnProfile.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersUserDetail.tsx
- 이 파일이 씀 (21): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:icons/ Trash01.tsx; ui:components/MyData/Widgets/MyTasksWidget/ MyTasksWidget.constants.ts; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/discovery/personal-space/InboxPage/ useInboxActivity.ts, useUserTasks.ts; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ Members.constants.ts, Members.types.ts, Members.utils.ts; ui:components/discovery/personal-space/UserAssets/ useUserAssetCount.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ tasksAPI.ts; ui:utils/ EntityNameUtils.ts, UsersPureUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json
