# openmetadata-ui/src/main/resources/ui/src/components/SettingsSso/SsoTestLogin

SSO 로그인 테스트 기능. useSsoTestLogin 훅이 팝업 로그인을 진행하고, runSsoTestCallback 이 콜백 URL 로 돌아온 팝업을 처리하며, SsoTestLoginModal 이 모달을 그린다.

## SsoTestLogin.interface.ts
- 이 파일을 씀 (2): ui:components/SettingsSso/SsoTestLogin/ SsoTestLoginModal.tsx, useSsoTestLogin.ts
- 이 파일이 씀 (1): ui:rest/ securityConfigAPI.ts

## SsoTestLoginModal.tsx
- 이 파일을 씀 (1): ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.tsx
- 이 파일이 씀 (3): ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts; ui:components/common/InlineAlert/ InlineAlert.tsx; ui:components/common/Loader/ Loader.tsx
- 쓰는 스키마 (1): schema:system/ testLoginResult.json

## ssoTestCallbackBootstrap.ts
- 이 파일을 씀 (2): ui:/ index.tsx; ui:components/SettingsSso/SsoTestLogin/ useSsoTestLogin.ts
- 이 파일이 씀 (3): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:utils/ AuthProvider.util.ts, SsoTestLoginPopup.ts

## useSsoTestLogin.ts
- 이 파일을 씀 (1): ui:components/SettingsSso/SSOConfigurationForm/ SSOConfigurationForm.tsx
- 이 파일이 씀 (6): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:components/SettingsSso/SsoTestLogin/ SsoTestLogin.interface.ts, ssoTestCallbackBootstrap.ts; ui:rest/ securityConfigAPI.ts; ui:utils/ AuthProvider.util.ts; ui:utils/i18next/ LocalUtil.tsx
