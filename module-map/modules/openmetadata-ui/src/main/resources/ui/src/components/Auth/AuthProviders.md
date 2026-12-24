# openmetadata-ui/src/main/resources/ui/src/components/Auth/AuthProviders

클라이언트 인증 제공자. AuthProvider와 useAuthProvider, Basic·Okta·Auth0·MSAL 제공자, 지연 로딩 래퍼, 로그인 후 앱 모드 초기화를 맡는다.

## AuthProvider.interface.ts
- 이 파일을 씀 (14): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, LazyAuthenticators.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AppCallbacks/Auth0Callback/ Auth0Callback.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/SettingsSso/SsoTestLogin/ candidateUserManagerConfig.ts, ssoTestCallbackBootstrap.ts, useSsoTestLogin.ts; ui:interface/ store.interface.ts; ui:pages/SamlCallback/ SamlCallback.tsx; ui:utils/ AuthProvider.util.ts, UserDataUtils.ts
- 이 파일이 씀 (2): ui:interface/ auth.interface.ts; ui:rest/ auth-API.ts
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## AuthProvider.tsx
- 이 파일을 씀 (18): ui:/ App.tsx; ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AppCallbacks/Auth0Callback/ Auth0Callback.tsx; ui:components/Auth/AppCallbacks/OktaCallback/ OktaCallback.tsx; ui:components/Auth/AuthProviders/ BasicAuthProvider.tsx, OktaAuthProvider.tsx; ui:components/MyData/LeftSidebar/ LeftSidebar.component.tsx; ui:components/Settings/Users/UserProfileIcon/ UserProfileIcon.component.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx, useEntityDelete.ts; ui:components/discovery/personal-space/AIUserMenu/ AIUserMenu.tsx; ui:pages/LoginPage/ SignInPage.tsx; ui:pages/LogoutPage/ LogoutPage.tsx; ui:pages/SamlCallback/ SamlCallback.tsx
- 이 파일이 씀 (36): ui:/ queryClient.ts; ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx; ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, LazyAuthProviderWrappers.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ router.constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withActivePersonaHeader.ts, withDomainFilter.tsx, withLanguageHeader.ts; ui:hooks/ useAppMode.ts, useApplicationStore.ts, useExploreCache.ts, useProductTourStore.ts; ui:hooks/currentUserStore/ useCurrentUserStore.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ DocStoreAPI.ts, axiosClient.ts, etagInterceptor.ts, miscAPI.ts, settingConfigAPI.ts, userAPI.ts; ui:rest/queries/ docStoreQuery.ts; ui:utils/ ApplicationRoutesClassBase.ts, AuthProvider.util.ts, BootstrapRequestCache.ts, PersonaSessionUtils.ts, SwTokenStorageUtils.ts, ToastUtils.ts, UserDataUtils.ts, WebAnalyticsSessionUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthGuard.ts, ReauthRequiredError.ts, RefreshQueue.ts, types.ts
- 쓰는 스키마 (3): schema:configuration/ authenticationConfiguration.json; schema:entity/teams/ user.json; schema:settings/ settings.json

## BasicAuthContext.ts
- 이 파일을 씀 (6): ui:components/Auth/AppAuthenticators/ BasicAuthAuthenticator.tsx; ui:components/Auth/AuthProviders/ BasicAuthProvider.tsx; ui:pages/ForgotPassword/ ForgotPassword.component.tsx; ui:pages/LoginPage/ SignInPage.tsx; ui:pages/ResetPassword/ ResetPassword.component.tsx; ui:pages/SignUp/ BasicSignup.component.tsx
- 쓰는 스키마 (2): schema:auth/ passwordResetRequest.json, registrationRequest.json

## BasicAuthProvider.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ LazyAuthProviderWrappers.tsx
- 이 파일이 씀 (11): ui-core:components/application/toast/ toast-store.ts; ui:components/Auth/AuthProviders/ AuthProvider.tsx, BasicAuthContext.ts; ui:constants/ Auth.constants.ts, router.constants.ts; ui:rest/ auth-API.ts; ui:utils/ AuthProvider.util.ts, StringUtils.ts, SwTokenStorageUtils.ts, ToastUtils.ts, WebAnalyticsSessionUtils.ts
- 쓰는 스키마 (2): schema:auth/ passwordResetRequest.json, registrationRequest.json

## LazyAuthProviderWrappers.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ AuthProvider.tsx
- 이 파일이 씀 (3): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Auth/AuthProviders/ BasicAuthProvider.tsx, OktaAuthProvider.tsx

## OktaAuthProvider.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ LazyAuthProviderWrappers.tsx
- 이 파일이 씀 (4): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/ OktaCustomStorage.ts, SwTokenStorageUtils.ts
