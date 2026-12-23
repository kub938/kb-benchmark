# openmetadata-service/src/main/java/org/openmetadata/service/config

서버 설정 클래스 모음. AlertingConfiguration, BulkOperationConfiguration, CacheConfiguration, S3Configuration, AzureConfiguration 과 웹 보안 헤더 설정 OMWebBundle 이 있다.

## AlertingConfiguration.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:events/consumer/ AlertingSettings.java

## AsyncOperationsConfiguration.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplicationConfig.java; service:rdf/ RdfUpdater.java; service:util/ AsyncService.java

## AzureConfiguration.java
- 이 파일을 씀 (2): service:attachments/ AzureAssetService.java; service:config/ ObjectStorageConfiguration.java

## BackgroundJobLimitsConfiguration.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:csv/ CsvAsyncJobManager.java

## BulkOperationConfiguration.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:jdbi3/ BulkExecutor.java

## CacheConfiguration.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java, OpenMetadataApplicationConfig.java; service:jdbi3/ EntityRepository.java; service:security/listaccess/ PolicyPushdownCache.java

## OMWebBundle.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/ OMWebConfiguration.java

## OMWebConfiguration.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java, OpenMetadataApplicationConfig.java; service:config/ OMWebBundle.java; service:exception/ OMErrorPageHandler.java; service:socket/ OpenMetadataAssetServlet.java
- 이 파일이 씀 (6): service:config/ PermissionPolicyHeaderFactory.java, ReferrerPolicyHeaderFactory.java; service:config/web/ CrossOriginEmbedderPolicyHeaderFactory.java, CrossOriginOpenerPolicyHeaderFactory.java, CrossOriginResourcePolicyHeaderFactory.java, WebConfiguration.java

## ObjectStorageConfiguration.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplicationConfig.java; service:attachments/ AssetServiceFactory.java; service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): service:config/ AzureConfiguration.java, S3Configuration.java

## PermissionPolicyHeaderFactory.java
- 이 파일을 씀 (1): service:config/ OMWebConfiguration.java
- 이 파일이 씀 (1): service:config/web/ HeaderFactory.java

## QoSConfiguration.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:monitoring/ JettyQoSIntegration.java

## ReferrerPolicyHeaderFactory.java
- 이 파일을 씀 (1): service:config/ OMWebConfiguration.java
- 이 파일이 씀 (1): service:config/web/ HeaderFactory.java

## S3Configuration.java
- 이 파일을 씀 (2): service:attachments/ S3AssetService.java; service:config/ ObjectStorageConfiguration.java

## StartupConfiguration.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:seeding/ SeedDataGate.java
