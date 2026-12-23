# openmetadata-service/src/main/java/org/openmetadata/service/seeding

서버 시작 시 시드 데이터 적재 여부를 정하는 모듈. SeedDataGate 가 지문을 비교해 시드와 검색 템플릿 갱신 필요 여부를 판단하고 RequiredSeedRows 가 필수 행을 정의한다.

## RequiredSeedRows.java
- 이 파일을 씀 (2): service:jdbi3/ SystemRepository.java; service:seeding/ SeedDataGate.java

## SeedDataGate.java
- 이 파일을 씀 (23): service:/ Entity.java, OpenMetadataApplication.java; service:jdbi3/ EntityRepository.java, LearningResourceRepository.java, NotificationTemplateRepository.java; service:resources/ CollectionRegistry.java; service:resources/ai/ AIGovernanceFrameworkResource.java, AIGovernancePolicyResource.java, FrameworkSeedLoader.java, PolicySeedLoader.java; service:resources/analytics/ WebAnalyticEventResource.java; service:resources/bots/ BotResource.java; service:resources/datainsight/ DataInsightChartResource.java; service:resources/datainsight/system/ DataInsightSystemChartResource.java; service:resources/dqtests/ TestDefinitionResource.java; service:resources/glossary/ GlossaryTermResource.java; service:resources/services/connections/ TestConnectionDefinitionResource.java; service:resources/tags/ TagResource.java; service:resources/teams/ RoleResource.java; service:resources/types/ TypeResource.java; service:search/ GenericClient.java, SearchRepository.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/ StartupConfiguration.java; service:jdbi3/ SystemRepository.java; service:seeding/ RequiredSeedRows.java; service:util/ FullyQualifiedName.java; service:util/resourcepath/ ResourcePathResolver.java; service:util/resourcepath/providers/ NotificationTemplateResourcePathProvider.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, VersionUtils.java
- 쓰는 스키마 (3): schema:configuration/ startupChecksums.json; schema:email/ smtpSettings.json; schema:settings/ settings.json
