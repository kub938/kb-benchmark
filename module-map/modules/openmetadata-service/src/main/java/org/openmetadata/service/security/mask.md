# openmetadata-service/src/main/java/org/openmetadata/service/security/mask

민감 정보 마스킹. PIIMasker 가 PII 컬럼의 샘플 데이터와 프로파일을 가리고 TestCaseSearchMasker 와 TestCaseAggregationMasker 가 권한 없는 사용자의 테스트 케이스 검색, 집계 결과를 가린다.

## PIIMasker.java
- 이 파일을 씀 (19): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ GetEntityTool.java; service:aicontext/ ConceptContextCatalog.java; service:audit/ AuditLogRepository.java; service:jdbi3/ AISkillRepository.java, ContainerRepository.java, EntityProfileRepository.java, SearchIndexRepository.java, TableRepository.java, TestCaseRepository.java, TopicRepository.java; service:ontology/ OntologyMappingHealthRules.java; service:rdf/ RdfQualityEvidence.java; service:resources/ai/ AISkillVisibility.java; service:resources/dqtests/ TestCaseResource.java, TestCaseResultResource.java; service:resources/events/subscription/ EventSubscriptionResource.java; service:resources/query/ QueryResource.java; service:resources/teams/ UserResource.java; service:security/mask/ TestCaseSearchMasker.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ ColumnUtil.java, TopicRepository.java; service:resources/feeds/ MessageParser.java; service:security/ Authorizer.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (14): schema:entity/data/ container.json, query.json, searchIndex.json, table.json, topic.json; schema:entity/teams/ user.json; schema:tests/ basic.json, testCase.json; schema:type/ changeEvent.json, entityHistory.json, entityReference.json, include.json, schema.json, tagLabel.json

## TestCaseAggregationMasker.java
- 이 파일을 씀 (1): service:security/mask/ TestCaseSearchMasker.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:resources/settings/ SettingsCache.java; service:search/ SearchRepository.java; service:security/mask/ TestCaseSearchMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ searchSettings.json; schema:search/ aggregationRequest.json; schema:settings/ settings.json; schema:tests/ basic.json

## TestCaseSearchMasker.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ SearchMetadataTool.java; service:resources/lineage/ LineageResource.java; service:resources/search/ SearchResource.java; service:security/mask/ TestCaseAggregationMasker.java
- 이 파일이 씀 (9): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ EntityTimeSeriesRepository.java; service:search/ SearchRepository.java; service:security/ Authorizer.java; service:security/mask/ PIIMasker.java, TestCaseAggregationMasker.java; service:security/policyevaluator/ SubjectContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:search/ aggregationRequest.json, searchRequest.json; schema:tests/ basic.json, testCase.json; schema:type/ include.json
