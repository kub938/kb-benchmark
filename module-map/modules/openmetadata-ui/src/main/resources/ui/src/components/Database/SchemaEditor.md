# openmetadata-ui/src/main/resources/ui/src/components/Database/SchemaEditor

SQL 등 스키마와 코드를 보여주고 편집하는 에디터. SchemaEditor 가 CodeEditor 를 감싸며 Mode 와 SchemaEditorProps 를 쓴다.

## CodeEditor.tsx
- 이 파일을 씀 (4): ui:components/DataQuality/AddDataQualityTest/components/ ParameterFields.tsx, ParameterForm.tsx; ui:components/TestLibrary/TestDefinitionForm/ TestDefinitionFormBody.tsx; ui:pages/TaskFormSettingsPage/ TaskFormSettingsPage.tsx
- 이 파일이 씀 (5): ui:components/Database/SchemaEditor/ SchemaEditor.interface.ts; ui:constants/ constants.ts; ui:enums/ codemirror.enum.ts; ui:hooks/ useClipBoard.ts; ui:utils/ SchemaEditor.utils.ts

## SchemaEditor.interface.ts
- 이 파일을 씀 (3): ui:components/Database/SchemaEditor/ CodeEditor.tsx, SchemaEditor.tsx; ui:components/Modals/SchemaModal/ SchemaModal.interface.ts
- 이 파일이 씀 (1): ui:enums/ codemirror.enum.ts

## SchemaEditor.tsx
- 이 파일을 씀 (27): ui:components/Alerts/AlertDetails/AlertRecentEventsTab/ AlertRecentEventsTab.tsx; ui:components/DataContract/AddDataContract/ AddDataContract.tsx; ui:components/DataContract/ContractYaml/ ContractYaml.component.tsx; ui:components/DataQuality/CustomMetricForm/ CustomMetricForm.component.tsx; ui:components/DataQuality/IncidentManager/SqlQueryTab/AddSqlQueryFormModal/ AddSqlQueryFormModal.component.tsx; ui:components/DataQuality/IncidentManager/TestCaseResultTab/ TestCaseResultTab.component.tsx; ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal/ ProfilerSettingsModal.tsx; ui:components/Database/SampleDataWithMessages/ MessageCard.tsx; ui:components/Database/StoredProcedureCodeCard/ StoredProcedureCodeCard.tsx; ui:components/Database/TableQueries/ QueryCard.tsx; ui:components/Domain/AddDomainForm/ AddDomainFormExtensionFields.tsx; ui:components/Entity/EntityInfoDrawer/ EdgeInfoDrawer.component.tsx; ui:components/Metric/MetricExpression/ MetricExpression.tsx; ui:components/Modals/ModalWithQueryEditor/ ModalWithQueryEditor.tsx; ui:components/Modals/SchemaModal/ SchemaModal.tsx; ui:components/Topic/TopicSchema/ TopicSchema.tsx; ui:components/common/CustomPropertyTable/ PropertyValue.tsx; ui:components/common/EntityImport/ExpressionCodeCell/ ExpressionCodeCell.component.tsx; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/CodeWidget/ CodeWidget.tsx; ui:components/common/Form/JSONSchema/JsonSchemaWidgets/ManifestJsonWidget/ ManifestJsonWidget.tsx; ui:components/common/MarkdownEditor/ markdownComponents.tsx; ui:components/common/QueryViewer/ QueryViewer.component.tsx; ui:pages/AddQueryPage/ AddQueryPage.component.tsx; ui:pages/CustomPropertiesPageV1/ CustomPropertiesPageV1.tsx; ui:pages/MetricsPage/AddMetricPage/ AddMetricPage.tsx; ui:utils/ DashboardDataModelUtils.tsx, EntitySummaryPanelUtils.tsx
- 이 파일이 씀 (5): ui:components/Database/SchemaEditor/ SchemaEditor.interface.ts; ui:constants/ constants.ts; ui:enums/ codemirror.enum.ts; ui:hooks/ useClipBoard.ts; ui:utils/ SchemaEditor.utils.ts
