# openmetadata-service/src/main/java/org/openmetadata/service/util/incidentSeverityClassifier

인시던트 심각도 분류기. IncidentSeverityClassifierInterface가 구현체를 만들고 LogisticRegressionIncidentSeverityClassifier가 softmax로 심각도를 예측한다.

## IncidentSeverityClassifierInterface.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:jdbi3/ TestCaseResolutionStatusRepository.java; service:util/incidentSeverityClassifier/ LogisticRegressionIncidentSeverityClassifier.java
- 이 파일이 씀 (2): service:util/incidentSeverityClassifier/ LogisticRegressionIncidentSeverityClassifier.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:tests/ testCaseResolutionStatus.json

## LogisticRegressionIncidentSeverityClassifier.java
- 이 파일을 씀 (1): service:util/incidentSeverityClassifier/ IncidentSeverityClassifierInterface.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/incidentSeverityClassifier/ IncidentSeverityClassifierInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (2): schema:tests/ testCaseResolutionStatus.json; schema:type/ tagLabel.json
