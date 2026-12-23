# openmetadata-service/src/main/java/org/openmetadata/service/resources/services/llm

LLM 서비스 REST API. LLMServiceResource 가 서비스의 목록·조회·생성·수정·삭제·팔로워와 테스트 연결 결과 추가를 처리하고 LLMServiceMapper 가 변환한다.

## LLMServiceMapper.java
- 이 파일을 씀 (1): service:resources/services/llm/ LLMServiceResource.java
- 이 파일이 씀 (1): service:mapper/ EntityMapper.java
- 쓰는 스키마 (2): schema:api/services/ createLLMService.json; schema:entity/services/ llmService.json

## LLMServiceResource.java
- 이 파일을 씀 (1): service:jdbi3/ LLMServiceRepository.java
- 이 파일이 씀 (11): service:/ Entity.java; service:jdbi3/ LLMServiceRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/services/ ServiceEntityResource.java; service:resources/services/llm/ LLMServiceMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (9): schema:api/data/ restoreEntity.json; schema:api/services/ createLLMService.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/services/ llmService.json, serviceType.json; schema:entity/services/connections/ testConnectionResult.json; schema:type/ changeEvent.json, entityHistory.json, include.json
