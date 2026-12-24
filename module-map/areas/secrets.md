# 영역: secrets

Secrets managers and the encrypted connection fields they protect.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:alerting/channel
알림 목적지 전송 채널. Channel 과 Transport 로 전송 방식을 나누고, DestinationSecrets 와 ConfigSecrets 가 웹훅 비밀값을 암호화하고 마스킹하며, DestinationValidation 이 설정을 검증한다.
- 이 영역의 파일 5개 (폴더 전체 25개): ConfigSecrets.java, DestinationSecretGuards.java, DestinationSecrets.java, ProfileWebhookSecrets.java, WebhookSecrets.java
- 이어진 모듈: service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:alerting/channel/webhook, service:fernet

## service:alerting/channel/webhook
웹훅 알림 채널. WebhookChannel, GenericPublisher 가 변경 이벤트를 JSON 으로 HTTP 엔드포인트에 보내며 WebhookRequests 가 헤더·서명·OAuth2 토큰을, WebhookConfigRules 가 설정 검증을 맡는다.
- 이 영역의 파일 1개 (폴더 전체 7개): SecretWebhookConfigRules.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(SecretWebhookConfigRules.java, WebhookAddresses.java, WebhookConfigRules.java, WebhookRequests.java); 새 이름: secretFields, ofProfile, withoutReceivers, literally; 없어진 이름: encryptSecrets, encryptedBearer, encryptedOAuth2, store, encrypted, decryptWebhookSecretKey
- 이어진 모듈: service:alerting/channel, service:alerting/channel/gchat, service:alerting/channel/slack, service:alerting/channel/teams

## service:config/source
배포 설정과 DB 에 모두 있는 설정의 출처 조정. DeploymentConfigReconciler, SettingsMerge 가 서버 시작 때 병합하고 SettingsChangeWatcher 가 다른 서버의 변경을 감지한다.
- 이 영역의 파일 1개 (폴더 전체 44개): SettingsSecrets.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: common/src/main/java/org/openmetadata/annotations, service:fernet, service:jdbi3, service:migration/utils/v210

## service:exception
서버 예외 클래스와 응답 매퍼. EntityNotFoundException, BadRequestException 같은 예외와 CatalogExceptionMessage 오류 문구, CatalogGenericExceptionMapper 가 HTTP 응답을 만든다.
- 이 영역의 파일 2개 (폴더 전체 38개): SecretsManagerException.java, SecretsManagerUpdateException.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(CatalogExceptionMessage.java, CatalogGenericExceptionMapper.java, JsonMappingExceptionMapper.java); 새 이름: columnInTableEntityLink
- 이어진 모듈: service:secrets, service:security, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:fernet
Fernet 암호화. Fernet 이 문자열 비밀값을 암호화하고 복호화하며, KeyRing 이 설정된 키 목록에서 기본 키로 봉인하고 여러 키로 토큰을 열어 본다.
- 파일 3개
- 이어진 모듈: service:fernet/rotation, service:secrets, service:secrets/masker, service:alerting/channel

## service:fernet/rotation
Fernet 키 교체 도구. FernetKeyRotation 이 SQL 테이블과 Redis 의 저장된 토큰을 기본 키로 다시 암호화하고, FernetSweep 과 FernetTokens 가 토큰을 찾아 분류한다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RedisTokenStore.java, VersionsStore.java); 새 이름: compareAndSetStored, stored, decoded, bindableId
- 이어진 모듈: service:fernet, service:cache, service:jdbi3/locator, service:security/session

## service:migration/utils/v208
2.0.8 마이그레이션. MigrationUtil 이 워크플로와 데이터 계약의 JSON Logic 규칙을 고치고, 연결 비밀값 암호화, 데이터 제품 도메인 포함 관계 복구, MySQL 인덱스와 콜레이션 정리를 한다.
- 이 영역의 파일 1개 (폴더 전체 7개): ConnectionSecretsEncryptionMigration.java
- 이어진 모듈: service:fernet, service:jdbi3/locator, service:migration/mysql/v208, service:migration/postgres/v208

## service:migration/utils/v209
2.0.9 마이그레이션. ServiceVersionSecretsMasking 이 서비스 버전 이력의 평문 비밀값을 가리고 WorkflowEventTypeRedeployMigration 이 워크플로를 다시 배포한다.
- 이 영역의 파일 2개 (폴더 전체 3개): ServiceSecretPaths.java, ServiceVersionSecretsMasking.java
- 이어진 모듈: service:jdbi3/locator, service:migration/mysql/v209, service:migration/mysql/v210, service:migration/postgres/v209

## service:migration/utils/v210
2.1.0 마이그레이션. Conversation V2 전환, 작업 필드 경로 변환, 웹훅 비밀값 암호화, 알림 목적지 id 부여, 사용자 첫 접속 플래그, 사용자 정의 속성 참조와 서비스 FQN 복구 등을 처리한다.
- 이 영역의 파일 3개 (폴더 전체 40개): AuthenticationSecretsEncryptionMigration.java, StoredWebhookSecrets.java, WebhookSecretsMigration.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConversationMigration.java, DeltaLakeRetirementMigration.java, OntologyMigration.java, ServiceLineagePipelineHopRepairMigration.java); 새 이름: connectPipelineServiceClient, convertOnce, convert, hasRelationshipTypes, repairUnresolvedInverses, dropDuplicateNames, isSystemDefined, resolveUnresolvedInverses, resolveInverse, pointAtResolvedType, addInverse, copyDirectionalConstraints 외 18개; 없어진 이름: upsert, upsertSql
- 이어진 모듈: service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:fernet, service:migration/mysql/v210

## service:resources/events/subscription
알림 구독(EventSubscription) REST 리소스. EventSubscriptionResource 가 알림 조회, 생성, 수정과 테스트 전송을 맡고 DestinationTestSecrets 가 테스트 목적지의 비밀값을 처리한다.
- 이 영역의 파일 1개 (폴더 전체 3개): DestinationTestSecrets.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EventSubscriptionResource.java); 새 이름: eventView, shownEvent, shownChangeEvents, shownFailures, shownDiagnostics
- 이어진 모듈: service:alerting/channel, service:security/policyevaluator, service:, service:jdbi3

## service:resources/services/ingestionpipelines
수집 파이프라인(IngestionPipeline) REST API. IngestionPipelineResource 가 생성, 조회, 배포, 실행을 맡고 IngestionPipelineSecrets, IngestionPipelineTriggers, ProgressSseManager 로 비밀값, 실행 권한, 진행률 SSE 를 처리한다.
- 이 영역의 파일 1개 (폴더 전체 8개): IngestionPipelineSecrets.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IngestionPipelineResource.java); 새 이름: lookupCheckpoints, putCheckpoint
- 이어진 모듈: service:, service:secrets, service:security, service:security/policyevaluator

## service:secrets
시크릿 매니저. SecretsManager 와 AWS·Azure·GCP·Kubernetes·DB·InMemory 구현체가 서비스 연결 비밀번호를 암호화·복호화하고, OwnedSecrets 가 소유자별 키로 저장한다.
- 파일 35개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, service:exception, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:secrets/converter
서비스 연결 설정의 비밀 값 처리용 변환기. ClassConverterFactory 가 서비스 종류별 ConnectionClassConverter(Mysql, BigQuery, Databricks 등)를 골라 구체 클래스로 바꾼다.
- 파일 61개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ClassConverterFactory.java); 이름은 그대로
- 이어진 모듈: schema:entity/services/connections/database, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:security/credentials, schema:entity/services/connections/database/common

## service:secrets/masker
API 응답의 비밀값 마스킹. EntityMasker 와 PasswordEntityMasker 가 서비스 연결, 인증 방식, 수집 파이프라인, 워크플로의 비밀을 가리고 복원하며 WorkflowDefinitionMasker, McpServerMasker, ConnectionSecretsGuard 가 보조한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(McpServerMasker.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:secrets, service:util, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 104개): AwsCredentialsUtil.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:llm, service:search/opensearch, service:search/vector/client, schema:security/credentials
