# openmetadata-service/src/main/java/org/openmetadata/service/alerting/content/preview

알림 템플릿 미리보기용 가짜 이벤트. MockChangeEventFactory, MockChangeEventRegistry 가 EntityFixtureLoader 로 읽은 픽스처에 시나리오를 적용해 ChangeEvent 를 만든다.

## EntityFixtureLoader.java
- 이 파일을 씀 (2): service:alerting/ TemplatePreview.java; service:alerting/content/preview/ MockChangeEventRegistry.java

## MockChangeEventFactory.java
- 이 파일을 씀 (1): service:alerting/ TemplatePreview.java
- 이 파일이 씀 (2): service:alerting/content/preview/ MockChangeEventRegistry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## MockChangeEventRegistry.java
- 이 파일을 씀 (2): service:alerting/ TemplatePreview.java; service:alerting/content/preview/ MockChangeEventFactory.java
- 이 파일이 씀 (1): service:alerting/content/preview/ EntityFixtureLoader.java
- 쓰는 스키마 (3): schema:type/ changeEvent.json, changeEventType.json, entityHistory.json
