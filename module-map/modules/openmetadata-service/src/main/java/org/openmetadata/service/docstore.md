# openmetadata-service/src/main/java/org/openmetadata/service/docstore

문서 저장소 보조 클래스. PersonaLayoutDocument 가 페르소나별 UI 레이아웃 문서 이름과 배정 대상을 다루고, PrivateDocumentType 이 비공개 문서 유형을 구분한다.

## PersonaLayoutDocument.java
- 이 파일을 씀 (1): service:resources/docstore/ DocStoreResource.java
- 이 파일이 씀 (5): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:security/ DefaultAuthorizer.java; service:security/policyevaluator/ SubjectContext.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:type/ entityReference.json, include.json

## PrivateDocumentType.java
- 이 파일을 씀 (3): service:jdbi3/ WorkflowDocStoreDAOs.java; service:rdf/ SavedSparqlQueryDocumentCodec.java; service:resources/docstore/ DocStoreResource.java
- 쓰는 스키마 (1): schema:entity/docStore/ document.json
