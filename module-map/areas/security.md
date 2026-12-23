# 영역: security

Authentication, authorization, policies, roles, bots, tokens, SCIM.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:auth
(설명 없음)
- 파일 1개
- 이어진 모듈: service:security/auth, service:resources/teams, service:security

## service:fernet
(설명 없음)
- 파일 1개
- 이어진 모듈: service:util, service:, service:jdbi3, schema:entity/events/authentication

## service:jdbi3
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 142개): BotRepository.java, PolicyRepository.java, RoleRepository.java, TokenRepository.java
- 이어진 모듈: schema:type, service:util, service:, service:security/policyevaluator

## service:jdbi3/oauth
(설명 없음)
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, service:jdbi3

## service:resources/bots
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:type, service:, schema:entity/teams

## service:resources/permissions
(설명 없음)
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, service:, schema:entity/policies/accessControl, schema:type

## service:resources/policies
(설명 없음)
- 파일 2개
- 이어진 모듈: service:, schema:type, service:jdbi3, service:resources

## service:resources/scim
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:api/scim, service:security/policyevaluator, schema:type, service:exception

## service:scim
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:api/scim, service:resources/scim, service:scim/impl

## service:scim/impl
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:api/scim, service:scim

## service:security
(설명 없음)
- 파일 30개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:jdbi3, service:security/auth, service:

## service:security/auth
(설명 없음)
- 파일 15개
- 이어진 모듈: schema:auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:security, service:

## service:security/auth/validator
(설명 없음)
- 파일 8개
- 이어진 모듈: service:util, common/src/main/java/org/openmetadata/common/utils, service:jdbi3, schema:configuration

## service:security/jwt
(설명 없음)
- 파일 3개
- 이어진 모듈: service:security/auth, service:security, service:util, service:

## service:security/mask
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:type, service:util

## service:security/policyevaluator
(설명 없음)
- 파일 23개
- 이어진 모듈: service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, schema:type, service:resources/dqtests

## service:security/saml
(설명 없음)
- 파일 8개
- 이어진 모듈: service:security, service:, service:security/auth, schema:configuration

## service:security/session
(설명 없음)
- 파일 12개
- 이어진 모듈: service:security/auth, service:security, service:socket, service:jdbi3

## service:util
(설명 없음)
- 이 영역의 파일 7개 (폴더 전체 85개): AuthenticationMechanismBuilder.java, AzureTokenProvider.java, LdapUtil.java, OAuth2TokenManager.java, PasswordUtil.java, TokenUtil.java, URLValidator.java
- 이어진 모듈: schema:auth, service:security/auth, schema:configuration/ldapTrustStoreConfig, service:notifications/recipients/context
