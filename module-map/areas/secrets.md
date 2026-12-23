# 영역: secrets

Secrets managers and the encrypted connection fields they protect.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:exception
서버 예외 클래스와 JAX-RS 예외 매퍼 모음. EntityNotFoundException, CatalogExceptionMessage, CatalogGenericExceptionMapper 등이 오류 응답 상태와 메시지를 만든다.
- 이 영역의 파일 2개 (폴더 전체 33개): SecretsManagerException.java, SecretsManagerUpdateException.java
- 이어진 모듈: service:secrets, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:fernet
Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies 와 웹훅 비밀키 암호화를 제공한다.
- 파일 1개
- 이어진 모듈: service:util, service:, service:jdbi3, schema:entity/events/authentication

## service:resources/services/ingestionpipelines
수집 파이프라인 REST API. IngestionPipelineResource 가 파이프라인 CRUD, 배포, 실행, 로그, 상태를 처리하고 IngestionPipelineSecrets, ProgressSseManager 가 보안과 진행 스트림을 맡는다.
- 이 영역의 파일 1개 (폴더 전체 7개): IngestionPipelineSecrets.java
- 이어진 모듈: service:, service:secrets, service:security, service:security/policyevaluator

## service:secrets
시크릿 매니저 모듈. SecretsManager 를 기반으로 AWS, AWS SSM, Azure KeyVault, GCP, Kubernetes, DB, 메모리 구현이 연결 비밀번호를 저장·조회·삭제하고 암호화·복호화한다.
- 파일 14개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ExternalSecretsManager.java, SecretsManager.java); 새 이름: rejectReservedPlaceholder, getSecretValue, deleteSecret, deleteFailure, isEmptySecret, forEachTraversableElement
- 이어진 모듈: service:jdbi3, service:exception, schema:security/secrets, service:util

## service:secrets/converter
시크릿 처리용 연결 클래스 변환기. ClassConverterFactory 가 서비스별 ClassConverter(BigQuery, Postgres, Tableau 등)를 골라 Object 필드를 구체 연결 클래스로 바꾼다.
- 파일 56개
- 이어진 모듈: schema:entity/services/connections/database, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:security/credentials, schema:entity/services/connections/database/common

## service:secrets/masker
서비스 연결과 인증 정보의 비밀번호를 가리고 복원하는 EntityMasker. PasswordEntityMasker 가 연결 설정, 인증 방식, 인제스천 파이프라인, 워크플로의 비밀 필드를 마스킹한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PasswordEntityMasker.java); 새 이름: walkPasswordFields, visitField, walkCollection, isTraversable, setField, PasswordFieldVisitor
- 이어진 모듈: service:jdbi3, service:util, service:resources/services/ingestionpipelines, service:secrets/converter

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 90개): AwsCredentialsUtil.java
- 이어진 모듈: service:llm, service:search/opensearch, service:search/vector/client, schema:security/credentials
