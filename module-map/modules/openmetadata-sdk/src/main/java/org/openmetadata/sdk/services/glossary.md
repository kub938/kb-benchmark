# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary

SDK의 용어집 클라이언트. GlossaryService 와 GlossaryTermService 가 용어집·용어를 만들고, 용어 간 관계 추가·삭제와 relationGraph 조회를 제공한다.

## GlossaryService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Glossaries.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ GlossaryBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createGlossary.json; schema:entity/data/ glossary.json

## GlossaryTermService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ GlossaryTerms.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ GlossaryTermBuilder.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (4): schema:api/data/ createGlossaryTerm.json; schema:entity/data/ glossaryTerm.json; schema:type/ entityReference.json, termRelation.json
