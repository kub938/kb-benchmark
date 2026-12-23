# openmetadata-ui/src/main/resources/ui/src/components/Database/SchemaTable

테이블 스키마 탭의 SchemaTable. 컬럼 목록을 표로 그리고 설명과 태그 수정, 컬럼 커스텀 속성 셀(ColumnCustomPropertyCell)을 제공한다.

## ColumnCustomPropertyCell.tsx
- 이 파일을 씀 (1): ui:components/Database/SchemaTable/ SchemaTable.component.tsx
- 이 파일이 씀 (10): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Edit01.tsx, Plus.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.utils.ts, CustomPropertyEditModal.tsx, CustomPropertyRenderers.ts; ui:constants/ constants.ts; ui:utils/ CustomProperty.utils.ts, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ customProperty.json

## SchemaTable.component.tsx
- 이 파일을 씀 (2): ui:utils/ TableTabsUtils.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx
- 이 파일이 씀 (56): ui-core:/ index.ts; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ label.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronCollapseVertical.tsx, Edit01.tsx, Sort.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Database/ColumnFilter/ ColumnFilter.component.tsx; ui:components/Database/SchemaTable/ ColumnCustomPropertyCell.tsx, SchemaTable.interface.ts; ui:components/Database/TableDescription/ TableDescription.component.tsx; ui:components/Database/TableTags/ TableTags.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx, EntityNameModal.interface.ts; ui:components/Modals/ModalWithMarkdownEditor/ ModalWithMarkdownEditor.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/EmptyPlaceholder/ NoSearchResultsPlaceholder.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/common/TestCaseStatusSummaryIndicator/ TestCaseStatusSummaryIndicator.component.tsx; ui:constants/ Table.constants.ts, TableKeys.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useFqn.ts, useFqnDeepLink.ts, usePubSub.ts, useScrollToElement.ts, useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ metadataTypeAPI.ts, tableAPI.ts, testAPI.ts; ui:types/ taskSuggestion.ts; ui:utils/ EntityColumnUtils.tsx, EntityNameUtils.ts, EntityPureUtils.ts, EntitySearchUtils.tsx, FeedUtilsPure.ts, PermissionDerivation.ts, RouterUtils.ts, TableColumn.util.tsx, TablePureUtils.ts, TableUtils.tsx, ToastUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx; ui:utils/TableTags/ TableTags.utils.tsx; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (7): schema:api/configuration/ appConfiguration.json; schema:entity/ type.json; schema:entity/data/ table.json; schema:tests/ testCase.json; schema:type/ customProperty.json, schema.json, tagLabel.json

## SchemaTable.interface.ts
- 이 파일을 씀 (1): ui:components/Database/SchemaTable/ SchemaTable.component.tsx
- 쓰는 스키마 (1): schema:entity/data/ table.json
