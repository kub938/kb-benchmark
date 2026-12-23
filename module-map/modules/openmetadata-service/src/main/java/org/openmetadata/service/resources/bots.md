# openmetadata-service/src/main/java/org/openmetadata/service/resources/bots

봇 계정 REST API. BotResource 가 봇의 목록·조회·생성·수정·삭제를 처리하고, BotMapper 가 봇과 연결된 사용자 관계를 확인해 엔티티로 변환한다.

## BotMapper.java
- 이 파일을 씀 (1): service:resources/bots/ BotResource.java
- 이 파일이 씀 (8): service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:jdbi3/ BotRepository.java, CollectionDAO.java, EntityRepository.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (5): schema:api/ createBot.json; schema:entity/ bot.json; schema:entity/teams/ user.json; schema:type/ entityRelationship.json, include.json

## BotResource.java
- 이 파일을 씀 (1): service:jdbi3/ BotRepository.java
- 이 파일이 씀 (20): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ BotRepository.java, ListFilter.java, UserRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/bots/ BotMapper.java; service:security/ Authorizer.java, IdentityEndpoint.java, SecurityUtil.java; service:security/auth/ SecurityConfigurationManager.java; service:seeding/ EssentialSeeds.java, SeedDataGate.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, ResultList.java
- 쓰는 스키마 (9): schema:api/ createBot.json; schema:api/data/ restoreEntity.json; schema:configuration/ authorizerConfiguration.json; schema:entity/ bot.json; schema:entity/teams/ role.json, user.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ botsAPI.ts
