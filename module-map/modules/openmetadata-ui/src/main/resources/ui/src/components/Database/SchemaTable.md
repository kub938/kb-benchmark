# openmetadata-ui/src/main/resources/ui/src/components/Database/SchemaTable

테이블의 컬럼 목록을 표로 보여주는 SchemaTable.component. 컬럼 설명과 태그 수정 값은 UpdatedColumnFieldData 로 다룬다.

## SchemaTable.component.tsx
- 이 파일을 씀 (2): ui:utils/ TableTabsUtils.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx
- 이 파일이 씀 (42): ui-core:components/base/input/ label.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Database/ColumnFilter/ ColumnFilter.component.tsx; ui:components/Database/SchemaTable/ SchemaTable.interface.ts; ui:components/Database/TableDescription/ TableDescription.component.tsx; ui:components/Database/TableTags/ TableTags.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx, EntityNameModal.interface.ts; ui:components/Modals/ModalWithMarkdownEditor/ ModalWithMarkdownEditor.tsx; ui:components/common/CopyLinkButton/ CopyLinkButton.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/ErrorWithPlaceholder/ FilterTablePlaceHolder.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/common/TestCaseStatusSummaryIndicator/ TestCaseStatusSummaryIndicator.component.tsx; ui:constants/ Table.constants.ts, TableKeys.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useFqn.ts, useFqnDeepLink.ts, usePubSub.ts, useScrollToElement.ts, useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ tableAPI.ts, testAPI.ts; ui:types/ taskSuggestion.ts; ui:utils/ EntityColumnUtils.tsx, EntityNameUtils.ts, EntityPureUtils.ts, EntitySearchUtils.tsx, FeedUtilsPure.ts, PermissionDerivation.ts, TableColumn.util.tsx, TablePureUtils.ts, TableUtils.tsx, ToastUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx; ui:utils/TableTags/ TableTags.utils.tsx
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:tests/ testCase.json; schema:type/ schema.json, tagLabel.json

## SchemaTable.interface.ts
- 이 파일을 씀 (2): ui:components/DataContract/ContractSchemaFormTab/ ContractScehmaFormTab.tsx; ui:components/Database/SchemaTable/ SchemaTable.component.tsx
- 쓰는 스키마 (1): schema:entity/data/ table.json
