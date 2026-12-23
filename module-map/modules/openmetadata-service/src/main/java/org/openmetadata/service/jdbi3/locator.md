# openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/locator

DB 종류(MySQL, PostgreSQL)에 맞는 SQL 을 고르는 JDBI 어노테이션. ConnectionAwareAnnotationSqlLocator 와 ConnectionType 이 연결 종류별 쿼리를 찾는다.

## ConnectionAwareAnnotationSqlLocator.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:util/jdbi/ JdbiUtils.java
- 이 파일이 씀 (4): service:jdbi3/locator/ ConnectionAwareSqlBatch.java, ConnectionAwareSqlQuery.java, ConnectionAwareSqlUpdate.java, ConnectionType.java

## ConnectionAwareSqlBatch.java
- 이 파일을 씀 (8): service:jdbi3/ AccessControlDAOs.java, ActivityAuditDAOs.java, ClassificationTagDAOs.java, CoreRelationshipDAOs.java, EntityDAO.java, EventSubscriptionDAOs.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java, ConnectionAwareSqlBatchContainer.java
- 이 파일이 씀 (2): service:jdbi3/locator/ ConnectionAwareSqlBatchContainer.java, ConnectionType.java

## ConnectionAwareSqlBatchContainer.java
- 이 파일을 씀 (1): service:jdbi3/locator/ ConnectionAwareSqlBatch.java
- 이 파일이 씀 (1): service:jdbi3/locator/ ConnectionAwareSqlBatch.java

## ConnectionAwareSqlQuery.java
- 이 파일을 씀 (27): service:jdbi3/ AccessControlDAOs.java, ActivityAuditDAOs.java, ClassificationTagDAOs.java, CollectionDAO.java, CoreRelationshipDAOs.java, DataAssetServiceDAOs.java, EntityDAO.java, EntityDataDAOs.java, EntityTimeSeriesDAO.java, EventSubscriptionDAOs.java, FeedDAOs.java, GovernanceDAOs.java, KnowledgeAssetDAOs.java, MigrationDAO.java, OntologyConceptBindingDAO.java, OntologyReferenceDAO.java, OntologyReleaseDAO.java, OntologyStateDAO.java, RdfInfraDAOs.java, SearchReindexDAOs.java, SystemTokenDAOs.java, TimeSeriesDAOs.java, WorkflowDocStoreDAOs.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java, ConnectionAwareSqlQueryContainer.java; service:jobs/ JobDAO.java; service:security/credentials/ CredentialSourceDAO.java
- 이 파일이 씀 (2): service:jdbi3/locator/ ConnectionAwareSqlQueryContainer.java, ConnectionType.java

## ConnectionAwareSqlQueryContainer.java
- 이 파일을 씀 (1): service:jdbi3/locator/ ConnectionAwareSqlQuery.java
- 이 파일이 씀 (1): service:jdbi3/locator/ ConnectionAwareSqlQuery.java

## ConnectionAwareSqlUpdate.java
- 이 파일을 씀 (26): service:jdbi3/ AccessControlDAOs.java, ActivityAuditDAOs.java, AiGovernanceDAOs.java, ClassificationTagDAOs.java, CollectionDAO.java, CoreRelationshipDAOs.java, EntityDAO.java, EntityTimeSeriesDAO.java, EventSubscriptionDAOs.java, FeedDAOs.java, GovernanceDAOs.java, IndexMappingVersionDAO.java, KnowledgeAssetDAOs.java, MigrationDAO.java, OAuthDAOs.java, OntologyConceptBindingDAO.java, OntologyReleaseDAO.java, OntologyStateDAO.java, RdfInfraDAOs.java, SearchReindexDAOs.java, SystemTokenDAOs.java, TimeSeriesDAOs.java, WorkflowDocStoreDAOs.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java, ConnectionAwareSqlUpdateContainer.java; service:jobs/ JobDAO.java
- 이 파일이 씀 (2): service:jdbi3/locator/ ConnectionAwareSqlUpdateContainer.java, ConnectionType.java

## ConnectionAwareSqlUpdateContainer.java
- 이 파일을 씀 (1): service:jdbi3/locator/ ConnectionAwareSqlUpdate.java
- 이 파일이 씀 (1): service:jdbi3/locator/ ConnectionAwareSqlUpdate.java

## ConnectionType.java
- 이 파일을 씀 (88): service:/ OpenMetadataApplication.java; service:apps/scheduler/ AppScheduler.java; service:events/consumer/schedule/ EventSubscriptionScheduler.java; service:governance/workflows/ WorkflowHandler.java; service:jdbi3/ AccessControlDAOs.java, ActivityAuditDAOs.java, AiGovernanceDAOs.java, ClassificationTagDAOs.java, CollectionDAO.java, CoreRelationshipDAOs.java, DataAssetServiceDAOs.java, EntityDAO.java, EntityDataDAOs.java, EntityTimeSeriesDAO.java, EventSubscriptionDAOs.java, FeedDAOs.java, GovernanceDAOs.java, IndexMappingVersionDAO.java, KnowledgeAssetDAOs.java, MigrationDAO.java, OAuthDAOs.java, OntologyConceptBindingDAO.java, OntologyReferenceDAO.java, OntologyReleaseDAO.java, OntologyStateDAO.java, RdfInfraDAOs.java, SearchReindexDAOs.java, SystemTokenDAOs.java, TimeSeriesDAOs.java, WorkflowDocStoreDAOs.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java, ConnectionAwareSqlBatch.java, ConnectionAwareSqlQuery.java, ConnectionAwareSqlUpdate.java; service:jobs/ JobDAO.java; service:migration/api/ MigrationWorkflow.java; service:migration/mysql/v1100/ Migration.java; service:migration/mysql/v1104/ Migration.java; service:migration/mysql/v1110/ Migration.java; service:migration/mysql/v1115/ Migration.java; service:migration/mysql/v11210/ Migration.java; service:migration/mysql/v1125/ Migration.java; service:migration/mysql/v1129/ Migration.java; service:migration/mysql/v1130/ Migration.java; service:migration/mysql/v1133/ Migration.java; service:migration/mysql/v199/ Migration.java; service:migration/mysql/v200/ Migration.java; service:migration/mysql/v210/ Migration.java; service:migration/postgres/v1100/ Migration.java; service:migration/postgres/v1104/ Migration.java; service:migration/postgres/v1110/ Migration.java; service:migration/postgres/v1115/ Migration.java; service:migration/postgres/v11210/ Migration.java; service:migration/postgres/v1125/ Migration.java; service:migration/postgres/v1129/ Migration.java; service:migration/postgres/v1130/ Migration.java; service:migration/postgres/v1133/ Migration.java; service:migration/postgres/v199/ Migration.java; service:migration/postgres/v200/ Migration.java; service:migration/postgres/v210/ Migration.java; service:migration/utils/ FlywayMigrationFile.java, MigrationFile.java; service:migration/utils/v1100/ MigrationUtil.java; service:migration/utils/v1104/ MigrationUtil.java; service:migration/utils/v1110/ MigrationUtil.java; service:migration/utils/v1114/ MigrationUtil.java; service:migration/utils/v1115/ MigrationUtil.java; service:migration/utils/v11210/ MigrationUtil.java; service:migration/utils/v1125/ MigrationUtil.java; service:migration/utils/v1129/ MigrationUtil.java; service:migration/utils/v1130/ MigrationUtil.java; service:migration/utils/v1133/ MigrationUtil.java; service:migration/utils/v199/ MigrationUtil.java; service:migration/utils/v200/ MigrationUtil.java; service:migration/utils/v210/ ConversationMigration.java, ConversationReferenceMigration.java, CreationAuditMigration.java, CustomPropertyReferenceMigration.java, DataQualityDimensionMigration.java, DeltaLakeRetirementMigration.java, LifeCycleCreatedSentinelMigration.java, MigrationUtil.java, OntologyConceptBindingMigration.java, OntologyMigration.java; service:resources/databases/ DatasourceConfig.java; service:security/credentials/ CredentialSourceDAO.java; service:util/ ActivityStreamPartitionManager.java, OpenMetadataOperations.java
