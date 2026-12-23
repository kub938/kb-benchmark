# 영역: ui-components-Modals

여러 화면에서 공용으로 쓰는 모달 컴포넌트 모음 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Modals
여러 모달에서 공통으로 쓰는 닫기 아이콘 CloseIcon 컴포넌트와 CloseIconInterface 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedPanel, ui:components/Entity/EntityVersionTimeLine

## ui:components/Modals/AnnouncementModal
공지(announcement) 추가·수정 모달. AnnouncementForm 이 제목, 날짜, 유형, 색, 설명을 입력받고 announcementFormUtils 가 길이와 날짜를 검증·변환한다.
- 파일 7개
- 이어진 모듈: schema:entity/feed, ui:components/platform/settings/announcements/SystemAnnouncementForm, ui:utils, ui-core:components/base/input

## ui:components/Modals/ChangeParentHierarchy
용어집 용어의 부모를 바꾸는 ChangeParentHierarchy 모달. 이동 결과는 MoveGlossaryTermWebsocketResponse 로 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ChangeParentHierarchy.component.tsx, ChangeParentHierarchy.interface.ts); 없어진 이름: MoveGlossaryTermWebsocketResponse
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/common/GlossaryTermPicker, ui-core:components/application/modals

## ui:components/Modals/ConfirmationModal
여러 페이지에서 삭제 등 작업 확인에 쓰는 ConfirmationModal 컴포넌트와 ConfirmationModalProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ConfirmationModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/ActivityFeed/Shared

## ui:components/Modals/DeployIngestionLoaderModal
수집(ingestion) 파이프라인 배포 중 진행 상태를 보여 주는 DeployIngestionLoaderModal 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DeployIngestionLoaderModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/foundations, ui:components/DataQuality/AddDataQualityTest, ui:components/Settings/Services/AddIngestion

## ui:components/Modals/EntityNameModal
엔티티 이름과 표시 이름을 수정하는 EntityNameModal. 추가 필드와 검증 규칙(EntityNameValidationRule)을 받을 수 있다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityNameModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/DisplayName, ui:components/common/EntityPageInfos/ManageButton, ui:components/Database/ColumnDetailPanel, ui:components/Database/SchemaTable

## ui:components/Modals/IconColorModal
엔티티의 아이콘과 색상을 선택하는 IconColorModal 컴포넌트와 IconColorModalProps 타입.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IconColorModal.interface.ts, IconColorModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui:components/common/IconPicker, schema:type, ui-core:components/application/modals

## ui:components/Modals/IngestionRunDetailsModal
수집 파이프라인 실행 하나의 상세 결과를 보여 주는 IngestionRunDetailsModal 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionRunDetailsModal.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/applications, schema:entity/services/ingestionPipelines, ui:components/common/Table, ui-core:components/application/modals

## ui:components/Modals/KillIngestionPipelineModal
실행 중인 수집 파이프라인을 중단할지 확인하는 KillIngestionPipelineModal 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(KillIngestionPipelineModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/foundations, ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions, ui:rest

## ui:components/Modals/ModalWithCustomProperty
커스텀 속성 값을 입력하고 수정하는 ModalWithCustomPropertyEditor 모달과 ExtensionDataProps 관련 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ModalWithCustomPropertyEditor.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils/CSV, ui:components/common/CustomPropertyTable, schema:entity, ui:utils

## ui:components/Modals/ModalWithFunctionEditor
함수 식을 편집하는 ModalWithFunctionEditor 모달 컴포넌트와 ModalWithFunctionEditorProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ModalWithFunctionEditor.interface.ts, ModalWithFunctionEditor.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui-core:components/application/modals, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Modals/ModalWithMarkdownEditor
마크다운 설명을 편집하는 ModalWithMarkdownEditor 모달 컴포넌트와 ModalWithMarkdownEditorProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ModalWithMarkdownEditor.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/RichTextEditor, ui:utils, ui-core:components/application/modals, ui-core:components/base/box

## ui:components/Modals/ModalWithQueryEditor
쿼리를 편집하는 ModalWithQueryEditor 모달 컴포넌트와 ModalWithQueryEditorProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ModalWithQueryEditor.interface.ts, ModalWithQueryEditor.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui-core:components/application/modals, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Modals/ProfileEditModal
사용자 프로필 정보를 수정하는 ProfileEditModal 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfileEditModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, schema:entity/teams, ui-core:components/application/modals, ui-core:components/base/form

## ui:components/Modals/SchemaModal
테이블 등의 스키마를 보여 주는 SchemaModal 컴포넌트와 SchemaModalProp 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SchemaModal.interface.ts, SchemaModal.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Database/SampleDataTable, ui:components/Database/SchemaEditor, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/Modals/StopScheduleRun
예약 실행을 중지할지 확인하는 StopScheduleRunModal 컴포넌트와 StopScheduleRunModalProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(StopScheduleRunModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Modals/StyleModal
태그와 용어 스타일(색, 아이콘)을 입력받는 StyleModal 의 속성 정의(StyleModalProps, StyleWithInput).
- 파일 1개
- 이어진 모듈: schema:type, ui:components/Modals/IconColorModal

## ui:components/Modals/TourEndModal
제품 투어가 끝났을 때 표시하는 TourEndModal 컴포넌트와 TourEndModalProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TourEndModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/base/grid, ui-core:components/foundations

## ui:components/Modals/UnsavedChangesModal
저장하지 않은 변경이 있을 때 나가기 전에 확인하는 UnsavedChangesModal 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UnsavedChangesModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Modals/WhatsNewModal/WhatsNewAlert
새 버전 소식(What's New)을 알리는 WhatsNewAlert 알림 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WhatsNewAlert.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card
