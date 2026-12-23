# 영역: secrets

Secrets managers and the encrypted connection fields they protect.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:exception
서버 예외 클래스와 JAX-RS 예외 매퍼. EntityNotFoundException, BadRequestException, CatalogExceptionMessage 와 CatalogGenericExceptionMapper 가 오류 응답을 만든다.
- 이 영역의 파일 2개 (폴더 전체 32개): SecretsManagerException.java, SecretsManagerUpdateException.java
- 이어진 모듈: service:secrets, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:fernet
Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies 와 웹훅 비밀키 암호화를 제공한다.
- 파일 1개
- 이어진 모듈: service:util, service:, service:jdbi3, schema:entity/events/authentication

## service:secrets
시크릿 매니저 모듈. SecretsManager 를 기반으로 AWS, AWS SSM, Azure KeyVault, GCP, Kubernetes, DB, 메모리 구현이 연결 비밀번호를 저장·조회·삭제하고 암호화·복호화한다.
- 파일 14개
- 이어진 모듈: service:jdbi3, service:exception, schema:security/secrets, service:util

## service:secrets/converter
서비스 연결 설정 객체를 구체 클래스로 변환하는 ClassConverter 모음. ClassConverterFactory 가 BigQuery, Mysql, Postgres, Airflow 등 연결 유형별 변환기를 골라 비밀 필드 처리에 쓴다.
- 파일 53개
- 이어진 모듈: schema:entity/services/connections/database, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services/connections/database/common, schema:security/credentials

## service:secrets/masker
서비스 연결과 인증 정보의 비밀번호를 가리고 복원하는 EntityMasker. PasswordEntityMasker 가 연결 설정, 인증 방식, 인제스천 파이프라인, 워크플로의 비밀 필드를 마스킹한다.
- 파일 3개
- 이어진 모듈: service:util, service:secrets/converter, schema:auth, schema:entity/automations

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 1개 (폴더 전체 85개): AwsCredentialsUtil.java
- 이어진 모듈: service:llm, service:search/opensearch, service:search/vector/client, schema:security/credentials
