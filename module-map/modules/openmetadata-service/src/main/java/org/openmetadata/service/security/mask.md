# openmetadata-service/src/main/java/org/openmetadata/service/security/mask

민감 정보(PII) 마스킹. PIIMasker 가 PII 태그가 붙은 컬럼의 샘플 데이터, 프로파일, 테스트 케이스, 쿼리 값을 권한 없는 사용자에게 가려 준다.

## PIIMasker.java
- 이 파일을 씀 (11): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java; service:aicontext/ ConceptContextCatalog.java; service:jdbi3/ ContainerRepository.java, EntityProfileRepository.java, SearchIndexRepository.java, TableRepository.java, TestCaseRepository.java, TopicRepository.java; service:resources/dqtests/ TestCaseResource.java; service:resources/query/ QueryResource.java; service:resources/teams/ UserResource.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ColumnUtil.java, TopicRepository.java; service:resources/feeds/ MessageParser.java; service:security/ Authorizer.java; service:util/ EntityUtil.java, FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:entity/data/ container.json, query.json, searchIndex.json, table.json, topic.json; schema:entity/teams/ user.json; schema:tests/ testCase.json; schema:type/ entityReference.json, include.json, schema.json, tagLabel.json
