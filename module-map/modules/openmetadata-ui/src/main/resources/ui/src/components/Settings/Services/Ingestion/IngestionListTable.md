# openmetadata-ui/src/main/resources/ui/src/components/Settings/Services/Ingestion/IngestionListTable

인제스천 파이프라인 표. IngestionListTable 컴포넌트가 ModifiedIngestionPipeline 목록의 상태, 스케줄, 동작 열을 그린다.

## IngestionListTable.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.tsx
- 이 파일이 씀 (6): ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.interface.ts; ui:enums/ common.enum.ts, service.enum.ts; ui:hooks/paging/ usePaging.ts
- 쓰는 스키마 (3): schema:api/services/ingestionPipelines/ createIngestionPipeline.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ paging.json

## IngestionListTable.tsx
- 이 파일을 씀 (2): ui:components/Settings/Services/Ingestion/IngestionPipelineList/ IngestionPipelineList.component.tsx; ui:components/Settings/Services/Ingestion/MetadataAgentsWidget/ MetadataAgentsWidget.tsx
- 이 파일이 씀 (26): ui-core:components/base/skeleton/ skeleton.tsx; ui:components/Settings/Services/Ingestion/ ingestion.interface.ts; ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.interface.ts; ui:components/Settings/Services/Ingestion/IngestionListTable/IngestionStatusCount/ IngestionStatusCount.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActions.tsx; ui:components/Settings/Services/Ingestion/IngestionRecentRun/ IngestionRecentRuns.component.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/common/Skeleton/CommonSkeletons/ControlElements/ ControlElements.component.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ constants.ts; ui:context/AirflowStatusProvider/ AirflowStatusProvider.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ common.enum.ts, permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ EntityNameUtils.ts, EntitySearchUtils.tsx, EntitySortUtils.ts, IngestionListTableUtils.tsx, IngestionUtils.tsx, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json
