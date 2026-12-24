# openmetadata-ui/src/main/resources/ui/src/components/BulkEditEntity

엔티티 일괄 편집 화면. BulkEditEntity 가 데이터 그리드로 행을 고치고 BulkEditEntity.utils 가 작업 열 순서와 고정 열, 행 필터를 정한다.

## BulkEditEntity.component.tsx
- 이 파일을 씀 (1): ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx
- 이 파일이 씀 (31): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Edit01.tsx, Lock01.tsx, Plus.tsx, RefreshCcw01.tsx, Search.tsx, Trash01.tsx, XCircle.tsx; ui:components/BulkEditEntity/ BulkEditEntity.interface.ts, BulkEditEntity.utils.ts; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/common/Banner/ Banner.tsx; ui:components/common/DataGrid/ LazyDataGrid.tsx; ui:components/common/EmptyPlaceholder/ NoSearchResultsPlaceholder.tsx; ui:components/common/EntityImport/CsvWorkflowHeader/ CsvWorkflowHeader.component.tsx; ui:components/common/EntityImport/ImportStatus/ ImportStatus.component.tsx; ui:components/common/EntityImport/OperationCell/ OperationCell.component.tsx, OperationCell.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:constants/ BulkEdit.constants.ts, Export.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useFqn.ts; ui:utils/ useRequiredParams.ts; ui:utils/CSV/ EntityBulkEditConfigClassBase.ts, GridRowsUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx

## BulkEditEntity.interface.ts
- 이 파일을 씀 (1): ui:components/BulkEditEntity/ BulkEditEntity.component.tsx
- 이 파일이 씀 (4): ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:constants/ BulkImport.constant.ts; ui:enums/ entity.enum.ts; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.interface.ts
- 쓰는 스키마 (1): schema:type/ csvImportResult.json

## BulkEditEntity.utils.ts
- 이 파일을 씀 (2): ui:components/BulkEditEntity/ BulkEditEntity.component.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx
- 이 파일이 씀 (2): ui:constants/ BulkImport.constant.ts; ui:enums/ entity.enum.ts
