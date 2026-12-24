# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary

SDK 의 용어집 서비스 클라이언트. GlossaryService, GlossaryTermService 가 용어 관계 그래프(relationGraph)와 온톨로지 요약, 자산 조회를 호출한다.

## GlossaryService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Glossaries.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ GlossaryBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/data/ createGlossary.json; schema:entity/data/ glossary.json

## GlossaryTermRelationGraphOptions.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary/ GlossaryTermService.java

## GlossaryTermService.java
- 이 파일을 씀 (3): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ GlossaryTerms.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ GlossaryTermBuilder.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/glossary/ GlossaryTermRelationGraphOptions.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (9): schema:api/data/ createGlossaryTerm.json, glossaryTermRelationGraph.json, ontologyDataGraph.json, ontologySummary.json; schema:entity/data/ glossaryTerm.json; schema:type/ bulkCreateResult.json, entityReference.json, relationshipTypeUsage.json, termRelation.json
