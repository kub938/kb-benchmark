# 영역: security

Authentication, authorization, policies, roles, bots, tokens, SCIM.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:auth
로그인 성공 시 돌려주는 JWT 토큰 응답 모델 JwtResponse 를 담은 인증 모듈.
- 파일 1개
- 이어진 모듈: service:security/auth, service:resources/teams, service:security

## service:fernet
Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies 와 웹훅 비밀키 암호화를 제공한다.
- 파일 1개
- 이어진 모듈: service:util, service:, service:jdbi3, schema:entity/events/authentication

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 4개 (폴더 전체 142개): BotRepository.java, PolicyRepository.java, RoleRepository.java, TokenRepository.java
- 이어진 모듈: schema:type, service:util, service:, service:security/policyevaluator

## service:jdbi3/oauth
OAuth 2.0 클라이언트, 인가 코드, 액세스와 리프레시 토큰, MCP 인증 요청을 DB 에 저장하는 레코드 클래스 OAuthRecords.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, service:jdbi3

## service:resources/bots
봇 계정 REST API. BotResource 가 봇의 목록·조회·생성·수정·삭제를 처리하고, BotMapper 가 봇과 연결된 사용자 관계를 확인해 엔티티로 변환한다.
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:type, service:, schema:entity/teams

## service:resources/permissions
PermissionsResource 가 사용자 권한 API 를 제공한다. 리소스별 권한 조회, 엔티티 유형 필드 권한, 정책 기준 권한과 권한 평가 디버그를 맡는다.
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, service:, schema:entity/policies/accessControl, schema:type

## service:resources/policies
정책 REST API. PolicyResource 가 정책의 목록·조회·생성·수정과 정책 리소스 설명자, 조건 함수 목록(listPolicyFunctions)을 제공하고 기본 정책을 적재한다.
- 파일 2개
- 이어진 모듈: service:, schema:type, service:jdbi3, service:resources

## service:resources/scim
ScimResource 가 SCIM 2.0 프로비저닝 API 를 제공한다. 사용자와 그룹의 목록·생성·수정·삭제·패치를 처리하고 ServiceProviderConfig 와 SCIM 활성 여부를 확인한다.
- 파일 1개
- 이어진 모듈: schema:api/scim, service:security/policyevaluator, schema:type, service:exception

## service:scim
SCIM 사용자와 그룹 프로비저닝 작업을 정의한 ScimProvisioningService 인터페이스. 외부 ID 공급자가 호출하는 계정 동기화 계약을 담는다.
- 파일 1개
- 이어진 모듈: schema:api/scim, service:resources/scim, service:scim/impl

## service:scim/impl
ScimProvisioningService 의 기본 구현 DefaultScimProvisioningService. 사용자와 그룹의 목록, 생성, 조회, 패치, 수정, 삭제 메서드를 두며 지원하지 않는 동작은 notImplemented 로 응답한다.
- 파일 1개
- 이어진 모듈: schema:api/scim, service:scim

## service:security
인증과 인가의 핵심 모듈. JwtFilter 가 토큰을 검증하고 DefaultAuthorizer 가 권한을 판정하며 AuthenticationCodeFlowHandler 와 Auth 서블릿이 OIDC 로그인, 로그아웃, 갱신을 처리한다.
- 파일 30개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:jdbi3, service:security/auth, service:

## service:security/auth
로그인 인증 방식 구현. BasicAuthenticator, LdapAuthenticator 와 SAML 핸들러가 로그인, 가입, 비밀번호 재설정, 토큰 갱신을 처리하며 SecurityConfigurationManager 가 보안 설정을 관리한다.
- 파일 15개
- 이어진 모듈: schema:auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:security, service:

## service:security/auth/validator
인증 설정 검증기. Auth0, Azure, Cognito, Google, Okta, 사용자 정의 OIDC, SAML 설정의 클라이언트 ID, 비밀, 디스커버리 엔드포인트, 인증서를 점검한다.
- 파일 8개
- 이어진 모듈: service:util, common/src/main/java/org/openmetadata/common/utils, service:jdbi3, schema:configuration

## service:security/jwt
JWT 발급과 공개키 제공. JWTTokenGenerator 가 로그인, 세션, 봇, 가장(impersonation) 토큰을 만들고 getJWKSResponse 로 JWKSResponse 와 JWKSKey 를 구성한다.
- 파일 3개
- 이어진 모듈: service:security/auth, service:security, service:util, service:

## service:security/mask
민감 정보(PII) 마스킹. PIIMasker 가 PII 태그가 붙은 컬럼의 샘플 데이터, 프로파일, 테스트 케이스, 쿼리 값을 권한 없는 사용자에게 가려 준다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:type, service:util

## service:security/policyevaluator
정책 평가 모듈. PolicyEvaluator, CompiledRule, RuleEvaluator 가 SpEL 조건으로 권한을 판단하고 SubjectContext 와 ResourceContext 가 대상 정보를 주며 PermissionDebugService 가 디버그 정보를 만든다.
- 파일 23개
- 이어진 모듈: service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, schema:type, service:resources/dqtests

## service:security/saml
SAML 로그인용 서블릿 모음. SamlLoginServlet, SamlAssertionConsumerServlet, SamlLogoutServlet, SamlMetadataServlet 이 IdP 와 연동하고 SamlSettingsHolder 가 설정을 보관한다.
- 파일 8개
- 이어진 모듈: service:security, service:, service:security/auth, schema:configuration

## service:security/session
사용자 세션 저장과 관리. SessionService 가 세션 생성, 활성화, 갱신 리스, 만료를 처리하고 JdbcSessionStore 와 RedisSessionStore 가 UserSession 을 저장하며 SessionCookieUtil 이 쿠키를 다룬다.
- 파일 12개
- 이어진 모듈: service:security/auth, service:security, service:socket, service:jdbi3

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 7개 (폴더 전체 85개): AuthenticationMechanismBuilder.java, AzureTokenProvider.java, LdapUtil.java, OAuth2TokenManager.java, PasswordUtil.java, TokenUtil.java, URLValidator.java
- 이어진 모듈: schema:auth, service:security/auth, schema:configuration/ldapTrustStoreConfig, service:notifications/recipients/context
