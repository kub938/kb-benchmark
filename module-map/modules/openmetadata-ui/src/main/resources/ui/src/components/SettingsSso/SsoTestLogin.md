# openmetadata-ui/src/main/resources/ui/src/components/SettingsSso/SsoTestLogin

SSO 설정 저장 전에 후보 구성으로 로그인을 시험하는 Test Login 팝업. SsoTestLoginModal, useSsoTestLogin, getCandidateUserManagerConfig, runSsoTestCallback 이 팝업과 콜백을 처리한다.

## SsoTestLogin.interface.ts
- 이 파일을 씀 (4): ui:components/SettingsSso/ useSsoConfiguration.ts; ui:components/SettingsSso/SsoTestLogin/ SsoTestLoginCredentialsForm.tsx, SsoTestLoginModal.tsx, useSsoTestLogin.ts
- 이 파일이 씀 (2): ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.utils.ts; ui:rest/ securityConfigAPI.ts
- 쓰는 스키마 (1): schema:system/ testLoginResult.json

## SsoTestLogin.utils.ts
- 이 파일을 씀 (5): ui:components/SettingsSso/ useSsoConfiguration.ts; ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.tsx; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts, SsoTestLoginModal.tsx, useSsoTestLogin.ts
- 이 파일이 씀 (1): ui:components/common/TestConnection/TestConnectionModal/ TestConnectionModal.interface.ts
- 쓰는 스키마 (2): schema:settings/ settings.json; schema:system/ testLoginResult.json

## SsoTestLoginCredentialsForm.tsx
- 이 파일을 씀 (1): ui:components/SettingsSso/SsoTestLogin/ SsoTestLoginModal.tsx
- 이 파일이 씀 (7): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts; ui:constants/ regex.constants.ts

## SsoTestLoginModal.tsx
- 이 파일을 씀 (2): ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx
- 이 파일이 씀 (11): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts, SsoTestLogin.utils.ts, SsoTestLoginCredentialsForm.tsx; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/Loader/ Loader.tsx; ui:utils/ TestConnectionModalUtils.tsx
- 쓰는 스키마 (1): schema:system/ testLoginResult.json

## candidateUserManagerConfig.ts
- 이 파일을 씀 (2): ui:components/SettingsSso/SsoTestLogin/ ssoTestCallbackBootstrap.ts, useSsoTestLogin.ts
- 이 파일이 씀 (3): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:utils/ AuthProvider.util.ts, SsoTestLoginPopup.ts

## ssoTestCallbackBootstrap.ts
- 이 파일을 씀 (2): ui:/ index.tsx; ui:components/SettingsSso/SsoTestLogin/ useSsoTestLogin.ts
- 이 파일이 씀 (3): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:components/SettingsSso/SsoTestLogin/ candidateUserManagerConfig.ts; ui:utils/ SsoTestLoginPopup.ts

## useSsoTestLogin.ts
- 이 파일을 씀 (1): ui:components/SettingsSso/ useSsoConfiguration.ts
- 이 파일이 씀 (11): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts, SsoTestLogin.utils.ts, candidateUserManagerConfig.ts, ssoTestCallbackBootstrap.ts; ui:constants/ ServiceType.constant.ts; ui:rest/ securityConfigAPI.ts; ui:utils/ SsoTestLoginPopup.ts, StringUtils.ts, isPlaywrightBuild.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:settings/ settings.json; schema:system/ testLoginResult.json, testLoginSession.json
