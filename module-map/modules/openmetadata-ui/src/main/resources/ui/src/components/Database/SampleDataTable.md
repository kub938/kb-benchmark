# openmetadata-ui/src/main/resources/ui/src/components/Database/SampleDataTable

테이블 샘플 데이터를 표로 보여주는 모듈. SampleDataTable 컴포넌트와 RowData 셀, CSV 내보내기용 buildSampleDataCSVContent 를 가진다.

## RowData.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData/ FailedTestCaseSampleData.component.tsx; ui:components/Database/SampleDataTable/ SampleDataTable.component.tsx
- 이 파일이 씀 (4): ui-core:components/foundations/ typography.tsx; ui:components/Database/SampleDataTable/ SampleData.interface.ts; ui:components/Modals/SchemaModal/ SchemaModal.tsx; ui:constants/ constants.ts

## SampleData.interface.ts
- 이 파일을 씀 (5): ui:components/DataQuality/IncidentManager/FailedTestCaseSampleData/ FailedTestCaseSampleData.component.tsx; ui:components/Database/SampleDataTable/ RowData.tsx, SampleDataTable.component.tsx, SampleDataTable.utils.ts; ui:components/Modals/SchemaModal/ SchemaModal.interface.ts
- 이 파일이 씀 (3): ui:components/common/Table/ Table.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts
- 쓰는 스키마 (2): schema:tests/ testCase.json; schema:type/ tableExecutionSource.json

## SampleDataTable.component.tsx
- 이 파일을 씀 (2): ui:utils/ ContainerDetailUtils.tsx, TableTabsUtils.tsx
- 이 파일이 씀 (26): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Download01.tsx, Trash01.tsx; ui:components/Database/SampleDataTable/ RowData.tsx, SampleData.interface.ts, SampleDataTable.utils.ts; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/Table/ TableV2.tsx; ui:components/observability/profiler/ExecutionSource/ ExecutionSource.tsx; ui:constants/ docs.constants.ts; ui:enums/ entity.enum.ts; ui:hoc/ withLoader.tsx; ui:hooks/ useApplicationStore.ts; ui:rest/ storageAPI.ts, tableAPI.ts; ui:utils/ EntityDisplayPureUtils.tsx, PermissionDerivation.ts, ToastUtils.ts; ui:utils/Export/ ExportUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ container.json, table.json

## SampleDataTable.utils.ts
- 이 파일을 씀 (1): ui:components/Database/SampleDataTable/ SampleDataTable.component.tsx
- 이 파일이 씀 (2): ui:components/Database/SampleDataTable/ SampleData.interface.ts; ui:utils/CSV/ CSVPureUtils.ts
