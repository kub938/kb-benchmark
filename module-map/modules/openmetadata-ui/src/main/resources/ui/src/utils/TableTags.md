# openmetadata-ui/src/main/resources/ui/src/utils/TableTags

테이블 태그 컬럼 필터 유틸. getFilterTags, getAllTags 로 태그 필터 목록을 만들고 getFilteredTagsData 로 하위 children 까지 포함해 태그로 행을 걸러낸다.

## TableTags.utils.tsx
- 이 파일을 씀 (18): ui:components/APIEndpoint/APIEndpointSchema/ APIEndpointSchema.tsx; ui:components/Container/ContainerDataModel/ ContainerDataModel.tsx; ui:components/Dashboard/DashboardChartTable/ DashboardChartTable.tsx; ui:components/Dashboard/DataModel/DataModels/ModelTab/ ModelTab.component.tsx; ui:components/DataQuality/AddDataQualityTest/components/ transformTestCaseFormData.ts; ui:components/Database/Profiler/TableProfiler/ ColumnSummary.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/DriveService/File/FileColumnsTable/ FileColumnsTable.tsx; ui:components/DriveService/Worksheet/WorksheetColumnsTable/ WorksheetColumnsTable.tsx; ui:components/Entity/VersionTable/ VersionTable.component.tsx; ui:components/KnowledgeCenter/QuickLinkFormModal/ QuickLinkFormModal.tsx; ui:components/MlModel/MlModelVersion/ MlModelVersion.component.tsx; ui:components/Pipeline/PipelineTaskTab/ PipelineTaskTab.tsx; ui:components/Pipeline/PipelineVersion/ PipelineVersion.component.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:hooks/ useTreeTagFilter.ts; ui:pages/SearchIndexDetailsPage/SearchIndexFieldsTable/ SearchIndexFieldsTable.tsx
- 이 파일이 씀 (2): ui:components/Database/TableTags/ TableTags.interface.ts; ui:utils/ TablePureUtils.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json
