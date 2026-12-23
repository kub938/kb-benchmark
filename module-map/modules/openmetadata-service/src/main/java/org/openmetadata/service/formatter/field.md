# openmetadata-service/src/main/java/org/openmetadata/service/formatter/field

변경된 필드별 메시지 포매터. 설명, 소유자, 태그, 도메인, 팔로워, 커스텀 속성, 자산, 테스트 결과 변경을 추가, 수정, 삭제 문구로 바꾼다.

## AssetsFieldFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/feed/ assets.json, thread.json; schema:type/ entityHistory.json, entityReference.json

## CustomPropertiesFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (3): service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java
- 쓰는 스키마 (3): schema:entity/feed/ customProperty.json, thread.json; schema:type/ entityHistory.json

## DefaultFieldFormatter.java
- 이 파일을 씀 (11): service:audit/ AuditLogRepository.java; service:formatter/factory/ ParserFactory.java; service:formatter/field/ AssetsFieldFormatter.java, CustomPropertiesFormatter.java, DescriptionFormatter.java, DomainFormatter.java, FollowersFormatter.java, OwnerFormatter.java, TagFormatter.java, TestCaseResultFormatter.java; service:formatter/util/ FormatterUtil.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ FieldFormatter.java; service:formatter/util/ FormattedMessage.java, FormatterUtil.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/feed/ thread.json; schema:type/ entityHistory.json

## DescriptionFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (4): service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java
- 쓰는 스키마 (3): schema:entity/feed/ description.json, thread.json; schema:type/ entityHistory.json

## DomainFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/feed/ domain.json, thread.json; schema:type/ entityHistory.json, entityReference.json

## FieldFormatter.java
- 이 파일을 씀 (1): service:formatter/field/ DefaultFieldFormatter.java
- 이 파일이 씀 (3): service:formatter/decorators/ MessageDecorator.java; service:formatter/util/ FormatterUtil.java; service:resources/feeds/ MessageParser.java

## FollowersFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (3): service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## OwnerFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/feed/ owner.json, thread.json; schema:type/ entityHistory.json, entityReference.json

## TagFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/feed/ tag.json, thread.json; schema:type/ entityHistory.json, tagLabel.json

## TestCaseResultFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ EmailMessageDecorator.java, FeedMessageDecorator.java, MessageDecorator.java; service:formatter/field/ DefaultFieldFormatter.java; service:formatter/util/ FormattedMessage.java; service:jdbi3/ TestCaseResultRepository.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (7): schema:entity/feed/ testCaseResult.json, thread.json; schema:tests/ basic.json, testCase.json, testSuite.json; schema:type/ entityHistory.json, include.json
