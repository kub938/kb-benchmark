# 영역: ui-context

권한, 규칙 적용, 전역 검색 등 앱 전역 상태를 공급하는 React 컨텍스트 제공자 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:context/ApplicationsProvider
설치된 애플리케이션 정보를 하위 컴포넌트에 전달하는 ApplicationsContext 와 useApplicationsProvider 훅.
- 파일 1개
- 이어진 모듈: ui:components/Settings/Applications/ApplicationsProvider, ui:hooks

## ui:context/AsyncDeleteProvider
비동기 삭제 작업의 진행과 웹소켓 응답을 추적하는 AsyncDeleteProvider 와 useAsyncDeleteProvider 훅.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AsyncDeleteProvider.interface.ts, AsyncDeleteProvider.tsx); 없어진 이름: AsyncDeleteResponse, AsyncDeleteWebsocketResponse, AsyncDeleteJob
- 이어진 모듈: ui:components/common/DeleteWidget, ui:interface/entity, ui:components/AppRouter, ui:components/NavBar

## ui:context/LimitsProvider
리소스 사용 한도와 배너 정보를 담는 useLimitStore 저장소. ResourceLimit, LimitConfig, BannerDetails 타입을 쓴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useLimitsStore.ts); 새 이름: useIsLimitReached; 없어진 이름: ResourceLimit, LimitConfig
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:components/discovery/personal-space/Profile/tabs/applications, ui:components/discovery/personal-space/Profile/tabs/bots, ui:components/AppContainer

## ui:context/RouteVisibilityProvider
RouteVisibilityProvider 가 현재 라우트가 화면에 보이는지 알려 주고, useIsRouteVisible 훅으로 읽는다.
- 파일 1개
- 이어진 모듈: ui:components/common/DocumentTitle, ui:components/common/atoms/compositions, ui:components/observability/IncidentManager/IncidentGroups, ui:components/platform/ai-shell/KeepAliveRoutes

## ui:context/TourProvider
제품 투어(온보딩 가이드) 상태를 React Context로 공유한다. TourContext 와 useTourProvider 훅으로 투어 진행 여부와 현재 단계를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TourProvider.tsx); 이름은 그대로
- 이어진 모듈: ui:enums, ui:components/AppBar, ui:components/AppRouter, ui:components/AppTour

## ui:context/UntitledUIThemeProvider
UI 테마(라이트/다크/시스템)와 브랜드 색상을 관리하는 ThemeProvider 와 useTheme 훅. applyThemeToRoot, applyBrandCssVars 로 루트 CSS 변수를 바꾼다.
- 파일 4개
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/preferences, ui:hooks, ui:components/AppRouter, ui:components/Entity/EntityLineage

## ui:context/WebSocketProvider
웹소켓 연결을 Context 로 제공하는 WebSocketContext 와 useWebSocketConnector 훅. 서버 알림과 실시간 이벤트 수신에 쓰인다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/DataAssets/AssetsSelectionModal, ui:components/Glossary/GlossaryTerms/tabs, ui:components/Modals/ChangeParentHierarchy
