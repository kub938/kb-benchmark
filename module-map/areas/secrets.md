# 영역: secrets

Secrets managers and the encrypted connection fields they protect.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:exception
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 32개): SecretsManagerException.java, SecretsManagerUpdateException.java
- 이어진 모듈: service:secrets, openmetadata-spec/src/main/java/org/openmetadata/sdk/exception

## service:fernet
(설명 없음)
- 파일 1개
- 이어진 모듈: service:util, service:, service:jdbi3, schema:entity/events/authentication

## service:secrets
(설명 없음)
- 파일 14개
- 이어진 모듈: service:jdbi3, service:exception, schema:security/secrets, service:util

## service:secrets/converter
(설명 없음)
- 파일 53개
- 이어진 모듈: schema:entity/services/connections/database, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services/connections/database/common, schema:security/credentials

## service:secrets/masker
(설명 없음)
- 파일 3개
- 이어진 모듈: service:util, schema:auth, schema:entity/automations, schema:entity/services

## service:util
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 85개): AwsCredentialsUtil.java
- 이어진 모듈: service:llm, service:search/opensearch, service:search/vector/client, schema:security/credentials
