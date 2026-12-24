# openmetadata-ui/src/main/resources/ui/src/pages/LoginPage

로그인 페이지. SignInPage 가 로그인 화면을 그리고, 로그인 실패 시 서버가 넘긴 쿼리 파라미터로 오류 메시지를 보여 준다. LoginCarousel 과 자동 리디렉션 판단 함수(shouldAutoRedirectToProvider)가 있다.

## LoginCarousel.tsx
- 이 파일을 씀 (1): ui:components/Layout/CarouselLayout/ CarouselLayout.tsx
- 이 파일이 씀 (1): ui:constants/ LoginClassBase.ts

## SignInPage.tsx
- 이 파일을 씀 (2): ui:components/AppRouter/ UnAuthenticatedAppRouter.tsx; ui:components/Auth/AppAuthenticators/ OidcAuthenticator.tsx
- 이 파일이 씀 (18): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx, BasicAuthContext.ts; ui:components/Layout/CarouselLayout/ CarouselLayout.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/LoginButton/ LoginButton.tsx; ui:constants/ constants.ts, regex.constants.ts; ui:hooks/ useApplicationStore.ts; ui:pages/LoginPage/ SignInPage.utils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SignInPage.utils.ts
- 이 파일을 씀 (1): ui:pages/LoginPage/ SignInPage.tsx
