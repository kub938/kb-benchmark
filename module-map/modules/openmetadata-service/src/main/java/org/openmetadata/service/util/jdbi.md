# openmetadata-service/src/main/java/org/openmetadata/service/util/jdbi

JDBI 설정과 DB 접근 보조. JdbiUtils 초기화, BindFQN, BindJson, BindUUID 등 바인더, AWS RDS·Azure 데이터베이스 인증 제공자, 느린 쿼리 로거 OMSqlLogger를 둔다.

## AwsRdsDatabaseAuthenticationProvider.java
- 이 파일을 씀 (2): service:jdbi3/ HikariCPDataSourceFactory.java; service:util/jdbi/ DatabaseAuthenticationProviderFactory.java
- 이 파일이 씀 (2): service:util/jdbi/ DatabaseAuthenticationProvider.java, DatabaseAuthenticationProviderException.java

## AzureDatabaseAuthenticationProvider.java
- 이 파일을 씀 (1): service:util/jdbi/ DatabaseAuthenticationProviderFactory.java
- 이 파일이 씀 (2): service:util/jdbi/ DatabaseAuthenticationProvider.java, DatabaseAuthenticationProviderException.java

## BindConcat.java
- 이 파일을 씀 (4): service:jdbi3/ ClassificationTagDAOs.java, CoreRelationshipDAOs.java, EntityDataDAOs.java, GovernanceDAOs.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## BindFQN.java
- 이 파일을 씀 (13): service:jdbi3/ AccessControlDAOs.java, AiGovernanceDAOs.java, ClassificationTagDAOs.java, CollectionDAO.java, CoreRelationshipDAOs.java, EntityDAO.java, EntityDataDAOs.java, EntityTimeSeriesDAO.java, FeedDAOs.java, IncidentOpenIntervalDAO.java, KnowledgeAssetDAOs.java, TimeSeriesDAOs.java, WorkflowDocStoreDAOs.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## BindJson.java
- 이 파일을 씀 (21): service:jdbi3/ AccessControlDAOs.java, ActivityAuditDAOs.java, AiGovernanceDAOs.java, ClassificationTagDAOs.java, CollectionDAO.java, CoreRelationshipDAOs.java, EntityDAO.java, EntityTimeSeriesDAO.java, EventSubscriptionDAOs.java, FeedDAOs.java, IndexMappingVersionDAO.java, KnowledgeAssetDAOs.java, MigrationDAO.java, OAuthDAOs.java, OntologyReleaseDAO.java, PipelineStatusTimeSeriesDAO.java, SearchReindexDAOs.java, SystemTokenDAOs.java, TimeSeriesDAOs.java, WorkflowDocStoreDAOs.java; service:jobs/ JobDAO.java
- 이 파일이 씀 (1): service:util/ JsonStorageUtils.java

## BindJsonContains.java
- 이 파일을 씀 (2): service:jdbi3/ TimeSeriesDAOs.java; service:util/jdbi/ JsonContainsFilterFactory.java
- 이 파일이 씀 (1): service:util/jdbi/ JsonContainsFilterFactory.java

## BindListFQN.java
- 이 파일을 씀 (3): service:jdbi3/ ClassificationTagDAOs.java, SystemTokenDAOs.java, TimeSeriesDAOs.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## BindUUID.java
- 이 파일을 씀 (14): service:jdbi3/ AccessControlDAOs.java, AiGovernanceDAOs.java, CoreRelationshipDAOs.java, DeletionLockDAO.java, EntityDAO.java, EntityDataDAOs.java, GovernanceDAOs.java, OntologyConceptBindingDAO.java, OntologyReferenceDAO.java, OntologyReleaseDAO.java, OntologyStateDAO.java, RdfInfraDAOs.java, SystemTokenDAOs.java, WorkflowDocStoreDAOs.java

## DatabaseAuthenticationProvider.java
- 이 파일을 씀 (3): service:util/jdbi/ AwsRdsDatabaseAuthenticationProvider.java, AzureDatabaseAuthenticationProvider.java, DatabaseAuthenticationProviderFactory.java

## DatabaseAuthenticationProviderException.java
- 이 파일을 씀 (2): service:util/jdbi/ AwsRdsDatabaseAuthenticationProvider.java, AzureDatabaseAuthenticationProvider.java

## DatabaseAuthenticationProviderFactory.java
- 이 파일을 씀 (2): service:util/ OpenMetadataOperations.java; service:util/jdbi/ JdbiUtils.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/jdbi/ AwsRdsDatabaseAuthenticationProvider.java, AzureDatabaseAuthenticationProvider.java, DatabaseAuthenticationProvider.java

## JdbiUtils.java
- 이 파일을 씀 (7): service:/ OpenMetadataApplication.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, TestCaseResolutionStatusRepository.java; service:resources/dqtests/ TestCaseResolutionStatusResource.java, TestCaseRowAuthorization.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (7): service:jdbi3/ HikariCPDataSourceFactory.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java; service:resources/settings/ SettingsSnapshotTransactionHandler.java; service:util/ RestUtil.java; service:util/jdbi/ DatabaseAuthenticationProviderFactory.java, LazySqlObjectFactory.java, OMSqlLogger.java

## JsonContainsFilterFactory.java
- 이 파일을 씀 (1): service:util/jdbi/ BindJsonContains.java
- 이 파일이 씀 (1): service:util/jdbi/ BindJsonContains.java

## LazyMethodHandlers.java
- 이 파일을 씀 (1): service:util/jdbi/ LazySqlObjectFactory.java
- 이 파일이 씀 (1): service:util/jdbi/ LazySqlObjectFactory.java

## LazySqlObjectFactory.java
- 이 파일을 씀 (2): service:util/jdbi/ JdbiUtils.java, LazyMethodHandlers.java
- 이 파일이 씀 (1): service:util/jdbi/ LazyMethodHandlers.java

## OMSqlLogger.java
- 이 파일을 씀 (1): service:util/jdbi/ JdbiUtils.java
- 이 파일이 씀 (3): service:jdbi3/ DeadlockRetry.java, TransactionRollbackTracker.java; service:monitoring/ RequestLatencyContext.java
