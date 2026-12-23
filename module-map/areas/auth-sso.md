# 영역: auth-sso

비밀번호 재설정, SAML 콜백, 회원가입 화면. ResetPassword, SamlCallback, SignUpPage 가 로그인 전후 인증을 처리한다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/AppRouter
(설명 없음)
- 파일 15개
- 이어진 모듈: ui:utils, ui:constants, ui:context/PermissionProvider, ui:hooks

## ui:components/AppRouter/ContextCenterRouter
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:constants, ui:pages/ContextCenterPage/ContextCenterArchivePage, ui:pages/ContextCenterPage/ContextCenterArticlesPage

## ui:components/AppRouter/GlossaryRouter
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:context/PermissionProvider, ui:components/Glossary/GlossaryVersion, ui:constants

## ui:components/AppRouter/GlossaryTermRouter
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Glossary/GlossaryVersion, ui:constants

## ui:components/Auth/AppAuthenticators
(설명 없음)
- 파일 7개
- 이어진 모듈: ui:components/Auth/AuthProviders, ui:utils, ui:utils/Auth/TokenService, ui:components/common/Loader

## ui:components/Auth/AppCallbacks/Auth0Callback
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Auth/AuthProviders, ui:components/AppRouter, ui:utils

## ui:components/Auth/AuthProviders
(설명 없음)
- 파일 5개
- 이어진 모듈: ui:utils, ui:components/Auth/AppAuthenticators, ui:rest, ui:constants

## ui:components/SettingsSso
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, schema:settings, ui:components/AppRouter, ui:components/PageLayoutV1

## ui:components/SettingsSso/ProviderSelector
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:settings, ui:components/SettingsSso, ui:components/SettingsSso/SSOConfigurationForm, ui:utils

## ui:components/SettingsSso/SSOConfigurationForm
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui:rest, schema:settings, ui:components/SettingsSso/SsoTestLogin

## ui:components/SettingsSso/SSODocPanel
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:settings, ui:components/SettingsSso/SSOConfigurationForm, ui:components/common/ServiceDocPanel, ui:utils

## ui:components/SettingsSso/SSOGroupedFieldTemplate
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/SettingsSso/SSOConfigurationForm, ui:constants, ui:utils

## ui:components/SettingsSso/SsoTestLogin
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/Auth/AuthProviders, ui:components/SettingsSso/SSOConfigurationForm, ui:rest

## ui:components/common/LoginButton
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:pages/LoginPage

## ui:hooks
(설명 없음)
- 이 영역의 파일 3개 (폴더 전체 53개): authHooks.ts, useAuthenticatedFile.ts, useAuthenticatedImage.ts
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/TaskFeedCard, ui:components/BlockEditor/Extensions/image, ui:rest

## ui:pages/ForgotPassword
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:constants, ui:components/AppRouter, ui:components/Auth/AuthProviders, ui:components/common/BrandImage

## ui:pages/LoginPage
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:constants, ui:components/Auth/AuthProviders, ui:components/Layout/CarouselLayout, schema:settings

## ui:pages/LogoutPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Auth/AuthProviders, ui:components/common/DocumentTitle, ui:components/common/Loader

## ui:pages/ResetPassword
비밀번호 재설정 화면. ResetPassword 컴포넌트가 재설정 링크로 들어온 사용자의 새 비밀번호 입력을 처리한다.
- 파일 1개
- 이어진 모듈: ui:constants, schema:auth, ui:components/AppRouter, ui:components/Auth/AuthProviders

## ui:pages/SamlCallback
SAML 로그인 후 돌아오는 콜백 화면. getSamlCallbackParams 로 콜백 URL 의 파라미터를 읽어 인증을 마무리한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Auth/AuthProviders, ui:components/common/DocumentTitle, ui:components/common/Loader

## ui:pages/SignUp
회원가입 화면. SignUpPage 와 BasicSignup 폼, 계정 활성화 확인 화면 account-activation-confirmation 컴포넌트로 구성된다.
- 파일 3개
- 이어진 모듈: ui:constants, ui:components/AppRouter, ui:utils, ui:components/Auth/AuthProviders

## ui:utils
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 310개): AuthProvider.util.ts
- 이어진 모듈: ui:components/Auth/AuthProviders, ui:constants, ui:components/SettingsSso/SsoTestLogin, schema:configuration
