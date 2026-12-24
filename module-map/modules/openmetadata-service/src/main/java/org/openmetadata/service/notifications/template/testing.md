# openmetadata-service/src/main/java/org/openmetadata/service/notifications/template/testing

알림 템플릿 테스트용 모의 데이터. EntityFixtureLoader 가 엔티티 픽스처를 읽고 MockChangeEventFactory 와 MockChangeEventRegistry 가 시나리오별 ChangeEvent 를 만든다.

## EntityFixtureLoader.java
- 이 파일을 씀 (2): service:jdbi3/ NotificationTemplateRepository.java; service:notifications/template/testing/ MockChangeEventRegistry.java

## MockChangeEventFactory.java
- 이 파일을 씀 (1): service:jdbi3/ NotificationTemplateRepository.java
- 이 파일이 씀 (2): service:notifications/template/testing/ MockChangeEventRegistry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:type/ changeEvent.json, changeEventType.json

## MockChangeEventRegistry.java
- 이 파일을 씀 (2): service:jdbi3/ NotificationTemplateRepository.java; service:notifications/template/testing/ MockChangeEventFactory.java
- 이 파일이 씀 (1): service:notifications/template/testing/ EntityFixtureLoader.java
- 쓰는 스키마 (3): schema:type/ changeEvent.json, changeEventType.json, entityHistory.json
