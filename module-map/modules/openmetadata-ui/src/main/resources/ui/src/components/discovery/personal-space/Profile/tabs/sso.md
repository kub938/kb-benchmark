# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/sso

SSO 설정 화면. SsoPanel 이 제공자 선택 그리드(SsoProviderGrid), 개요(SsoOverview), 설정 폼(SsoConfigureForm)을 전환하고 해시 경로를 해석한다.

## SsoConfigureForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx
- 이 파일이 씀 (24): ui-core:components/application/file-upload/ file-upload.tsx; ui-core:components/application/form-field/ field-doc-context.tsx, field-doc-popover.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/SettingsSso/ useSsoConfiguration.ts; ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.interface.ts, SsoRolesSelectField.tsx; ui:components/SettingsSso/SSODocPanel/ SSODocPanel.constants.ts; ui:components/SettingsSso/SsoTestLogin/ SsoTestLoginModal.tsx; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/LdapRoleMappingWidget/ LdapRoleMappingWidget.tsx; ui:components/common/FormBuilderV1/ FormBuilderV1.tsx; ui:components/common/atoms/drawer/formHint/ FormHintDoc.tsx, FormHintHeader.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.utils.ts; ui:constants/ Services.constant.ts; ui:hooks/ useFormFieldDocs.ts; ui:hooks/discovery/personal-space/ useSsoFormDirty.ts, useUnsavedChangesPrompt.ts; ui:rest/ securityConfigAPI.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SsoConfigureForm.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx
- 이 파일이 씀 (4): ui:components/SettingsSso/SSODocPanel/ SSODocPanel.constants.ts; ui:constants/ SSO.constant.ts, Services.constant.ts; ui:utils/i18next/ LocalUtil.tsx

## SsoOverview.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx

## SsoPanel.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx

## SsoPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (25): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Hint.tsx, SingleSignOn.tsx; ui:components/SettingsSso/ useSecuritySettingsSource.ts; ui:components/SettingsSso/SsoProviderIcon/ SsoProviderIcon.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ SettingsFormLayout.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx, SsoOverview.tsx, SsoPanel.constants.ts, SsoPanel.types.ts, SsoPanel.utils.ts, SsoProviderGrid.tsx; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:hooks/ useSettingsHash.ts; ui:hooks/discovery/personal-space/ useUnsavedExitGuard.ts; ui:rest/ securityConfigAPI.ts; ui:utils/ SSOUtils.ts, SettingsHistory.utils.ts, ToastUtils.ts

## SsoPanel.types.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx, SsoPanel.utils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SsoPanel.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.types.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SsoProviderGrid.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/SettingsSso/SsoProviderIcon/ SsoProviderIcon.tsx; ui:utils/ SSOUtils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json
