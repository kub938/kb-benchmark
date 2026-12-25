# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/access-control

프로필의 접근 제어 탭. 역할·정책·규칙 목록과 폼, 감사 로그, 디버거, 사용자 권한, PolicyEnforcementSection 을 담당한다.

## AccessControl.constants.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAddPolicyForm.tsx, AccessControlAuditLogFilters.tsx, AccessControlAuditLogsPanel.tsx, AccessControlDebuggerPanel.tsx, AccessControlRuleForm.tsx, AccessControlRuleFormPage.tsx; ui:pages/PoliciesPage/AddPolicyPage/ AddPolicyPage.tsx; ui:pages/PoliciesPage/PoliciesDetailPage/ AddRulePage.tsx, EditRulePage.tsx
- 이 파일이 씀 (8): ui-core:components/application/filter-select/ filter-select.types.ts; ui-core:components/base/select/ select.tsx; ui:components/Settings/Users/AdminPermissionDebugger/ AdminPermissionDebugger.constants.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityIconUtils.tsx, EntityNameUtils.ts, ExplorePureUtils.ts, SearchClassBase.ts
- 쓰는 스키마 (1): schema:api/policies/ createPolicy.json

## AccessControl.types.ts
- 이 파일을 씀 (11): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.utils.ts, AccessControlAddPolicyForm.tsx, AccessControlAddRoleForm.tsx, AccessControlAuditLogsPanel.tsx, AccessControlLanding.tsx, AccessControlPanel.tsx, AccessControlPoliciesPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx, AccessControlRolesPanel.tsx, AccessControlRuleFormPage.tsx

## AccessControl.utils.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlLanding.tsx, AccessControlPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx, AccessControlRuleForm.tsx, AccessControlUserPermissions.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ profileHash.utils.ts
- 이 파일이 씀 (6): ui-core:components/base/select/ select.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts; ui:enums/ entity.enum.ts; ui:utils/ RouterUtils.ts, SettingsHashUtils.ts, SettingsModalLinkUtils.ts
- 쓰는 스키마 (1): schema:type/ function.json

## AccessControlAddPolicyForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (18): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts, AccessControl.types.ts, AccessControlRuleForm.tsx; ui:constants/ constants.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ APIUtils.ts, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:api/policies/ createPolicy.json

## AccessControlAddRoleForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (22): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ APIUtils.ts, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## AccessControlAuditLogFilters.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogsPanel.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/application/date-picker/ date-range-picker.tsx; ui-core:components/application/filter-select/ filter-select.types.ts; ui-core:components/base/box/ box.tsx; ui:components/AuditLog/ AuditLogFilters.interface.ts; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts; ui:enums/ search.enum.ts; ui:hooks/ useSearchPicker.ts; ui:rest/ searchAPI.ts; ui:types/ auditLogs.interface.ts; ui:utils/ APIUtils.ts, AuditLogUtils.ts, DatePickerMenuUtils.tsx, EntityNameUtils.ts, SearchPureUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## AccessControlAuditLogsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (28): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/date-picker/ date-range-picker.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Download01.tsx, Search.tsx, XClose.tsx; ui:components/AuditLog/ AuditLogList.component.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.interface.ts; ui:components/common/Banner/ Banner.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts, AccessControl.types.ts, AccessControlAuditLogFilters.tsx; ui:constants/ constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:hooks/ useSettingsHash.ts; ui:rest/ auditLogAPI.ts; ui:types/ auditLogs.interface.ts; ui:utils/ AuditLogUtils.ts, PaginationUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ paging.json

## AccessControlDebuggerPanel.tsx
- 이 파일을 씀 (2): ui:components/Settings/Users/AdminPermissionDebugger/ AdminPermissionDebugger.component.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (13): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts, AccessControlUserPermissions.tsx; ui:enums/ search.enum.ts; ui:rest/ permissionAPI.ts, searchAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/accessControl/ resourcePermission.json

## AccessControlLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ AuditLogs.tsx, PermissionDebugger.tsx, Policy.tsx, Role.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts, AccessControl.utils.ts, PolicyEnforcementSection.tsx; ui:constants/ LandingIcon.constants.ts; ui:hooks/ authHooks.ts

## AccessControlPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (28): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ AuditLogs.tsx, Lock01.tsx, PermissionDebugger.tsx, Policy.tsx, Role.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts, AccessControl.utils.ts, AccessControlAddPolicyForm.tsx, AccessControlAddRoleForm.tsx, AccessControlAuditLogsPanel.tsx, AccessControlDebuggerPanel.tsx, AccessControlLanding.tsx, AccessControlPoliciesPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx, AccessControlRolesPanel.tsx, AccessControlRuleFormPage.tsx; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:utils/ PermissionsUtils.ts, SettingsHistory.utils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## AccessControlPoliciesPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (25): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts; ui:constants/ HelperTextUtil.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:type/ paging.json

## AccessControlPolicyDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (38): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Role.tsx, Teams.tsx, Trash01.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts, AccessControl.utils.ts, AccessControlRulesTable.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ profileHash.utils.ts; ui:constants/ HelperTextUtil.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:rest/ rolesAPIV1.ts, teamsAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, SettingsHistory.utils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/policies/ policy.json

## AccessControlRoleDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (41): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Policy.tsx, Teams.tsx, Trash01.tsx, User01.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts, AccessControl.utils.ts; ui:components/discovery/personal-space/Profile/tabs/members/ profileHash.utils.ts; ui:constants/ HelperTextUtil.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:rest/ rolesAPIV1.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, SettingsHistory.utils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/teams/ role.json

## AccessControlRolesPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (25): ui-core:/ index.ts; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.types.ts; ui:constants/ HelperTextUtil.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, PaginationUtils.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/policies/ policy.json; schema:entity/teams/ role.json; schema:type/ paging.json

## AccessControlRuleForm.tsx
- 이 파일을 씀 (5): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAddPolicyForm.tsx, AccessControlRuleFormPage.tsx; ui:pages/PoliciesPage/AddPolicyPage/ AddPolicyPage.tsx; ui:pages/PoliciesPage/PoliciesDetailPage/ AddRulePage.tsx, EditRulePage.tsx
- 이 파일이 씀 (16): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts, AccessControl.utils.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ PermissionsUtils.ts, StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:api/policies/ createPolicy.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ function.json

## AccessControlRuleFormPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPanel.tsx
- 이 파일이 씀 (14): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.constants.ts, AccessControl.types.ts, AccessControlRuleForm.tsx; ui:constants/ HelperTextUtil.ts; ui:enums/ permissions.enum.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/policies/ createPolicy.json; schema:entity/policies/ policy.json

## AccessControlRulesTable.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPolicyDetail.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Policy.tsx, Trash01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:constants/ HelperTextUtil.ts, constants.ts
- 쓰는 스키마 (1): schema:api/policies/ createPolicy.json

## AccessControlUserPermissions.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlDebuggerPanel.tsx
- 이 파일이 씀 (10): ui-core:components/application/accordion/ accordion.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControl.utils.ts; ui:rest/ permissionAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts

## PolicyEnforcement.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/access-control/ PolicyEnforcementSection.tsx
- 이 파일이 씀 (4): ui-core:icons/ Brackets.tsx, Ontology.tsx, Search.tsx; ui:rest/ rbacPreferencesAPI.ts

## PolicyEnforcementSection.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlLanding.tsx; ui:pages/GlobalSettingPage/GlobalSettingCategory/ GlobalSettingCategoryPage.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ PolicyEnforcement.constants.ts; ui:constants/ LandingIcon.constants.ts; ui:rest/ rbacPreferencesAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:configuration/ rbacPreferences.json
