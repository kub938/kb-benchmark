# 영역: ui

UI 앱의 진입점 App, AppRoot 와 앱 전체가 공유하는 QueryClient 를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:
메인 UI 앱의 진입점. App.tsx, AppRoot.tsx, index.tsx와 react-query 클라이언트 queryClient, 인증 silent 콜백 진입 파일이 있다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AppRoot.tsx, queryClient.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:utils/i18next, ui:components/Auth/AuthProviders, ui:components/ContextCenter/CreateMemoryModal
