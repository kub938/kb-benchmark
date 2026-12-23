# openmetadata-service/src/main/java/org/openmetadata/service/util/jdbi

JDBI 설정과 DB 접근 보조. JdbiUtils가 JDBI를 구성하고 Bind* 어노테이션이 FQN, UUID, JSON 파라미터를 바인딩하며 AWS RDS, Azure 인증 제공자와 OMSqlLogger가 있다.

## AwsRdsDatabaseAuthenticationProvider.java
- 이 파일을 씀 (2): service:jdbi3/ HikariCPDataSourceFactory.java; service:util/jdbi/ DatabaseAuthenticationProviderFactory.java
- 이 파일이 씀 (2): service:util/jdbi/ DatabaseAuthenticationProvider.java, DatabaseAuthenticationProviderException.java

## AzureDatabaseAuthenticationProvider.java
- 이 파일을 씀 (1): service:util/jdbi/ DatabaseAuthenticationProviderFactory.java
- 이 파일이 씀 (2): service:util/jdbi/ DatabaseAuthenticationProvider.java, DatabaseAuthenticationProviderException.java

## BindConcat.java
- 이 파일을 씀 (1): service:jdbi3/ CollectionDAO.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## BindFQN.java
- 이 파일을 씀 (3): service:jdbi3/ CollectionDAO.java, EntityDAO.java, EntityTimeSeriesDAO.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## BindJson.java
- 이 파일을 씀 (6): service:jdbi3/ CollectionDAO.java, EntityDAO.java, EntityTimeSeriesDAO.java, IndexMappingVersionDAO.java, MigrationDAO.java; service:jobs/ JobDAO.java
- 이 파일이 씀 (1): service:util/ JsonStorageUtils.java

## BindJsonContains.java
- 이 파일을 씀 (2): service:jdbi3/ CollectionDAO.java; service:util/jdbi/ JsonContainsFilterFactory.java
- 이 파일이 씀 (1): service:util/jdbi/ JsonContainsFilterFactory.java

## BindListFQN.java
- 이 파일을 씀 (1): service:jdbi3/ CollectionDAO.java
- 이 파일이 씀 (1): service:util/ FullyQualifiedName.java

## BindUUID.java
- 이 파일을 씀 (3): service:jdbi3/ CollectionDAO.java, DeletionLockDAO.java, EntityDAO.java

## DatabaseAuthenticationProvider.java
- 이 파일을 씀 (3): service:util/jdbi/ AwsRdsDatabaseAuthenticationProvider.java, AzureDatabaseAuthenticationProvider.java, DatabaseAuthenticationProviderFactory.java

## DatabaseAuthenticationProviderException.java
- 이 파일을 씀 (2): service:util/jdbi/ AwsRdsDatabaseAuthenticationProvider.java, AzureDatabaseAuthenticationProvider.java

## DatabaseAuthenticationProviderFactory.java
- 이 파일을 씀 (2): service:util/ OpenMetadataOperations.java; service:util/jdbi/ JdbiUtils.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:util/jdbi/ AwsRdsDatabaseAuthenticationProvider.java, AzureDatabaseAuthenticationProvider.java, DatabaseAuthenticationProvider.java

## JdbiUtils.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:jdbi3/ EntityRepository.java, EntityTimeSeriesRepository.java, TestCaseResolutionStatusRepository.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): service:jdbi3/ HikariCPDataSourceFactory.java; service:jdbi3/locator/ ConnectionAwareAnnotationSqlLocator.java; service:util/ RestUtil.java; service:util/jdbi/ DatabaseAuthenticationProviderFactory.java, OMSqlLogger.java

## JsonContainsFilterFactory.java
- 이 파일을 씀 (1): service:util/jdbi/ BindJsonContains.java
- 이 파일이 씀 (1): service:util/jdbi/ BindJsonContains.java

## OMSqlLogger.java
- 이 파일을 씀 (1): service:util/jdbi/ JdbiUtils.java
- 이 파일이 씀 (1): service:monitoring/ RequestLatencyContext.java
