# 영역: ui-context

권한, 규칙 적용, 전역 검색 등 앱 전역 상태를 공급하는 React 컨텍스트 제공자 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:context/AntDConfigProvider
Ant Design 테마 설정을 앱 전체에 적용하는 AntDConfigProvider 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:, ui:constants, ui:hooks, ui:styles

## ui:context/AsyncDeleteProvider
비동기 삭제 작업의 진행과 웹소켓 응답을 추적하는 AsyncDeleteProvider 와 useAsyncDeleteProvider 훅.
- 파일 2개
- 이어진 모듈: ui:components/common/DeleteWidget, ui:components/NavBar, ui:rest, ui:components/AppRouter

## ui:context/LimitsProvider
리소스 사용 한도와 배너 정보를 담는 useLimitStore 저장소. ResourceLimit, LimitConfig, BannerDetails 타입을 쓴다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/AddDataQualityTest/components, ui:rest, ui:components/AppContainer, ui:components/DataQuality/AddDataQualityTest

## ui:context/LineageProvider
리니지 그래프의 노드, 엣지, 시간 범위, 보기 모드 상태를 제공하는 LineageProvider 와 useLineageProvider 훅.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Entity/EntityLineage, ui:hooks, ui:components/Lineage

## ui:context/TourProvider
제품 투어(온보딩 가이드) 상태를 React Context로 공유한다. TourContext 와 useTourProvider 훅으로 투어 진행 여부와 현재 단계를 제공한다.
- 파일 1개
- 이어진 모듈: ui:enums, ui:components/AppBar, ui:components/AppRouter, ui:components/AppTour

## ui:context/UntitledUIThemeProvider
UntitledUI 테마(라이트/다크, 브랜드 색상)를 관리하는 ThemeProvider 와 useTheme 훅. 다크 모드 클래스를 루트 요소에 적용한다.
- 파일 2개
- 이어진 모듈: ui:components/AppRouter, ui:hooks

## ui:context/WebSocketProvider
웹소켓 연결을 Context 로 제공하는 WebSocketContext 와 useWebSocketConnector 훅. 서버 알림과 실시간 이벤트 수신에 쓰인다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/DataAssets/AssetsSelectionModal, ui:components/Modals/ChangeParentHierarchy, ui:components/NavBar
