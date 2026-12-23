# openmetadata-service/src/main/java/org/openmetadata/service/formatter/util

ChangeEvent 를 알림 메시지로 바꾸는 유틸. FormatterUtil 이 응답에서 변경 이벤트를 만들고 필드 변경 메시지를 포맷하며 FeedMessage 모델을 쓴다.

## FeedMessage.java
- 이 파일을 씀 (2): service:formatter/decorators/ FeedMessageDecorator.java; service:jdbi3/ FeedRepository.java

## FormatterUtil.java
- 이 파일을 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpChangeEventUtil.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:events/ ChangeEventHandler.java; service:events/subscription/ AlertsRuleEvaluator.java; service:formatter/entity/ DefaultEntityFormatter.java, EntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java; service:formatter/field/ DefaultFieldFormatter.java, FieldFormatter.java; service:jdbi3/ ColumnRepository.java, DataContractRepository.java, EntityRepository.java; service:tasks/ TaskWorkflowHandler.java; service:util/ FeedUtils.java
- 이 파일이 씀 (14): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/factory/ ParserFactory.java; service:formatter/field/ DefaultFieldFormatter.java; service:jdbi3/ TestCaseRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (12): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/ dataContractResult.json; schema:entity/feed/ thread.json; schema:tests/ basic.json, testCase.json; schema:type/ changeEvent.json, changeEventType.json, contractExecutionStatus.json, entityHistory.json, entityReference.json, include.json
