# openmetadata-ui/src/main/resources/ui/src/utils/Auth/AuthCoordinator

인증 토큰 갱신을 조율하는 AuthCoordinator. CrossTabLock 으로 탭 간 잠금을, RefreshQueue, ProactiveTimer, ReauthGuard 로 갱신과 재인증을, VisibilityWatcher 로 탭 가시성을 다룬다.

## AuthCoordinator.ts
- 이 파일을 씀 (10): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, BasicAuthAuthenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/ SseStreamUtils.ts; ui:utils/Auth/AuthCoordinator/ index.ts
- 이 파일이 씀 (9): ui:utils/ AuthProvider.util.ts, SwTokenStorageUtils.ts; ui:utils/Auth/AuthCoordinator/ CrossTabLock.ts, ProactiveTimer.ts, ReauthGuard.ts, RefreshQueue.ts, VisibilityWatcher.ts, eventBus.ts, types.ts

## CrossTabLock.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## ProactiveTimer.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## ReauthGuard.ts
- 이 파일을 씀 (2): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts
- 이 파일이 씀 (2): ui:utils/ AuthProvider.util.ts, SwTokenStorageUtils.ts

## ReauthRequiredError.ts
- 이 파일을 씀 (10): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AppCallbacks/Auth0Callback/ Auth0Callback.tsx; ui:components/Auth/AppCallbacks/OktaCallback/ OktaCallback.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/Auth/AuthCoordinator/ index.ts

## RefreshQueue.ts
- 이 파일을 씀 (2): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## VisibilityWatcher.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## eventBus.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts
- 이 파일이 씀 (1): ui:utils/Auth/AuthCoordinator/ types.ts

## index.ts
- 이 파일을 씀 (1): ui:/ index.tsx
- 이 파일이 씀 (3): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, ReauthRequiredError.ts, types.ts

## types.ts
- 이 파일을 씀 (10): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, BasicAuthAuthenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, eventBus.ts, index.ts
