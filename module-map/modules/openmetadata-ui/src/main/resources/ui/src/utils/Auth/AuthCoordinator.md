# openmetadata-ui/src/main/resources/ui/src/utils/Auth/AuthCoordinator

토큰 갱신을 조율하는 AuthCoordinator. CrossTabLock 으로 탭 간 잠금, ProactiveTimer, RefreshQueue, VisibilityWatcher, TypedEventBus 를 쓴다.

## AuthCoordinator.ts
- 이 파일을 씀 (10): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, BasicAuthAuthenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:hooks/ useApplicationStore.ts; ui:utils/ SseStreamUtils.ts; ui:utils/Auth/AuthCoordinator/ index.ts
- 이 파일이 씀 (8): ui:utils/ AuthProvider.util.ts, SwTokenStorageUtils.ts; ui:utils/Auth/AuthCoordinator/ CrossTabLock.ts, ProactiveTimer.ts, RefreshQueue.ts, VisibilityWatcher.ts, eventBus.ts, types.ts

## CrossTabLock.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## ProactiveTimer.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## RefreshQueue.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## VisibilityWatcher.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts

## eventBus.ts
- 이 파일을 씀 (1): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts
- 이 파일이 씀 (1): ui:utils/Auth/AuthCoordinator/ types.ts

## index.ts
- 이 파일을 씀 (1): ui:/ index.tsx
- 이 파일이 씀 (2): ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, types.ts

## types.ts
- 이 파일을 씀 (9): ui:components/Auth/AppAuthenticators/ Auth0Authenticator.tsx, BasicAuthAuthenticator.tsx, GenericAuthenticator.tsx, MsalAuthenticator.tsx, OidcAuthenticator.tsx, OktaAuthenticator.tsx; ui:utils/Auth/AuthCoordinator/ AuthCoordinator.ts, eventBus.ts, index.ts
