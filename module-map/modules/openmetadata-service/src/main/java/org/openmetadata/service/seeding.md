# openmetadata-service/src/main/java/org/openmetadata/service/seeding

시스템 필수 시드 데이터 관리. EssentialSeeds가 봇과 에이전트를 등록·점검하고 SeedDataGate가 시드 실행 여부와 지문을 정하며 EssentialSeedsStatus가 상태 점검 단계를 만든다.

## EssentialSeedReport.java
- 이 파일을 씀 (3): service:jdbi3/ SystemRepository.java; service:seeding/ EssentialSeeds.java, EssentialSeedsStatus.java

## EssentialSeeds.java
- 이 파일을 씀 (3): service:/ Entity.java; service:jdbi3/ SystemRepository.java; service:resources/bots/ BotResource.java
- 이 파일이 씀 (5): service:/ Entity.java; service:jdbi3/ EntityRepository.java; service:seeding/ EssentialSeedReport.java, SeedDataGate.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:type/ include.json

## EssentialSeedsStatus.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (1): service:seeding/ EssentialSeedReport.java
- 쓰는 스키마 (1): schema:system/ validationResponse.json

## RequiredSeedRows.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:seeding/ SeedDataGate.java

## SeedDataGate.java
- 이 파일을 씀 (25): service:/ Entity.java, OpenMetadataApplication.java; service:jdbi3/ EntityRepository.java, LearningResourceRepository.java, NotificationTemplateRepository.java; service:resources/ CollectionRegistry.java; service:resources/ai/ AIGovernanceFrameworkResource.java, AIGovernancePolicyResource.java, FrameworkSeedLoader.java, PolicySeedLoader.java; service:resources/analytics/ WebAnalyticEventResource.java; service:resources/bots/ BotResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/dqtests/ TestDefinitionResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/ontology/ RelationshipTypeResource.java; service:resources/services/connections/ TestConnectionDefinitionResource.java; service:resources/tags/ TagResource.java; service:resources/teams/ RoleResource.java; service:resources/types/ TypeResource.java; service:search/ GenericClient.java, SearchRepository.java; service:seeding/ EssentialSeeds.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/ StartupConfiguration.java; service:jdbi3/ SystemRepository.java; service:seeding/ RequiredSeedRows.java; service:util/ FullyQualifiedName.java; service:util/resourcepath/ ResourcePathResolver.java; service:util/resourcepath/providers/ NotificationTemplateResourcePathProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, VersionUtils.java
- 쓰는 스키마 (3): schema:configuration/ startupChecksums.json; schema:email/ smtpSettings.json; schema:settings/ settings.json
