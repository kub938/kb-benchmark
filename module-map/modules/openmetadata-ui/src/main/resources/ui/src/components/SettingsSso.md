# openmetadata-ui/src/main/resources/ui/src/components/SettingsSso

SSO 설정 화면(SettingsSso). useSsoConfiguration 이 설정 저장과 오류 필드 스크롤을 맡고 useSecuritySettingsSource 가 배포가 소유한 설정을 읽기 전용으로 둔다.

## SettingsSso.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (18): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/SettingsSso/ useSecuritySettingsSource.ts; ui:components/SettingsSso/ProviderSelector/ ProviderSelector.tsx; ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.tsx; ui:components/SettingsSso/SsoProviderIcon/ SsoProviderIcon.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:constants/ GlobalSettings.constants.ts; ui:rest/ securityConfigAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, RouterUtils.ts, SSOUtils.ts, ToastUtils.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## useSecuritySettingsSource.ts
- 이 파일을 씀 (2): ui:components/SettingsSso/ SettingsSso.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoPanel.tsx
- 이 파일이 씀 (3): ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.interface.ts; ui:hooks/platform/ useSettingsSource.ts; ui:utils/platform/ settingsSource.utils.ts
- 쓰는 스키마 (2): schema:settings/ settings.json; schema:system/ settingsSourceResponse.json

## useSsoConfiguration.ts
- 이 파일을 씀 (2): ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx
- 이 파일이 씀 (13): ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.interface.ts; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts, SsoTestLogin.utils.ts, useSsoTestLogin.ts; ui:constants/ SSO.constant.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ securityConfigAPI.ts; ui:utils/ SSOUtils.ts, StringUtils.ts, SwTokenStorageUtils.ts, ToastUtils.ts, formPureUtils.ts; ui:utils/platform/ settingsSource.utils.ts
- 쓰는 스키마 (4): schema:entity/teams/ user.json; schema:security/client/ samlSSOClientConfig.json; schema:settings/ settings.json; schema:system/ testLoginResult.json
