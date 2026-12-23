# openmetadata-ui/src/main/resources/ui/src/components/Settings/Services/Ingestion/IngestionListTable/PipelineActions

인제스천 파이프라인 행의 동작 버튼. PipelineActions 와 PipelineActionsDropdown 이 실행, 편집, 삭제, 배포, 중지 동작을 제공한다.

## PipelineActions.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActions.tsx
- 이 파일이 씀 (3): ui:components/Settings/Services/Ingestion/ ingestion.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ service.enum.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## PipelineActions.tsx
- 이 파일을 씀 (2): ui:components/DataQuality/TestSuite/TestSuitePipelineTab/ TestSuitePipelineTab.component.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/ IngestionListTable.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ Logs.tsx, Pause.tsx, Play.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActions.interface.ts, PipelineActionsDropdown.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useLogsModal.tsx
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ rule.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## PipelineActionsDropdown.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActionsDropdown.tsx
- 이 파일이 씀 (2): ui:components/Settings/Services/Ingestion/ ingestion.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## PipelineActionsDropdown.tsx
- 이 파일을 씀 (1): ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActions.tsx
- 이 파일이 씀 (15): ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ Deploy.tsx, DotsVertical.tsx, Edit01.tsx, RefreshCw01.tsx, RunProfiler.tsx, Trash01.tsx, XCircle.tsx; ui:components/Modals/KillIngestionPipelineModal/ KillIngestionPipelineModal.tsx; ui:components/Settings/Services/Ingestion/IngestionListTable/PipelineActions/ PipelineActionsDropdown.interface.ts; ui:utils/ EntityDisplayPureUtils.tsx, EntityNameUtils.ts, RouterUtils.ts, TestSuiteUtils.ts
- 쓰는 스키마 (2): schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json
