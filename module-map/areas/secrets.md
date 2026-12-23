# 영역: secrets

Secrets managers and the encrypted connection fields they protect.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:alerting/channel
알림 채널의 공통 골격. Channel, Channels 레지스트리, Destination 과 DestinationValidation, ChannelDelivery, IsolatedSends 가 목적지 검증과 대상별 개별 발송을 처리한다.
- 이 영역의 파일 1개 (폴더 전체 19개): DestinationSecrets.java
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:jdbi3, service:resources/events/subscription, schema:events

## service:alerting/channel/webhook
웹훅 알림 채널. WebhookChannel, GenericPublisher 가 변경 이벤트를 JSON 으로 HTTP 엔드포인트에 보내며 WebhookRequests 가 헤더·서명·OAuth2 토큰을, WebhookConfigRules 가 설정 검증을 맡는다.
- 이 영역의 파일 1개 (폴더 전체 7개): SecretWebhookConfigRules.java
- 이어진 모듈: schema:entity/events/authentication, common/src/main/java/org/openmetadata/common/utils, service:alerting/channel/gchat, service:alerting/channel/slack

## service:config/source
배포 설정과 DB 에 모두 있는 설정의 출처 조정. DeploymentConfigReconciler, SettingsMerge 가 서버 시작 때 병합하고 SettingsChangeWatcher 가 다른 서버의 변경을 감지한다.
- 이 영역의 파일 1개 (폴더 전체 42개): SettingsSecrets.java
- 이어진 모듈: common/src/main/java/org/openmetadata/annotations, service:fernet, service:jdbi3, service:migration/utils/v210

## service:exception
서버 예외 클래스와 응답 매핑. EntityNotFoundException, CatalogExceptionMessage 의 메시지, CatalogGenericExceptionMapper, ConstraintViolationExceptionMapper 가 오류를 HTTP 응답으로 바꾼다.
- 이 영역의 파일 2개 (폴더 전체 35개): SecretsManagerException.java, SecretsManagerUpdateException.java
- 이어진 모듈: service:secrets, service:security, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:fernet
Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies, 기본 키로 복호화하는 decryptWithPrimaryKey 를 제공한다.
- 파일 1개
- 이어진 모듈: service:secrets/masker, service:, service:alerting/channel/webhook, service:secrets

## service:migration/utils/v210
2.1.0 버전 업그레이드 데이터 마이그레이션 모음. 알림 consumer id, 인증 비밀 암호화, Conversation V2 이관, 생성 감사 필드, 커스텀 속성 참조, DeltaLake 서비스 정리, 검색 설정 보정을 처리한다.
- 이 영역의 파일 1개 (폴더 전체 20개): AuthenticationSecretsEncryptionMigration.java
- 이어진 모듈: service:jdbi3, service:config/source, service:fernet, service:migration/mysql/v210

## service:resources/services/ingestionpipelines
수집 파이프라인 REST API. IngestionPipelineResource 가 파이프라인 CRUD, 배포, 실행, 로그, 상태를 처리하고 IngestionPipelineSecrets, ProgressSseManager 가 보안과 진행 스트림을 맡는다.
- 이 영역의 파일 1개 (폴더 전체 7개): IngestionPipelineSecrets.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AgentTypeResolver.java, IngestionPipelineResource.java); 이름은 그대로
- 이어진 모듈: service:, service:secrets, service:security, service:security/policyevaluator

## service:secrets
시크릿 매니저. SecretsManager 추상과 AWS, AWS SSM, Azure KV, GCP, Kubernetes, DB, 인메모리 구현이 서비스 연결 비밀을 암호화·저장·조회하고 SecretsManagerFactory가 선택한다.
- 파일 15개
- 이어진 모듈: service:jdbi3, service:exception, schema:security/secrets, service:util

## service:secrets/converter
서비스 연결 설정을 구체 클래스로 변환하는 ClassConverter 모음. ClassConverterFactory가 BigQuery, Hive, Postgres 등 커넥션별 컨버터를 골라 Object 필드를 실제 타입으로 바꾼다.
- 파일 55개
- 이어진 모듈: schema:entity/services/connections/database, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:security/credentials, schema:entity/services/connections/pipeline

## service:secrets/masker
API 응답에서 비밀번호 필드를 가리고 복원하는 마스커. PasswordEntityMasker가 연결·인증·파이프라인을 마스킹하고 WorkflowDefinitionMasker가 워크플로 싱크 자격 증명을 처리한다.
- 파일 5개
- 이어진 모듈: service:jdbi3, service:secrets, service:util, service:fernet

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 1개 (폴더 전체 92개): AwsCredentialsUtil.java
- 이어진 모듈: service:llm, service:search/opensearch, service:search/vector/client, schema:security/credentials
