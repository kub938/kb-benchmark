# openmetadata-service/src/main/java/org/openmetadata/service/formatter/entity

엔티티 유형별 변경 메시지 포매터. Ingestion pipeline, Pipeline, KPI, Query 의 변경과 결과를 사람이 읽을 문구로 바꾸는 format 이 있다.

## DefaultEntityFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (3): service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/util/ FormatterUtil.java
- 쓰는 스키마 (2): schema:entity/feed/ thread.json; schema:type/ entityHistory.json

## EntityFormatter.java
- 이 파일을 씀 (7): service:formatter/entity/ DefaultEntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java; service:formatter/factory/ ParserFactory.java; service:formatter/util/ FormatterUtil.java
- 이 파일이 씀 (2): service:formatter/decorators/ MessageDecorator.java; service:formatter/util/ FormatterUtil.java
- 쓰는 스키마 (2): schema:entity/feed/ thread.json; schema:type/ entityHistory.json

## IngestionPipelineFormatter.java
- 이 파일을 씀 (2): service:formatter/decorators/ MessageDecorator.java; service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/util/ FormatterUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/data/ dataContract.json; schema:entity/feed/ thread.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ entityHistory.json, entityReference.json, include.json

## KpiFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (5): service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/util/ FormatterUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (4): schema:dataInsight/kpi/ basic.json; schema:entity/feed/ thread.json; schema:type/ entityHistory.json, include.json

## PipelineFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (7): service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/util/ FormatterUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ pipeline.json; schema:entity/feed/ thread.json; schema:type/ entityHistory.json, include.json

## QueryFormatter.java
- 이 파일을 씀 (1): service:formatter/factory/ ParserFactory.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:formatter/decorators/ MessageDecorator.java; service:formatter/entity/ EntityFormatter.java; service:formatter/util/ FormatterUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ query.json; schema:entity/feed/ thread.json; schema:type/ entityHistory.json, entityReference.json, include.json
