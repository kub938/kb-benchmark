# openmetadata-ui/src/main/resources/ui/src/components/Auth/AuthProviders

인증 상태를 제공하는 컨텍스트 모듈. AuthProvider 와 useAuthProvider 가 로그인 세션과 현재 사용자를 관리하고, BasicAuthProvider, OktaAuthProvider, 지연 로딩 래퍼가 있다.

## AuthProvider.interface.ts
- 이 파일을 씀 (15): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, LazyAuthenticators.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AppCallbacks/Auth0Callback/ Auth0Callback.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/SettingsSso/SsoTestLogin/ ssoTestCallbackBootstrap.ts, useSsoTestLogin.ts; ui:hooks/ useApplicationStore.ts; ui:interface/ store.interface.ts; ui:pages/SamlCallback/ index.tsx; ui:pages/SignUp/ SignUpPage.tsx; ui:utils/ AuthProvider.util.ts, UserDataUtils.ts
- 이 파일이 씀 (1): ui:rest/ auth-API.ts
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## AuthProvider.tsx
- 이 파일을 씀 (15): ui:/ App.tsx; ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AppCallbacks/Auth0Callback/ Auth0Callback.tsx; ui:components/Auth/AuthProviders/ BasicAuthProvider.tsx, OktaAuthProvider.tsx; ui:components/MyData/LeftSidebar/ LeftSidebar.component.tsx; ui:components/Settings/Users/UserProfileIcon/ UserProfileIcon.component.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:pages/LoginPage/ SignInPage.tsx; ui:pages/LogoutPage/ LogoutPage.tsx; ui:pages/SamlCallback/ index.tsx
- 이 파일이 씀 (30): ui:/ queryClient.ts; ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx; ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, LazyAuthProviderWrappers.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ Auth.constants.ts, appMode.constants.ts, router.constants.ts; ui:enums/ Axios.enum.ts, entity.enum.ts; ui:hoc/ withActivePersonaHeader.ts, withDomainFilter.tsx, withLanguageHeader.ts; ui:hooks/ useAppMode.ts, useApplicationStore.ts, useExploreCache.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ etagInterceptor.ts, index.ts, miscAPI.ts, settingConfigAPI.ts, userAPI.ts; ui:utils/ ApplicationRoutesClassBase.ts, AuthProvider.util.ts, SwTokenStorageUtils.ts, ToastUtils.ts, UserDataUtils.ts, WebAnalyticsUtils.ts; ui:utils/Auth/TokenService/ TokenServiceUtil.ts
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:entity/teams/ user.json; schema:settings/ settings.json

## BasicAuthProvider.tsx
- 이 파일을 씀 (6): ui:components/Auth/AppAuthenticators/ BasicAuthAuthenticator.tsx; ui:components/Auth/AuthProviders/ LazyAuthProviderWrappers.tsx; ui:pages/ForgotPassword/ ForgotPassword.component.tsx; ui:pages/LoginPage/ SignInPage.tsx; ui:pages/ResetPassword/ ResetPassword.component.tsx; ui:pages/SignUp/ BasicSignup.component.tsx
- 이 파일이 씀 (8): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:constants/ Auth.constants.ts, router.constants.ts; ui:rest/ auth-API.ts; ui:utils/ AuthProvider.util.ts, SwTokenStorageUtils.ts, ToastUtils.ts, WebAnalyticsUtils.ts
- 쓰는 스키마 (2): schema:auth/ passwordResetRequest.json, registrationRequest.json

## LazyAuthProviderWrappers.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ AuthProvider.tsx
- 이 파일이 씀 (3): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Auth/AuthProviders/ BasicAuthProvider.tsx, OktaAuthProvider.tsx

## OktaAuthProvider.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ LazyAuthProviderWrappers.tsx
- 이 파일이 씀 (4): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/ OktaCustomStorage.ts, SwTokenStorageUtils.ts
