# openmetadata-ui/src/main/resources/ui/src/utils/CSV

CSV 가져오기와 일괄 편집 유틸리티. 가져오기 결과 행 분류, 그리드 행 병합(mergeGridRows), 메트릭 일괄 편집 목록(fetchMetricBulkEditGrid), 컬럼 편집기 설정을 다룬다.

## CSV.utils.tsx
- 이 파일을 씀 (5): ui:components/Entity/EntityVersionTimeLine/BulkImportVersionSummary/ BulkImportVersionSummary.component.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.interface.ts, BulkEntityImportPage.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx, MetricBulkEditListing.ts
- 이 파일이 씀 (15): ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle02.tsx, ChevronDown.tsx, XCircle.tsx; ui:components/common/EntityImport/CsvCellPreview/ CsvCellPreview.component.tsx; ui:components/common/EntityImport/OperationCell/ OperationCell.interface.ts; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:constants/ char.constants.ts; ui:enums/ entity.enum.ts; ui:rest/ csvAPI.ts; ui:utils/CSV/ CSVPureUtils.ts, CSVUtilsClassBase.tsx, EntityBulkEditConfigClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/data/ metric.json; schema:type/ csvImportResult.json

## CSVPureUtils.ts
- 이 파일을 씀 (9): ui:components/Database/SampleDataTable/ SampleDataTable.utils.ts; ui:components/Entity/EntityVersionTimeLine/BulkImportVersionSummary/ BulkImportVersionSummary.component.tsx; ui:components/Modals/ModalWithCustomProperty/ ModalWithCustomPropertyEditor.component.tsx; ui:components/SettingsSso/SSOConfigurationForm/ SsoConfigurationFormArrayFieldTemplate.tsx; ui:components/common/Form/JSONSchema/JSONSchemaTemplate/ WorkflowArrayFieldTemplate.tsx; ui:components/common/FormBuilderV1/fields/ CoreArrayField.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:utils/CSV/ CSV.utils.tsx, CSVUtilsClassBase.tsx
- 이 파일이 씀 (6): ui:components/Modals/ModalWithCustomProperty/ ModalWithMarkdownEditor.interface.ts; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts; ui:constants/ CustomProperty.constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/customProperties/ complexTypes.json

## CSVUtilsClassBase.tsx
- 이 파일을 씀 (2): ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:utils/CSV/ CSV.utils.tsx
- 이 파일이 씀 (68): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:icons/ ArrowUpRight.tsx, Bold01.tsx, BookOpen02.tsx, Check.tsx, Code01.tsx, DataProduct.tsx, Globe02.tsx, Italic01.tsx, List.tsx, Plus.tsx, Search.tsx, Sliders02.tsx, Tag01.tsx, Type01.tsx, XClose.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Certification/ Certification.component.tsx; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.interface.ts, DataAssetAsyncSelectList.tsx; ui:components/Modals/ModalWithCustomProperty/ ModalWithCustomPropertyEditor.component.tsx, ModalWithMarkdownEditor.interface.ts; ui:components/Modals/ModalWithMarkdownEditor/ ModalWithMarkdownEditor.tsx; ui:components/Modals/SchemaModal/ SchemaModal.tsx; ui:components/common/ClassificationTagPicker/ ClassificationTagPicker.tsx; ui:components/common/DataGrid/ LazyDataGrid.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:components/common/EntityImport/CsvCellPreview/ CsvCellPreview.component.tsx; ui:components/common/EntityImport/ExpressionCodeCell/ ExpressionCodeCell.component.tsx; ui:components/common/FocusTrap/ FocusTrapWithContainer.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, GlossaryTermPicker.tsx; ui:components/common/InlineEdit/ InlineEdit.component.tsx; ui:components/common/KeyDownStopPropagationWrapper/ KeyDownStopPropagationWrapper.tsx; ui:components/common/TierCard/ TierCard.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/common/ValueRendererOnEditCell/ ValueRendererOnEditCell.tsx; ui:constants/ BulkImport.constant.ts, GlobalSettings.constants.ts, constants.ts; ui:enums/ codemirror.enum.ts, entity.enum.ts, search.enum.ts; ui:rest/ dataProductAPI.ts, domainAPI.ts, glossaryAPI.ts, metadataTypeAPI.ts, metricsAPI.ts, searchAPI.ts, tagAPI.ts; ui:utils/ APIUtils.ts, CustomProperty.utils.ts, EntityNameUtils.ts, Fqn.ts, GlobalSettingsUtils.tsx, RouterUtils.ts, SearchPureUtils.ts, SettingsModalLinkUtils.ts, StringUtils.ts, UserRoleUtils.ts; ui:utils/CSV/ CSV.utils.tsx, CSVPureUtils.ts, EntityBulkEditConfigClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/classification/ tag.json; schema:entity/data/ metric.json; schema:type/ tagLabel.json

## EntityBulkEditConfigClassBase.ts
- 이 파일을 씀 (5): ui:components/BulkEditEntity/ BulkEditEntity.component.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx; ui:utils/CSV/ CSV.utils.tsx, CSVUtilsClassBase.tsx, MetricBulkEditListing.ts
- 이 파일이 씀 (3): ui:enums/ entity.enum.ts; ui:rest/ csvAPI.ts; ui:utils/CSV/ MetricBulkEditListing.ts
- 쓰는 스키마 (1): schema:entity/data/ metric.json

## GridRowsUtils.ts
- 이 파일을 씀 (2): ui:components/BulkEditEntity/ BulkEditEntity.component.tsx; ui:hooks/ useGridEditController.ts

## MetricBulkEditListing.ts
- 이 파일을 씀 (1): ui:utils/CSV/ EntityBulkEditConfigClassBase.ts
- 이 파일이 씀 (3): ui:rest/ metricsAPI.ts; ui:utils/CSV/ CSV.utils.tsx, EntityBulkEditConfigClassBase.ts
- 쓰는 스키마 (2): schema:entity/data/ metric.json; schema:type/ include.json
