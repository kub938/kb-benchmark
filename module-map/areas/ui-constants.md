# 영역: ui-constants

UI 전반에서 쓰는 상수 값과 설정 목록을 정의한 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:constants
UI 전역 상수 모음. 고급 검색 필터, 알림, 데이터 계약, 데이터 품질, 도메인, 컨텍스트 센터, 라우터 URL, 색상, 더미 데이터 등 기능별 상수 파일이 있다.
- 파일 101개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 33개 바뀜(AgentsStatusWidget.constant.ts, Alerts.constants.tsx, Assets.constants.ts, Auth.constants.ts, BlockEditor.constants.ts, CommentComposer.constants.ts 외 27개); 새 이름: ALERT_AI_DEFAULT_DOWNSTREAM_DEPTH, LINK_EXTENSION_OPTIONS, CONTEXT_FILE_ENTITY_TYPE, CONTEXT_FILE_FIELDS, MemoryExtractionAction, MEMORY_EXTRACTION_MENU_ITEM_KEY, MEMORY_EXTRACTION_ACTION_LABEL_KEYS, EXTRACTION_UNAVAILABLE_MESSAGE_KEYS, RETIRED_QUERY_REASON, MEMORY_STATUSES_AWAITING_DECISION, GRID_SIZE_COLUMNS, ODCS_EXPORT_VERSIONS 외 21개; 없어진 이름: ARCHIVE_PAGE_SIZE, MEMORIES_PER_PAGE, DEFAULT_PAGE_SIZE, TABLE_CARD_PAGE_SIZE, CUSTOM_PROPERTIES_DOCS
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
