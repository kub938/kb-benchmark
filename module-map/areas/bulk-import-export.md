# 영역: bulk-import-export

CSV 로 엔티티를 일괄 가져오기, 내보내기, 수정하는 화면과 작업 진행 표시를 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/BulkEditEntity
엔티티 일괄 편집 화면. BulkEditEntity 가 데이터 그리드로 행을 고치고 BulkEditEntity.utils 가 작업 열 순서와 고정 열, 행 필터를 정한다.
- 파일 3개
- 이어진 모듈: ui-core:icons, ui:constants, ui:enums, ui:pages/EntityImport/BulkEntityImportPage

## ui:components/UploadFile
파일을 선택해 업로드하는 UploadFile 컴포넌트. UploadFileProps 로 속성을 받는다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/file-upload, ui:components/common/EntityImport, ui:components/common/Loader, ui:pages/EntityImport/BulkEntityImportPage

## ui:components/common/EntityImport
CSV 로 엔티티를 가져오는 EntityImport 컴포넌트. 파일 업로드와 가져오기 진행을 처리한다.
- 파일 2개
- 이어진 모듈: schema:type, ui:constants, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/common/EntityImport/CsvCellPreview
CSV 가져오기 미리보기에서 셀 값을 보여 주는 CsvCellPreview 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui-core:components/application/tag, ui:utils/CSV, ui-core:components/base/box

## ui:components/common/EntityImport/CsvJobsTray
CSV 가져오기와 내보내기 작업 목록을 보여 주는 CsvJobsTray 와 지연 로딩 컨테이너 CsvJobsTrayContainer. markCsvJobOwned 로 소유 작업을 기록한다.
- 파일 3개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui:enums, ui:components/AppRouter

## ui:components/common/EntityImport/CsvWorkflowHeader
CSV 가져오기 단계(CsvWorkflowStep)를 표시하는 CsvWorkflowHeader 컴포넌트.
- 파일 2개
- 이어진 모듈: ui-core:components/application/breadcrumbs, ui-core:components/application/progress-steps, ui-core:components/base/box, ui-core:components/foundations

## ui:components/common/EntityImport/ExpressionCodeCell
CSV 가져오기 표에서 표현식이나 코드 값을 CodeMirror 로 보여 주는 ExpressionCodeCell 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui-core:icons, ui:enums, ui-core:components/base/buttons

## ui:components/common/EntityImport/ImportStatus
CSV 가져오기 결과 상태(성공, 실패 등)를 표시하는 ImportStatus 컴포넌트.
- 파일 1개
- 이어진 모듈: ui-core:icons, schema:type, ui-core:components/base/badges, ui:components/BulkEditEntity

## ui:components/common/EntityImport/OperationCell
CSV 일괄 작업의 종류를 뱃지로 표시하는 OperationBadge 와 요약 OperationSummary. getOperationLabel 이 라벨을 만든다.
- 파일 2개
- 이어진 모듈: ui:components/BulkEditEntity, ui:pages/EntityImport/BulkEntityImportPage, ui:utils/CSV

## ui:pages/EntityImport/BulkEntityImportPage
CSV 일괄 가져오기·편집 페이지. BulkEntityImportPage 가 업로드(Step0), 편집 그리드(Step1), 결과(Step2) 단계와 진행 중인 가져오기 배너(ActiveImportBanner), 마법사 푸터(ImportWizardFooter)를 그린다.
- 파일 2개
- 이어진 모듈: ui-core:icons, ui:utils, ui:utils/CSV, ui:constants
