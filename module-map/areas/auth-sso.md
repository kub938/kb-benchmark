# 영역: auth-sso

로그인, 로그아웃, 비밀번호 재설정, SAML, OIDC 같은 인증 제공자와 SSO 설정, 앱 라우터를 다루는 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/AppRouter
UI 라우팅. AppRouter, AuthenticatedAppRouter, SettingsRouter, EntityRouter, DomainRouter 와 withActivityFeed, withAdvanceSearch 래퍼가 인증 여부별 경로를 나눈다.
- 파일 17개
- 이어진 모듈: ui:utils, ui:constants, ui:components/DataAssets/CommonWidgets/widgets, ui:hooks

## ui:components/AppRouter/ContextCenterRouter
컨텍스트 센터(Context Center) 화면의 하위 경로를 페이지 컴포넌트에 연결하는 ContextCenterRouter.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContextCenterRouter.tsx); 이름은 그대로
- 이어진 모듈: ui:components/AppRouter, ui:pages/ContextCenterPage/ContextCenterAIContextPage, ui:constants, ui:pages/ContextCenterPage/ContextCenterArchivePage

## ui:components/AppRouter/GlossaryRouter
용어집(Glossary) 화면의 경로를 페이지 컴포넌트에 연결하는 GlossaryRouter.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Glossary/GlossaryVersion, ui:constants, ui:context/PermissionProvider

## ui:components/AppRouter/GlossaryTermRouter
용어집 용어(Glossary Term) 상세 화면의 경로를 페이지에 연결하는 GlossaryTermRouter.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Glossary/GlossaryVersion, ui:constants

## ui:components/Auth/AppAuthenticators
인증 방식별 Authenticator 컴포넌트 모음. Auth0, Basic, Msal, Oidc, Okta, GenericAuthenticator 와 이를 지연 로딩하는 LazyAuthenticators 가 있다.
- 파일 7개
- 이어진 모듈: ui:utils/Auth/AuthCoordinator, ui:components/Auth/AuthProviders, ui:utils, ui:components/common/Loader

## ui:components/Auth/AppCallbacks/Auth0Callback
Auth0 로그인 후 돌아오는 콜백을 처리하는 Auth0Callback 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Auth/AuthProviders, ui:components/AppRouter, ui:utils, ui:utils/Auth/AuthCoordinator

## ui:components/Auth/AppCallbacks/OktaCallback
Okta 로그인 콜백 화면. OktaCallback이 콜백을 처리하고 오류 시 OktaCallbackError를 보여 준다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Auth/AuthProviders, ui:utils/Auth/AuthCoordinator

## ui:components/Auth/AuthProviders
클라이언트 인증 제공자. AuthProvider와 useAuthProvider, Basic·Okta·Auth0·MSAL 제공자, 지연 로딩 래퍼, 로그인 후 앱 모드 초기화를 맡는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AuthProvider.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Auth/AppAuthenticators, ui:rest, ui:utils/Auth/AuthCoordinator

## ui:components/SettingsSso
SSO 설정 화면(SettingsSso). useSsoConfiguration 이 설정 저장과 오류 필드 스크롤을 맡고 useSecuritySettingsSource 가 배포가 소유한 설정을 읽기 전용으로 둔다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useSsoConfiguration.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/SettingsSso/SSOConfigurationForm, schema:settings, ui:components/SettingsSso/SsoTestLogin

## ui:components/SettingsSso/ProviderSelector
SSO 설정에서 인증 제공자(ProviderOption)를 고르는 ProviderSelector 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:settings, ui-core:components/base/buttons, ui-core:components/foundations, ui-core:icons

## ui:components/SettingsSso/SSOConfigurationForm
SSO 인증 설정을 입력하는 SSOConfigurationForm 폼. 배열 필드 템플릿과 SsoRolesSelectField 역할 선택 필드를 함께 둔다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SSOConfigurationForm.tsx); 이름은 그대로
- 이어진 모듈: ui:components/SettingsSso, ui:utils, ui-core:components/foundations, schema:settings

## ui:components/SettingsSso/SSODocPanel
SSO 설정 폼 옆에 제공자별 안내 문서를 보여주는 SSODocPanel. FIELD_MAPPINGS 로 스키마 필드를 문서 data-id 에 잇고 PROVIDER_FILE_MAP 으로 문서 파일을 고른다.
- 파일 2개
- 이어진 모듈: schema:settings, ui:components/discovery/personal-space/Profile/tabs/sso, ui-core:components/foundations, ui:components/SettingsSso/SSOConfigurationForm

## ui:components/SettingsSso/SSOFieldTemplate
SSO 설정 폼에서 필드를 그리는 SSOFieldTemplate 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SSOFieldTemplate.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/badges, ui:components/SettingsSso/SSOConfigurationForm, ui:constants

## ui:components/SettingsSso/SSOGroupedFieldTemplate
SSO 설정 폼의 필드를 FieldGroup 단위로 묶어 그려주는 SSOGroupedFieldTemplate 템플릿.
- 파일 2개
- 이어진 모듈: ui:constants, ui-core:components/application/accordion, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/SettingsSso/SsoProviderIcon
SSO 제공자별 아이콘을 그리는 SsoProviderIcon 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/sso, ui:components/SettingsSso, ui:components/SettingsSso/ProviderSelector, ui:components/SettingsSso/SSOConfigurationForm

## ui:components/SettingsSso/SsoTestLogin
SSO 설정 저장 전에 후보 구성으로 로그인을 시험하는 Test Login 팝업. SsoTestLoginModal, useSsoTestLogin, getCandidateUserManagerConfig, runSsoTestCallback 이 팝업과 콜백을 처리한다.
- 파일 7개
- 이어진 모듈: ui:utils, schema:system, ui:components/Auth/AuthProviders, ui:components/SettingsSso

## ui:components/common/LoginButton
로그인 버튼을 그리는 LoginButton 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui:pages/LoginPage

## ui:hooks
UI 공용 React 훅 모음. 인증(useAuth), 앱 모드, 도메인과 검색 스토어, 데이터 자산 개요, 알림 선택, 워크플로, 리니지, 엔티티 로그, FQN(useFqn) 등을 다룬다.
- 이 영역의 파일 3개 (폴더 전체 93개): authHooks.ts, useAuthenticatedFile.ts, useAuthenticatedImage.ts
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/members, ui:components/discovery/personal-space/Profile/components, ui:components/discovery/personal-space/Profile/tabs/access-control, ui:components/discovery/personal-space/Profile/tabs/applications

## ui:pages/ForgotPassword
비밀번호 찾기 페이지. ForgotPassword.component.tsx 가 이메일을 입력받아 비밀번호 재설정 요청을 보낸다.
- 파일 1개
- 이어진 모듈: ui:constants, ui-core:components/application/form-field, ui-core:components/base/box, ui-core:components/base/buttons

## ui:pages/LoginPage
로그인 페이지. SignInPage 가 로그인 화면과 인증 방식별 버튼을 보여주고, LoginCarousel 이 소개 캐러셀을 그린다.
- 파일 2개
- 이어진 모듈: ui:constants, ui-core:components/application/form-field, ui:components/Auth/AuthProviders, ui:components/Layout/CarouselLayout

## ui:pages/LogoutPage
로그아웃 페이지. LogoutPage 가 세션을 종료하고 로그인 화면으로 이동시킨다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Auth/AuthProviders, ui:components/common/DocumentTitle, ui:components/common/Loader

## ui:pages/ResetPassword
비밀번호 재설정 화면 ResetPassword.component. 재설정 링크로 들어온 사용자가 새 비밀번호를 입력하고 제출한다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/form-field, ui:constants, schema:auth, ui-core:components/base/buttons

## ui:pages/SamlCallback
SAML 로그인 콜백 페이지 SamlCallback. getSamlCallbackParams 로 응답 파라미터를 읽어 로그인을 마무리한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/Auth/AuthProviders, ui:components/common/DocumentTitle, ui:components/common/Loader

## ui:pages/SignUp
회원가입 화면 모음. BasicSignup.component 는 기본 인증 가입 폼, SignUpPage 는 가입 페이지, account-activation-confirmation 은 계정 활성화 확인 화면이다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SignUpPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui:constants, ui:components/AppRouter, ui:utils

## ui:utils
UI 유틸리티 함수 모음. 고급 검색, 엔티티 표시와 FQN, 리니지, 블록 에디터, 인증 공급자, 알림, 에이전트 진행률, 글로서리, 데이터 인사이트 등 기능별 헬퍼가 있다.
- 이 영역의 파일 1개 (폴더 전체 336개): AuthProvider.util.ts
- 이어진 모듈: ui:components/Auth/AppAuthenticators, ui:components/Auth/AuthProviders, ui:constants, ui:utils/Auth/AuthCoordinator
