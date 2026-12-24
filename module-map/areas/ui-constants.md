# 영역: ui-constants

UI 전반에서 쓰는 상수 값과 설정 목록을 정의한 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:constants
UI 상수 모음. 고급 검색 드롭다운, 알림, 데이터 계약, 커스텀 속성, 컨텍스트 센터, 대시보드 위젯, 색상, 라우터 등 화면별 상수와 더미 데이터를 정의한다.
- 파일 105개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:utils, ui-core:icons, ui:enums, ui:rest

## ui:constants/common
폼 힌트 영역의 열 너비와 드로어 너비를 정하는 상수. FORM_HINT_COLUMN_WIDTH, FORM_WIDTH_WITH_HINT, FORM_DRAWER_WIDTH_WITH_HINT 등을 제공한다.
- 파일 1개
- 이어진 모듈: ui:components/DataQuality/CustomMetricForm, ui:components/common/atoms/drawer, ui:components/observability/Alerts

## ui:constants/discovery
지식 그래프 화면의 상수. 확대/축소 범위, 노드 크기, 패널 너비, 내보내기 형식과 RDF 노드 URI에서 엔티티 ID를 뽑는 정규식이 있다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(knowledge-graph.constants.ts); 이름은 그대로
- 이어진 모듈: ui:components/discovery/knowledge-graph, ui:components/OntologyExplorer, ui:hooks/discovery/knowledge-graph, ui:rest

## ui:constants/platform
페르소나 앱 레이아웃의 랜딩 페이지 옵션과 보기 모드 상수, 시스템 공지 목록의 쿼리 키, 페이지 크기, 상태 순서, 하위 경로 상수를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(systemAnnouncements.constants.ts); 없어진 이름: SYSTEM_ANNOUNCEMENT_PAGE_SIZES
- 이어진 모듈: ui:components/platform/settings/announcements/AnnouncementsNotificationSection, ui:hooks/platform, schema:entity/feed, schema:type
