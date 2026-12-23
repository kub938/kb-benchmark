# 영역: ui

UI 앱의 진입점 App, AppRoot 와 앱 전체가 공유하는 QueryClient 를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:
UI 앱의 진입점. App, AppRoot, index.tsx 와 앱 전체에서 쓰는 단일 QueryClient 인 queryClient 를 둔다.
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/Auth/AuthProviders, ui:utils/i18next, ui-core:components/application/toast
