# openmetadata-ui/src/main/resources/ui/src/pages/SignUp

회원가입 화면. SignUpPage 와 BasicSignup 폼, 계정 활성화 확인 화면 account-activation-confirmation 컴포넌트로 구성된다.

## BasicSignup.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ UnAuthenticatedAppRouter.tsx
- 이 파일이 씀 (6): ui:components/Auth/AuthProviders/ BasicAuthProvider.tsx; ui:components/Layout/CarouselLayout/ CarouselLayout.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:constants/ constants.ts, regex.constants.ts; ui:hooks/ useApplicationStore.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SignUpPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AppRouter.tsx, AuthenticatedRoutes.tsx
- 이 파일이 씀 (12): ui:components/Auth/AuthProviders/ AuthProvider.interface.ts; ui:components/Settings/Team/TeamsSelectable/ TeamsSelectable.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:constants/ constants.ts, router.constants.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ userAPI.ts; ui:utils/ AuthProvider.util.ts, ToastUtils.ts, UserDataUtils.ts; ui:utils/BrandData/ BrandClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json; schema:entity/ type.json

## account-activation-confirmation.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ UnAuthenticatedAppRouter.tsx
- 이 파일이 씀 (5): ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:constants/ constants.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ auth-API.ts; ui:utils/ ToastUtils.ts
