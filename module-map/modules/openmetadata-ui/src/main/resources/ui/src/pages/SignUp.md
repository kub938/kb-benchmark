# openmetadata-ui/src/main/resources/ui/src/pages/SignUp

회원가입 화면 모음. BasicSignup.component 는 기본 인증 가입 폼, SignUpPage 는 가입 페이지, account-activation-confirmation 은 계정 활성화 확인 화면이다.

## BasicSignup.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ UnAuthenticatedAppRouter.tsx
- 이 파일이 씀 (13): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Auth/AuthProviders/ BasicAuthContext.ts; ui:components/Layout/CarouselLayout/ CarouselLayout.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:constants/ constants.ts, regex.constants.ts; ui:hooks/ useApplicationStore.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SignUpPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ AppRouter.tsx, AuthenticatedRoutes.tsx
- 이 파일이 씀 (18): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Settings/Team/TeamsSelectable/ TeamsSelectable.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:constants/ constants.ts, router.constants.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ userAPI.ts; ui:utils/ AuthProvider.util.ts, ToastUtils.ts, UserDataUtils.ts; ui:utils/BrandData/ BrandClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json; schema:entity/ type.json

## account-activation-confirmation.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ UnAuthenticatedAppRouter.tsx
- 이 파일이 씀 (9): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:constants/ constants.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:rest/ auth-API.ts; ui:utils/ ToastUtils.ts
