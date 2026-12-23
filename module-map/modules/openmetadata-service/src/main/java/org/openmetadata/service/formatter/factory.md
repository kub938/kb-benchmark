# openmetadata-service/src/main/java/org/openmetadata/service/formatter/factory

ParserFactory 가 엔티티 유형에 맞는 EntityFormatter 와 필드 포매터를 골라 돌려준다.

## ParserFactory.java
- 이 파일을 씀 (1): service:formatter/util/ FormatterUtil.java
- 이 파일이 씀 (18): service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ DefaultEntityFormatter.java, EntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java; service:formatter/field/ AssetsFieldFormatter.java, CustomPropertiesFormatter.java, DefaultFieldFormatter.java, DescriptionFormatter.java, DomainFormatter.java, FollowersFormatter.java, OwnerFormatter.java, TagFormatter.java, TestCaseResultFormatter.java; service:formatter/util/ FormattedMessage.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json
