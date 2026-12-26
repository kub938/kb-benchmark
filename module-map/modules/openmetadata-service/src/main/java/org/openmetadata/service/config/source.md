# openmetadata-service/src/main/java/org/openmetadata/service/config/source

배포 설정과 DB 설정의 출처 조정. DeploymentConfigReconciler, SettingsMerge, SettingsSourceService, SettingsWriteGuard 가 병합과 쓰기 검증을 하고 SettingsSecrets 가 설정의 비밀값 필드를 다룬다.

## BeanPath.java
- 이 파일을 씀 (1): service:config/source/ SettingsSecrets.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ConfigSourceGroup.java
- 이 파일을 씀 (3): service:config/source/ ConfigSources.java, DeploymentConfig.java, SettingsWriteGuard.java
- 쓰는 스키마 (2): schema:configuration/ configSourceConfiguration.json; schema:settings/ settings.json

## ConfigSources.java
- 이 파일을 씀 (8): service:/ OpenMetadataApplication.java; service:config/source/ DeploymentConfigReconciler.java, SettingsSourceService.java, SettingsWriteGuard.java; service:jdbi3/ SystemRepository.java; service:resources/settings/ SettingsCache.java; service:security/auth/ SecurityConfigurationManager.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): service:config/source/ ConfigSourceGroup.java, DeploymentConfig.java, DeploymentSnapshot.java; service:jdbi3/ SystemTokenDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java
- 쓰는 스키마 (2): schema:configuration/ configSourceConfiguration.json; schema:settings/ settings.json

## ConfigTemplateKind.java
- 이 파일을 씀 (7): openmetadata-service/src/main/java/org/openmetadata/ DefaultOperationalConfigProvider.java; service:/ OpenMetadataApplication.java; service:config/source/ ConfigTemplates.java, DeploymentConfig.java, DualSourceSetting.java, RawConfigCapture.java; service:util/ OpenMetadataOperations.java

## ConfigTemplates.java
- 이 파일을 씀 (2): service:config/source/ DeploymentConfig.java, RawConfigCapture.java
- 이 파일이 씀 (1): service:config/source/ ConfigTemplateKind.java

## DeploymentConfig.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplication.java; service:config/source/ ConfigSources.java, DeploymentConfigReconciler.java; service:resources/settings/ SettingsCache.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (8): service:/ OpenMetadataApplicationConfig.java; service:config/source/ ConfigSourceGroup.java, ConfigTemplateKind.java, ConfigTemplates.java, DeploymentSetting.java, DeploymentTemplate.java, DualSourceSetting.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:configuration/ configSourceConfiguration.json; schema:settings/ settings.json

## DeploymentConfigReconciler.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:resources/settings/ SettingsCache.java
- 이 파일이 씀 (18): service:config/source/ ConfigSources.java, DeploymentConfig.java, DeploymentSetting.java, DeploymentSettingPreparer.java, DeploymentSnapshot.java, MergeInput.java, MergeResult.java, ReconcileLog.java, SchemaDefaults.java, ServerVersions.java, SettingsFieldPolicies.java, SettingsMerge.java, SettingsSecrets.java, StoredSettingRow.java, DualSourceSetting.java; service:jdbi3/ SystemTokenDAOs.java; service:resources/settings/ SettingsCache.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:configuration/ configSourceConfiguration.json; schema:settings/ settings.json

## DeploymentSetting.java
- 이 파일을 씀 (5): service:config/source/ DeploymentConfig.java, DeploymentConfigReconciler.java, ReconcileLog.java, SettingsSourceService.java, SettingsWriteGuard.java
- 이 파일이 씀 (2): service:config/source/ DeploymentTemplate.java, DualSourceSetting.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## DeploymentSettingPreparer.java
- 이 파일을 씀 (2): service:config/source/ DeploymentConfigReconciler.java; service:jdbi3/ SystemRepository.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## DeploymentSnapshot.java
- 이 파일을 씀 (2): service:config/source/ ConfigSources.java, DeploymentConfigReconciler.java
- 이 파일이 씀 (2): openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ configSourceConfiguration.json

## DeploymentTemplate.java
- 이 파일을 씀 (7): service:config/source/ DeploymentConfig.java, DeploymentSetting.java, MergeContext.java, MergeInput.java, SettingsWriteGuard.java, ReconcileLog.java, SettingsSourceService.java
- 이 파일이 씀 (2): service:config/source/ JsonPointers.java, SettingValues.java

## DualSourceSetting.java
- 이 파일을 씀 (6): service:config/source/ DeploymentConfig.java, DeploymentSetting.java, SettingsSecrets.java, DeploymentConfigReconciler.java, SettingsSourceService.java; service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:config/source/ ConfigTemplateKind.java
- 쓰는 스키마 (8): schema:api/configuration/ appConfiguration.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, mcpConfiguration.json, openMetadataBaseUrlConfiguration.json; schema:email/ smtpSettings.json; schema:scim/ scimConfiguration.json; schema:settings/ settings.json

## FieldGroup.java
- 이 파일을 씀 (2): service:config/source/ SettingsFieldPolicies.java, SettingsFieldPolicy.java
- 이 파일이 씀 (3): service:config/source/ JsonPointers.java, MergeUnit.java, UnitKind.java

## IdentityProviderIdentity.java
- 이 파일을 씀 (3): service:config/source/ MergeContext.java, ProviderChange.java, SettingsMerge.java
- 이 파일이 씀 (2): service:config/source/ JsonPointers.java, SettingValues.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json

## JsonPointers.java
- 이 파일을 씀 (10): service:config/source/ DeploymentTemplate.java, FieldGroup.java, IdentityProviderIdentity.java, MergeContext.java, PatchedPaths.java, ReconcileLog.java, SettingsFieldPolicy.java, SettingsSecrets.java, SettingsWriteGuard.java, StoredSettingChanges.java

## LocalSettingsRefresher.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:config/source/ SettingsRefresher.java; service:resources/settings/ SettingsCache.java; service:security/auth/ SecurityConfigurationManager.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## MergeContext.java
- 이 파일을 씀 (2): service:config/source/ SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (11): service:config/source/ DeploymentTemplate.java, IdentityProviderIdentity.java, JsonPointers.java, MergeInput.java, MergeOutcome.java, MergeReport.java, MergeResult.java, MergeUnit.java, ProviderChange.java, SettingValues.java, SettingsFieldPolicy.java

## MergeInput.java
- 이 파일을 씀 (4): service:config/source/ DeploymentConfigReconciler.java, MergeContext.java, SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (2): service:config/source/ DeploymentTemplate.java, SettingsFieldPolicy.java
- 쓰는 스키마 (1): schema:configuration/ configSourceConfiguration.json

## MergeOutcome.java
- 이 파일을 씀 (5): service:config/source/ MergeContext.java, MergeReport.java, ReconcileLog.java, SettingsMerge.java, SettingsSourceService.java

## MergeReport.java
- 이 파일을 씀 (5): service:config/source/ MergeContext.java, MergeResult.java, ReconcileLog.java, SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (2): service:config/source/ MergeOutcome.java, MergeUnit.java

## MergeResult.java
- 이 파일을 씀 (5): service:config/source/ DeploymentConfigReconciler.java, MergeContext.java, ReconcileLog.java, SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (1): service:config/source/ MergeReport.java

## MergeUnit.java
- 이 파일을 씀 (7): service:config/source/ FieldGroup.java, MergeContext.java, MergeReport.java, ReconcileLog.java, SettingsFieldPolicy.java, SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (1): service:config/source/ UnitKind.java

## PatchedPaths.java
- 이 파일을 씀 (3): service:config/source/ StoredSettingChanges.java; service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (1): service:config/source/ JsonPointers.java

## ProviderChange.java
- 이 파일을 씀 (3): service:config/source/ MergeContext.java, SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (1): service:config/source/ IdentityProviderIdentity.java

## ProviderChangeNotConfirmedException.java
- 이 파일을 씀 (1): service:config/source/ SettingsMerge.java

## RawConfigCapture.java
- 이 파일을 씀 (3): openmetadata-service/src/main/java/org/openmetadata/ DefaultOperationalConfigProvider.java; service:/ OpenMetadataApplication.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (2): service:config/source/ ConfigTemplateKind.java, ConfigTemplates.java

## ReconcileLog.java
- 이 파일을 씀 (1): service:config/source/ DeploymentConfigReconciler.java
- 이 파일이 씀 (10): service:config/source/ DeploymentSetting.java, JsonPointers.java, MergeOutcome.java, MergeResult.java, MergeUnit.java, SettingValues.java, SettingsSecrets.java, SettingsWriteGuard.java, DeploymentTemplate.java, MergeReport.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SchemaDefaults.java
- 이 파일을 씀 (3): service:config/source/ DeploymentConfigReconciler.java, SettingsSourceService.java; service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ServerVersions.java
- 이 파일을 씀 (1): service:config/source/ DeploymentConfigReconciler.java

## SetMerge.java
- 이 파일을 씀 (2): service:config/source/ SettingsMerge.java, SettingsSourceService.java
- 이 파일이 씀 (1): service:config/source/ SettingValues.java

## SettingValues.java
- 이 파일을 씀 (8): service:config/source/ DeploymentTemplate.java, IdentityProviderIdentity.java, MergeContext.java, ReconcileLog.java, SetMerge.java, SettingsMerge.java, SettingsSourceService.java, SettingsWriteGuard.java

## SettingsChangeAnnouncer.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): service:cache/ CacheBundle.java, CacheInvalidationPubSub.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsChangeWatcher.java
- 이 파일을 씀 (4): service:/ OpenMetadataApplication.java; service:cache/ CacheBundle.java; service:config/source/ SettingsSourceService.java; service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): service:config/source/ SettingsFingerprint.java, SettingsRefresher.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsFieldPolicies.java
- 이 파일을 씀 (2): service:config/source/ DeploymentConfigReconciler.java, SettingsSourceService.java
- 이 파일이 씀 (4): service:config/source/ FieldGroup.java, SettingsFieldPolicy.java, SettingsSecrets.java, UnitKind.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsFieldPolicy.java
- 이 파일을 씀 (4): service:config/source/ MergeInput.java, SettingsFieldPolicies.java, MergeContext.java, SettingsMerge.java
- 이 파일이 씀 (4): service:config/source/ FieldGroup.java, JsonPointers.java, MergeUnit.java, UnitKind.java

## SettingsFingerprint.java
- 이 파일을 씀 (2): service:config/source/ SettingsChangeWatcher.java; service:jdbi3/ SystemTokenDAOs.java

## SettingsMerge.java
- 이 파일을 씀 (2): service:config/source/ DeploymentConfigReconciler.java, SettingsSourceService.java
- 이 파일이 씀 (13): service:config/source/ IdentityProviderIdentity.java, MergeContext.java, MergeInput.java, MergeOutcome.java, MergeResult.java, MergeUnit.java, ProviderChange.java, ProviderChangeNotConfirmedException.java, SetMerge.java, SettingValues.java, UnitKind.java, MergeReport.java, SettingsFieldPolicy.java

## SettingsRefresher.java
- 이 파일을 씀 (3): service:config/source/ LocalSettingsRefresher.java, SettingsChangeWatcher.java, SettingsSourceService.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsSecrets.java
- 설명: DualSourceSetting 에 든 설정(인증, 인가, 이메일)의 비밀 필드를 찾아 마스킹, 복원, 암호화, 복호화한다. rejectForeignEncryptedSecrets 는 저장된 값과 다른 fernet 토큰을 BadRequestException 으로 거절하며 SystemResource.preserveMaskedSecuritySecrets 가 인증 설정에만 호출한다. decrypted 는 복호화 실패한 비밀을 그대로 둔다.
- 이 파일을 씀 (7): service:config/source/ DeploymentConfigReconciler.java, ReconcileLog.java, SettingsFieldPolicies.java, SettingsSourceService.java; service:jdbi3/ SystemRepository.java; service:migration/utils/v210/ AuthenticationSecretsEncryptionMigration.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/annotations/ PasswordField.java; service:config/source/ BeanPath.java, DualSourceSetting.java, JsonPointers.java; service:fernet/ Fernet.java; service:secrets/masker/ PasswordEntityMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingsSourceService.java
- 이 파일을 씀 (2): service:resources/system/ SystemResource.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:config/source/ ConfigSources.java, DeploymentSetting.java, MergeContext.java, MergeInput.java, MergeOutcome.java, MergeUnit.java, ProviderChange.java, SchemaDefaults.java, SetMerge.java, SettingValues.java, SettingsChangeWatcher.java, SettingsFieldPolicies.java, SettingsMerge.java, SettingsRefresher.java, SettingsSecrets.java, SettingsWriteGuard.java, UnitKind.java, DeploymentTemplate.java, DualSourceSetting.java, MergeReport.java, MergeResult.java; service:exception/ PreconditionFailedException.java, SettingsManagedByEnvironmentException.java; service:jdbi3/ SystemRepository.java, SystemTokenDAOs.java; service:security/auth/ ActiveProviderValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, configSourceConfiguration.json; schema:settings/ settings.json; schema:system/ settingsSourceResponse.json

## SettingsWriteGuard.java
- 이 파일을 씀 (4): service:config/source/ ReconcileLog.java, SettingsSourceService.java; service:exception/ SettingsManagedByEnvironmentException.java; service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (7): service:config/source/ ConfigSourceGroup.java, ConfigSources.java, DeploymentSetting.java, DeploymentTemplate.java, JsonPointers.java, SettingValues.java; service:exception/ SettingsManagedByEnvironmentException.java
- 쓰는 스키마 (1): schema:settings/ settings.json

## StoredSettingChanges.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): service:config/source/ JsonPointers.java, PatchedPaths.java

## StoredSettingRow.java
- 이 파일을 씀 (2): service:config/source/ DeploymentConfigReconciler.java; service:jdbi3/ SystemTokenDAOs.java

## UnitKind.java
- 이 파일을 씀 (6): service:config/source/ FieldGroup.java, MergeUnit.java, SettingsFieldPolicies.java, SettingsFieldPolicy.java, SettingsMerge.java, SettingsSourceService.java
