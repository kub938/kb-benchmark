# openmetadata-service/src/main/java/org/openmetadata/service/formatter/util

엔티티 변경 알림 메시지 서식. FormatterUtil 이 ChangeEvent 를 만들고 ActivityMessageFormatter, FormattedMessage 가 피드와 알림용 문구로 바꾼다.

## ActivityMessageFormatter.java
- 이 파일을 씀 (1): service:formatter/decorators/ MessageDecorator.java
- 이 파일이 씀 (7): service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/util/ FormattedMessage.java, FormatterUtil.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:entity/feed/ entityInfo.json, thread.json; schema:type/ changeEvent.json, entityReference.json

## FeedMessage.java
- 이 파일을 씀 (1): service:formatter/decorators/ FeedMessageDecorator.java

## FormattedMessage.java
- 이 파일을 씀 (19): service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ DefaultEntityFormatter.java, EntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java; service:formatter/factory/ ParserFactory.java; service:formatter/field/ AssetsFieldFormatter.java, CustomPropertiesFormatter.java, DefaultFieldFormatter.java, DescriptionFormatter.java, DomainFormatter.java, FollowersFormatter.java, OwnerFormatter.java, TagFormatter.java, TestCaseResultFormatter.java; service:formatter/util/ ActivityMessageFormatter.java, FormatterUtil.java
- 쓰는 스키마 (3): schema:entity/feed/ thread.json; schema:type/ entityHistory.json, entityReference.json

## FormatterUtil.java
- 이 파일을 씀 (17): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ McpChangeEventUtil.java; openmetadata-service/src/main/java/org/openmetadata/csv/ EntityCsv.java; service:events/ ChangeEventHandler.java; service:events/subscription/ AlertsRuleEvaluator.java; service:formatter/entity/ DefaultEntityFormatter.java, EntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java; service:formatter/field/ DefaultFieldFormatter.java, FieldFormatter.java; service:formatter/util/ ActivityMessageFormatter.java; service:jdbi3/ ColumnRepository.java, DataContractRepository.java, EntityRepository.java; service:tasks/ TaskWorkflowHandler.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/factory/ ParserFactory.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java; service:jdbi3/ TestCaseRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java, FullyQualifiedName.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, EntityTimeSeriesInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (13): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/ dataContractResult.json; schema:entity/feed/ conversation.json, conversationReply.json; schema:tests/ basic.json, testCase.json; schema:type/ changeEvent.json, changeEventType.json, contractExecutionStatus.json, entityHistory.json, entityReference.json, include.json
