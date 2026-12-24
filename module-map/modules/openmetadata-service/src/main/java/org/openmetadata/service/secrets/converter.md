# openmetadata-service/src/main/java/org/openmetadata/service/secrets/converter

서비스 연결 설정의 비밀 값 처리용 변환기. ClassConverterFactory 가 서비스 종류별 ConnectionClassConverter(Mysql, BigQuery, Databricks 등)를 골라 구체 클래스로 바꾼다.

## AirbyteConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/pipeline/ airbyteConnection.json; schema:entity/services/connections/pipeline/airbyte/ basicAuth.json, oauthClientAuth.json

## AirflowConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/services/connections/database/ mssqlConnection.json, mysqlConnection.json, postgresConnection.json, sqliteConnection.json; schema:entity/services/connections/pipeline/ airflowConnection.json, backendConnection.json; schema:entity/utils/ airflowRestApiConnection.json

## AirflowRestApiConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/utils/ airflowRestApiConnection.json; schema:entity/utils/common/ accessTokenConfig.json, basicAuthConfig.json, gcpCredentialsConfig.json, mwaaAuthConfig.json; schema:security/credentials/ awsCredentials.json, gcpCredentials.json

## BigQueryConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ bigQueryConnection.json; schema:security/credentials/ gcpCredentials.json

## BigTableConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ bigTableConnection.json; schema:security/credentials/ gcpCredentials.json

## CassandraConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ cassandraConnection.json; schema:entity/services/connections/database/cassandra/ cloudConfig.json; schema:entity/services/connections/database/common/ basicAuth.json; schema:security/ssl/ validateSSLClientConfig.json

## ClassConverter.java
- 이 파일을 씀 (66): service:resources/automations/ WorkflowResource.java; service:secrets/ SecretsManager.java, SecretsUtil.java; service:secrets/converter/ AirbyteConnectionClassConverter.java, AirflowConnectionClassConverter.java, AirflowRestApiConnectionClassConverter.java, BigQueryConnectionClassConverter.java, BigTableConnectionClassConverter.java, CassandraConnectionClassConverter.java, ClassConverterFactory.java, ClickzettaConnectionClassConverter.java, CockroachConnectionClassConverter.java, DatabricksConnectionClassConverter.java, DatalakeConnectionClassConverter.java, DbtGCSConfigClassConverter.java, DbtPipelineClassConverter.java, DefaultConnectionClassConverter.java, DorisConnectionClassConverter.java, DremioConnectionClassConverter.java, ElasticSearchConnectionClassConverter.java, GCPConfigClassConverter.java, GcpConnectionClassConverter.java, GcpCredentialsClassConverter.java, GoogleDriveConnectionClassConverter.java, GreenplumConnectionClassConverter.java, HiveConnectionClassConverter.java, LookerConnectionClassConverter.java, MatillionConnectionClassConverter.java, MicrosoftFabricConnectionClassConverter.java, MssqlConnectionClassConverter.java, MulesoftConnectionClassConverter.java, MysqlConnectionClassConverter.java, NatsBrokerConfigClassConverter.java, NestedConfigClassConverter.java, NifiConnectionClassConverter.java, OpenLineageConnectionClassConverter.java, OpenSearchConnectionClassConverter.java, PostgresConnectionClassConverter.java, PrefectConnectionClassConverter.java, PubSubConnectionClassConverter.java, PurviewConnectionClassConverter.java, RangerConnectionClassConverter.java, RedshiftConnectionClassConverter.java, SSOAuthMechanismClassConverter.java, SalesforceConnectorClassConverter.java, SapHanaConnectionClassConverter.java, SsisConnectionClassConverter.java, StarRocksConnectionClassConverter.java, StorageMetadataGCSConfigClassConverter.java, StorageServiceMetadataPipelineClassConverter.java, SupersetConnectionClassConverter.java, TableauConnectionClassConverter.java, TestServiceConnectionRequestClassConverter.java, TestSparkEngineConnectionRequestClassConverter.java, TestSuitePipelineClassConverter.java, ThoughtSpotConnectionClassConverter.java, TimescaleConnectionClassConverter.java, TrinoConnectionClassConverter.java, UnityCatalogConnectionClassConverter.java, VertexAIConnectionClassConverter.java, WherescapeConnectionClassConverter.java, WorkflowClassConverter.java, UnmatchedOptions.java; service:secrets/masker/ PasswordEntityMasker.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java
- 이 파일이 씀 (4): service:exception/ ReflectionException.java; service:secrets/converter/ ClassConverterFactory.java, UnmatchedOptions.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ClassConverterFactory.java
- 이 파일을 씀 (11): service:resources/automations/ WorkflowResource.java; service:secrets/ SecretsManager.java, SecretsUtil.java; service:secrets/converter/ ClassConverter.java, TestServiceConnectionRequestClassConverter.java, TestSuitePipelineClassConverter.java, UnmatchedOptions.java, WorkflowClassConverter.java; service:secrets/masker/ PasswordEntityMasker.java; service:util/ AuthenticationMechanismBuilder.java, IngestionPipelineBuilder.java
- 이 파일이 씀 (58): service:secrets/converter/ AirbyteConnectionClassConverter.java, AirflowConnectionClassConverter.java, AirflowRestApiConnectionClassConverter.java, BigQueryConnectionClassConverter.java, BigTableConnectionClassConverter.java, CassandraConnectionClassConverter.java, ClassConverter.java, ClickzettaConnectionClassConverter.java, CockroachConnectionClassConverter.java, DatabricksConnectionClassConverter.java, DatalakeConnectionClassConverter.java, DbtGCSConfigClassConverter.java, DbtPipelineClassConverter.java, DefaultConnectionClassConverter.java, DremioConnectionClassConverter.java, ElasticSearchConnectionClassConverter.java, GCPConfigClassConverter.java, GcpConnectionClassConverter.java, GcpCredentialsClassConverter.java, GoogleDriveConnectionClassConverter.java, GreenplumConnectionClassConverter.java, HiveConnectionClassConverter.java, LookerConnectionClassConverter.java, MatillionConnectionClassConverter.java, MicrosoftFabricConnectionClassConverter.java, MssqlConnectionClassConverter.java, MulesoftConnectionClassConverter.java, MysqlConnectionClassConverter.java, NatsBrokerConfigClassConverter.java, NestedConfigClassConverter.java, NifiConnectionClassConverter.java, OpenLineageConnectionClassConverter.java, OpenSearchConnectionClassConverter.java, PostgresConnectionClassConverter.java, PrefectConnectionClassConverter.java, PubSubConnectionClassConverter.java, PurviewConnectionClassConverter.java, RangerConnectionClassConverter.java, RedshiftConnectionClassConverter.java, SSOAuthMechanismClassConverter.java, SalesforceConnectorClassConverter.java, SapHanaConnectionClassConverter.java, SsisConnectionClassConverter.java, StarRocksConnectionClassConverter.java, StorageMetadataGCSConfigClassConverter.java, StorageServiceMetadataPipelineClassConverter.java, SupersetConnectionClassConverter.java, TableauConnectionClassConverter.java, TestServiceConnectionRequestClassConverter.java, TestSparkEngineConnectionRequestClassConverter.java, TestSuitePipelineClassConverter.java, ThoughtSpotConnectionClassConverter.java, TimescaleConnectionClassConverter.java, TrinoConnectionClassConverter.java, UnityCatalogConnectionClassConverter.java, VertexAIConnectionClassConverter.java, WherescapeConnectionClassConverter.java, WorkflowClassConverter.java
- 쓰는 스키마 (118): schema:auth/ ssoAuth.json; schema:entity/automations/ testServiceConnection.json, testSparkEngineConnection.json, workflow.json; schema:entity/services/connections/api/ openAPISchemaFilePath.json, openAPISchemaS3.json, openAPISchemaURL.json, restConnection.json; schema:entity/services/connections/common/ sslCertPaths.json, sslCertValues.json, sslConfig.json; schema:entity/services/connections/dashboard/ lookerConnection.json, microStrategyConnection.json, omniConnection.json, powerBIConnection.json, qlikSenseConnection.json, sapS4HanaConnection.json, ssrsConnection.json, supersetConnection.json, tableauConnection.json, thoughtSpotConnection.json; schema:entity/services/connections/dashboard/powerbi/ azureConfig.json, localConfig.json, s3Config.json; schema:entity/services/connections/dashboard/qlikSense/ certificatePath.json, certificateValues.json; schema:entity/services/connections/dashboard/sapS4Hana/ basicAuth.json, oAuthCredentials.json; schema:entity/services/connections/database/ bigQueryConnection.json, bigTableConnection.json, cassandraConnection.json, clickzettaConnection.json, cockroachConnection.json, databricksConnection.json, datalakeConnection.json, db2Connection.json, dorisConnection.json, dremioConnection.json, greenplumConnection.json, hiveConnection.json, informixConnection.json, microsoftAccessConnection.json, microsoftFabricConnection.json, mongoDBConnection.json, mssqlConnection.json, myDbConnection.json, mysqlConnection.json, postgresConnection.json, questdbConnection.json, redshiftConnection.json, salesforceConnection.json, sapErpConnection.json, sapHanaConnection.json, sapS4HanaApplicationConnection.json, sapSuccessFactorsConnection.json, starrocksConnection.json, timescaleConnection.json, trinoConnection.json, unityCatalogConnection.json; schema:entity/services/connections/database/common/ basicAuth.json, gcpCloudSqlConfig.json; schema:entity/services/connections/database/databricks/ azureAdSetup.json, databricksOAuth.json, personalAccessToken.json; schema:entity/services/connections/database/datalake/ gcsConfig.json; schema:entity/services/connections/database/dremio/ softwareAuth.json; schema:entity/services/connections/database/microsoftAccess/ localFilePath.json; schema:entity/services/connections/drive/ googleDriveConnection.json, sftpConnection.json; schema:entity/services/connections/drive/sftp/ basicAuth.json, keyAuth.json; schema:entity/services/connections/messaging/ kafkaConnection.json, natsConnection.json, pubSubConnection.json; schema:entity/services/connections/messaging/nats/ basicAuth.json, nkeyAuth.json, tokenAuth.json; schema:entity/services/connections/metadata/ alationConnection.json, alationSinkConnection.json, openMetadataConnection.json, purviewConnection.json; schema:entity/services/connections/mlmodel/ vertexaiConnection.json; schema:entity/services/connections/pipeline/ airbyteConnection.json, airflowConnection.json, databricksPipelineConnection.json, fivetranConnection.json, flinkConnection.json, lobsterConnection.json, matillionConnection.json, mulesoftConnection.json, nifiConnection.json, openLineageConnection.json, prefectConnection.json, ssisConnection.json, tableauPipelineConnection.json, wherescapeConnection.json; schema:entity/services/connections/pipeline/matillion/ matillionETL.json; schema:entity/services/connections/pipeline/openlineage/ kafkaBrokerConfig.json, natsBrokerConfig.json; schema:entity/services/connections/search/ elasticSearchConnection.json, openSearchConnection.json, solrConnection.json; schema:entity/services/connections/security/ rangerConnection.json; schema:entity/services/connections/storage/ adlsConnection.json, gcsConnection.json, s3Connection.json; schema:entity/utils/ airflowRestApiConnection.json, supersetApiConnection.json; schema:metadataIngestion/ dbtPipeline.json, storageServiceMetadataPipeline.json, testSuitePipeline.json; schema:metadataIngestion/dbtconfig/ dbtGCSConfig.json, dbtHttpConfig.json; schema:metadataIngestion/storage/ storageMetadataGCSConfig.json; schema:security/credentials/ apiAccessTokenAuth.json, basicAuth.json, gcpCredentials.json; schema:security/ssl/ validateSSLClientConfig.json

## ClickzettaConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ clickzettaConnection.json; schema:entity/services/connections/database/common/ basicAuth.json

## CockroachConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/database/ cockroachConnection.json; schema:entity/services/connections/database/common/ basicAuth.json; schema:security/ssl/ validateSSLClientConfig.json

## DatabricksConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ databricksConnection.json; schema:entity/services/connections/database/databricks/ azureAdSetup.json, databricksOAuth.json, personalAccessToken.json

## DatalakeConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ datalakeConnection.json; schema:entity/services/connections/database/datalake/ azureConfig.json, gcsConfig.json, s3Config.json

## DbtGCSConfigClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:metadataIngestion/dbtconfig/ dbtGCSConfig.json; schema:security/credentials/ gcpCredentials.json

## DbtPipelineClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:metadataIngestion/ dbtPipeline.json; schema:metadataIngestion/dbtconfig/ dbtAzureConfig.json, dbtCloudConfig.json, dbtGCSConfig.json, dbtHttpConfig.json, dbtLocalConfig.json, dbtS3Config.json

## DefaultConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (1): service:secrets/converter/ ClassConverter.java

## DorisConnectionClassConverter.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ dorisConnection.json; schema:entity/services/connections/database/common/ basicAuth.json, iamAuthConfig.json; schema:security/ssl/ validateSSLClientConfig.json

## DremioConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/database/ dremioConnection.json; schema:entity/services/connections/database/dremio/ cloudAuth.json, softwareAuth.json

## ElasticSearchConnectionClassConverter.java
- 이 파일을 씀 (2): service:secrets/converter/ ClassConverterFactory.java, OpenSearchConnectionClassConverter.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/connections/common/ sslCertPaths.json, sslCertValues.json; schema:entity/services/connections/search/ elasticSearchConnection.json; schema:entity/services/connections/search/elasticSearch/ apiAuth.json, basicAuth.json
- 짝 구현 (1): service:secrets/converter/ OpenSearchConnectionClassConverter.java

## GCPConfigClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/datalake/ gcsConfig.json; schema:security/credentials/ gcpCredentials.json

## GcpConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/storage/ gcsConnection.json; schema:security/credentials/ gcpCredentials.json

## GcpCredentialsClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:security/credentials/ gcpCredentials.json, gcpCredentialsPath.json, gcpExternalAccount.json, gcpValues.json

## GoogleDriveConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/drive/ googleDriveConnection.json; schema:security/credentials/ gcpCredentials.json

## GreenplumConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ greenplumConnection.json; schema:entity/services/connections/database/common/ basicAuth.json, iamAuthConfig.json; schema:security/ssl/ validateSSLClientConfig.json

## HiveConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ hiveConnection.json, mysqlConnection.json, postgresConnection.json; schema:security/ssl/ validateSSLClientConfig.json

## LookerConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/dashboard/ lookerConnection.json; schema:security/credentials/ bitbucketCredentials.json, githubCredentials.json, gitlabCredentials.json

## MatillionConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/pipeline/ matillionConnection.json; schema:entity/services/connections/pipeline/matillion/ matillionDPC.json, matillionETL.json

## MicrosoftFabricConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/database/ microsoftFabricConnection.json; schema:entity/services/connections/database/microsoftFabric/ certificateAuthentication.json, clientSecretAuthentication.json

## MssqlConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ mssqlConnection.json; schema:security/ssl/ validateSSLClientConfig.json

## MulesoftConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/pipeline/ mulesoftConnection.json; schema:entity/services/connections/pipeline/airbyte/ oauthClientAuth.json; schema:security/credentials/ basicAuth.json

## MysqlConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/services/connections/database/ mysqlConnection.json; schema:entity/services/connections/database/common/ azureConfig.json, basicAuth.json, gcpCloudSqlConfig.json, iamAuthConfig.json; schema:security/ssl/ validateSSLClientConfig.json

## NatsBrokerConfigClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/services/connections/messaging/nats/ basicAuth.json, nkeyAuth.json, tokenAuth.json; schema:entity/services/connections/pipeline/openlineage/ natsBrokerConfig.json; schema:entity/services/connections/pipeline/openlineage/nats/ credentialsAuth.json; schema:security/ssl/ validateSSLClientConfig.json

## NestedConfigClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## NifiConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/pipeline/ nifiConnection.json; schema:entity/services/connections/pipeline/nifi/ basicAuth.json, clientCertificateAuth.json

## OpenLineageConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/pipeline/ openLineageConnection.json; schema:entity/services/connections/pipeline/openlineage/ kafkaBrokerConfig.json, kinesisBrokerConfig.json, natsBrokerConfig.json

## OpenSearchConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (3): service:secrets/converter/ ClassConverter.java, ElasticSearchConnectionClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/search/ openSearchConnection.json; schema:entity/services/connections/search/elasticSearch/ basicAuth.json; schema:security/credentials/ awsCredentials.json
- 짝 구현 (1): service:secrets/converter/ ElasticSearchConnectionClassConverter.java

## PostgresConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/connections/database/ postgresConnection.json; schema:entity/services/connections/database/common/ azureConfig.json, basicAuth.json, iamAuthConfig.json; schema:security/ssl/ validateSSLClientConfig.json

## PrefectConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/pipeline/ prefectConnection.json; schema:entity/services/connections/pipeline/prefect/ cloudAuth.json, serverAuth.json; schema:security/ssl/ validateSSLClientConfig.json

## PubSubConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/messaging/ pubSubConnection.json; schema:security/credentials/ gcpCredentials.json

## PurviewConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/database/microsoftFabric/ certificateAuthentication.json, clientSecretAuthentication.json; schema:entity/services/connections/metadata/ purviewConnection.json

## RangerConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/security/ rangerConnection.json; schema:entity/services/connections/security/ranger/ basicAuth.json

## RedshiftConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ redshiftConnection.json; schema:entity/services/connections/database/common/ basicAuth.json, iamAuthConfig.json; schema:security/ssl/ validateSSLClientConfig.json

## SSOAuthMechanismClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:auth/ ssoAuth.json; schema:security/client/ auth0SSOClientConfig.json, azureSSOClientConfig.json, customOidcSSOClientConfig.json, googleSSOClientConfig.json, oktaSSOClientConfig.json

## SalesforceConnectorClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ salesforceConnection.json; schema:security/ssl/ validateSSLClientConfig.json

## SapHanaConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/database/ sapHanaConnection.json; schema:entity/services/connections/database/sapHana/ sapHanaHDBConnection.json, sapHanaSQLConnection.json

## SsisConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ mssqlConnection.json; schema:entity/services/connections/pipeline/ ssisConnection.json; schema:entity/services/connections/storage/ adlsConnection.json, s3Connection.json

## StarRocksConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ starrocksConnection.json; schema:security/ssl/ validateSSLClientConfig.json

## StorageMetadataGCSConfigClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:metadataIngestion/storage/ storageMetadataGCSConfig.json; schema:security/credentials/ gcpCredentials.json

## StorageServiceMetadataPipelineClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:metadataIngestion/ storageServiceMetadataPipeline.json; schema:metadataIngestion/storage/ storageMetadataADLSConfig.json, storageMetadataGCSConfig.json, storageMetadataHttpConfig.json, storageMetadataLocalConfig.json, storageMetadataS3Config.json

## SupersetConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/dashboard/ supersetConnection.json; schema:entity/services/connections/database/ mysqlConnection.json, postgresConnection.json; schema:entity/utils/ supersetApiConnection.json

## TableauConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/connections/dashboard/ tableauConnection.json; schema:security/credentials/ accessTokenAuth.json, basicAuth.json, tableauConnectedAppAuth.json; schema:security/ssl/ validateSSLClientConfig.json

## TestServiceConnectionRequestClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (7): service:exception/ InvalidServiceConnectionException.java; service:secrets/converter/ ClassConverter.java, ClassConverterFactory.java, UnmatchedOptions.java; service:util/ ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceConnectionEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:entity/automations/ testServiceConnection.json; schema:entity/services/ dashboardService.json, messagingService.json, metadataService.json, mlmodelService.json, pipelineService.json, storageService.json

## TestSparkEngineConnectionRequestClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (1): service:secrets/converter/ ClassConverter.java
- 쓰는 스키마 (1): schema:entity/automations/ testSparkEngineConnection.json

## TestSuitePipelineClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (5): service:secrets/converter/ ClassConverter.java, ClassConverterFactory.java; service:util/ ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ ServiceConnectionEntityInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (13): schema:entity/services/ apiService.json, dashboardService.json, driveService.json, mcpService.json, messagingService.json, metadataService.json, mlmodelService.json, pipelineService.json, searchService.json, securityService.json, serviceType.json, storageService.json; schema:metadataIngestion/ testSuitePipeline.json

## ThoughtSpotConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:entity/services/connections/dashboard/ thoughtSpotConnection.json; schema:security/credentials/ apiAccessTokenAuth.json, basicAuth.json

## TimescaleConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/connections/database/ timescaleConnection.json; schema:entity/services/connections/database/common/ azureConfig.json, basicAuth.json, iamAuthConfig.json; schema:security/ssl/ validateSSLClientConfig.json

## TrinoConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/services/connections/database/ trinoConnection.json; schema:entity/services/connections/database/common/ azureConfig.json, basicAuth.json, jwtAuth.json, noConfigAuthenticationTypes.json

## UnityCatalogConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/services/connections/database/ unityCatalogConnection.json; schema:entity/services/connections/database/databricks/ azureAdSetup.json, databricksOAuth.json, personalAccessToken.json

## UnmatchedOptions.java
- 이 파일을 씀 (6): service:secrets/ SecretsManager.java, SecretsManagerUpdateService.java, SecretsUtil.java; service:secrets/converter/ ClassConverter.java, TestServiceConnectionRequestClassConverter.java; service:secrets/masker/ PasswordEntityMasker.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; service:secrets/converter/ ClassConverterFactory.java, ClassConverter.java; service:util/ ReflectionUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## VertexAIConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/mlmodel/ vertexaiConnection.json; schema:security/credentials/ gcpCredentials.json

## WherescapeConnectionClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (2): service:secrets/converter/ ClassConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/services/connections/database/ mssqlConnection.json; schema:entity/services/connections/pipeline/ wherescapeConnection.json

## WorkflowClassConverter.java
- 이 파일을 씀 (1): service:secrets/converter/ ClassConverterFactory.java
- 이 파일이 씀 (3): service:secrets/converter/ ClassConverter.java, ClassConverterFactory.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:entity/automations/ queryRunnerRequest.json, testServiceConnection.json, testSparkEngineConnection.json, workflow.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:metadataIngestion/ reverseIngestionPipeline.json
