# openmetadata-service/src/main/java/org/openmetadata/service/formatter/decorators

알림 메시지를 대상별 형식으로 바꾸는 MessageDecorator 구현체. Slack, MS Teams, Google Chat, 이메일, 피드용 메시지를 만든다.

## EmailMessageDecorator.java
- 이 파일을 씀 (1): service:formatter/field/ TestCaseResultFormatter.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:apps/bundles/changeEvent/email/ EmailMessage.java; service:exception/ UnhandledServerException.java; service:formatter/decorators/ MessageDecorator.java, OutgoingMessage.java; service:util/ EntityUtil.java; service:util/email/ EmailUtil.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## FeedMessageDecorator.java
- 이 파일을 씀 (1): service:formatter/field/ TestCaseResultFormatter.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/util/ FeedMessage.java; service:util/ EntityUtil.java
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## GChatMessageDecorator.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/gchat/ GChatPublisher.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/changeEvent/gchat/ GChatMessage.java; service:exception/ UnhandledServerException.java; service:formatter/decorators/ MessageDecorator.java, OutgoingMessage.java; service:util/ EntityUtil.java; service:util/email/ EmailUtil.java
- 쓰는 스키마 (6): schema:tests/ basic.json, testCase.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json, tagLabel.json

## MSTeamsMessageDecorator.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/changeEvent/msteams/ TeamsMessage.java; service:exception/ UnhandledServerException.java; service:formatter/decorators/ MessageDecorator.java, OutgoingMessage.java; service:util/ EntityUtil.java; service:util/email/ EmailUtil.java
- 쓰는 스키마 (5): schema:tests/ testCase.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json, tagLabel.json

## MessageDecorator.java
- 이 파일을 씀 (28): service:apps/bundles/changeEvent/gchat/ GChatPublisher.java; service:apps/bundles/changeEvent/msteams/ MSTeamsPublisher.java; service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java; service:formatter/decorators/ EmailMessageDecorator.java, FeedMessageDecorator.java, GChatMessageDecorator.java, MSTeamsMessageDecorator.java, SlackMessageDecorator.java; service:formatter/entity/ DefaultEntityFormatter.java, EntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java; service:formatter/factory/ ParserFactory.java; service:formatter/field/ AssetsFieldFormatter.java, CustomPropertiesFormatter.java, DefaultFieldFormatter.java, DescriptionFormatter.java, DomainFormatter.java, FieldFormatter.java, FollowersFormatter.java, OwnerFormatter.java, TagFormatter.java, TestCaseResultFormatter.java; service:formatter/util/ ActivityMessageFormatter.java, FormatterUtil.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:events/subscription/ AlertsRuleEvaluator.java; service:exception/ UnhandledServerException.java; service:formatter/decorators/ OutgoingMessage.java; service:formatter/entity/ IngestionPipelineFormatter.java; service:formatter/util/ ActivityMessageFormatter.java, FormattedMessage.java; service:jdbi3/ TestCaseRepository.java, EntityRepository.java; service:resources/feeds/ MessageParser.java; service:util/ EntityUtil.java; service:util/branding/ MessageBrandingResolver.java, MessageBrandingProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:entity/feed/ conversation.json, conversationReply.json; schema:tests/ testCase.json; schema:type/ changeEvent.json, include.json

## OutgoingMessage.java
- 이 파일을 씀 (5): service:formatter/decorators/ EmailMessageDecorator.java, GChatMessageDecorator.java, MSTeamsMessageDecorator.java, MessageDecorator.java, SlackMessageDecorator.java

## SlackMessageDecorator.java
- 이 파일을 씀 (1): service:apps/bundles/changeEvent/slack/ SlackEventPublisher.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:apps/bundles/changeEvent/slack/ SlackMessage.java; service:exception/ UnhandledServerException.java; service:formatter/decorators/ MessageDecorator.java, OutgoingMessage.java; service:util/ EntityUtil.java; service:util/email/ EmailUtil.java
- 쓰는 스키마 (7): schema:tests/ basic.json, testCase.json; schema:type/ changeEvent.json, contractExecutionStatus.json, entityHistory.json, entityReference.json, tagLabel.json
