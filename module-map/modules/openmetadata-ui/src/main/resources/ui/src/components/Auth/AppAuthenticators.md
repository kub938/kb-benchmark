# openmetadata-ui/src/main/resources/ui/src/components/Auth/AppAuthenticators

인증 방식별 Authenticator 컴포넌트 모음. Auth0, Basic, Msal, Oidc, Okta, GenericAuthenticator 와 이를 지연 로딩하는 LazyAuthenticators 가 있다.

## Auth0Authenticator.tsx
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx
- 이 파일이 씀 (7): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, AuthProvider.tsx; ui:utils/ AuthProvider.util.ts, SwTokenStorageUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts, types.ts

## BasicAuthAuthenticator.tsx
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx
- 이 파일이 씀 (8): ui:components/Auth/AuthProviders/ BasicAuthContext.ts; ui:components/common/Loader/ Loader.tsx; ui:hooks/ useApplicationStore.ts; ui:rest/ auth-API.ts; ui:utils/ AuthProvider.util.ts, SwTokenStorageUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, types.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## GenericAuthenticator.tsx
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx
- 이 파일이 씀 (11): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:constants/ Auth.constants.ts, constants.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ LoginAPI.ts; ui:utils/ AuthProvider.util.ts, HistoryUtils.ts, SwTokenStorageUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts, types.ts

## LazyAuthenticators.tsx
- 이 파일을 씀 (1): ui:components/Auth/AuthProviders/ AuthProvider.tsx
- 이 파일이 씀 (8): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, BasicAuthAuthenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:components/common/Loader/ Loader.tsx

## MsalAuthenticator.tsx
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx
- 이 파일이 씀 (8): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, AuthProvider.tsx; ui:components/common/Loader/ Loader.tsx; ui:utils/ AuthProvider.util.ts, isPlaywrightBuild.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts, types.ts

## OidcAuthenticator.tsx
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx
- 이 파일이 씀 (12): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, AuthProvider.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ constants.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:pages/LoginPage/ SignInPage.tsx; ui:utils/ SwTokenStorageUtils.ts, ToastUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts, types.ts

## OktaAuthenticator.tsx
- 이 파일을 씀 (1): ui:components/Auth/AppAuthenticators/ LazyAuthenticators.tsx
- 이 파일이 씀 (6): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts, AuthProvider.tsx; ui:utils/ SwTokenStorageUtils.ts; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts, types.ts
