# 영역: security

Authentication, authorization, policies, roles, bots, tokens, SCIM.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:auth
로그인 성공 시 돌려주는 JWT 토큰 응답 모델 JwtResponse 를 담은 인증 모듈.
- 파일 1개
- 이어진 모듈: service:security/auth, service:resources/teams, service:security

## service:fernet
Fernet 대칭키로 비밀 값을 암호화하고 복호화하는 Fernet 클래스. encrypt, decrypt, encryptIfApplies, 기본 키로 복호화하는 decryptWithPrimaryKey 를 제공한다.
- 파일 1개
- 이어진 모듈: service:secrets/masker, service:, service:alerting/channel/webhook, service:secrets

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 6개 (폴더 전체 187개): AccessControlDAOs.java, BotRepository.java, OAuthDAOs.java, PolicyRepository.java, RoleRepository.java, TokenRepository.java
- 이어진 모듈: schema:type, service:util, service:, service:jdbi3/locator

## service:jdbi3/oauth
OAuth 2.0 클라이언트, 인가 코드, 액세스와 리프레시 토큰, MCP 인증 요청, SSO Test Login 세션(SsoTestLoginSession)을 DB 에 저장하는 레코드 클래스 OAuthRecords.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider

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
인증과 인가 핵심 모듈. JwtFilter 토큰 검증, DefaultAuthorizer, AuthenticationCodeFlowHandler OIDC 로그인, 서블릿 핸들러, 봇 가장(Impersonation*) 처리, 활성 도메인·페르소나 컨텍스트를 둔다.
- 파일 49개
- 이어진 모듈: service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:security/auth, service:

## service:security/auth
로그인 방식별 인증 처리. BasicAuthenticator, LdapAuthenticator, SamlAuthServletHandler, 로그인 시도 제한, 사용자·봇 토큰 캐시와 관리자용 Test Login 흐름(TestLogin*)을 맡는다.
- 파일 29개
- 이어진 모듈: service:security, schema:auth, schema:configuration, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## service:security/auth/validator
인증 설정 검증기. Auth0, Azure, Cognito, Google, Okta, 사용자 정의 OIDC, SAML 설정의 클라이언트 ID, 비밀, 디스커버리 엔드포인트, 인증서를 점검한다.
- 파일 8개
- 이어진 모듈: service:util, common/src/main/java/org/openmetadata/common/utils, service:jdbi3, schema:configuration

## service:security/jwt
OpenMetadata가 발급하는 JWT를 만들고 공개 키를 제공한다. JWTTokenGenerator가 토큰과 JWKS 응답을 만들며 설정된 이메일 클레임(putConfiguredEmailClaim)을 넣고, InternalActionTokenSigner가 용도 한정 토큰에 서명한다.
- 파일 4개
- 이어진 모듈: service:security/auth, service:security, service:util, service:

## service:security/mask
민감 정보(PII) 마스킹. PIIMasker 가 PII 태그가 붙은 컬럼의 샘플 데이터, 프로파일, 테스트 케이스, 쿼리 값을 권한 없는 사용자에게 가려 준다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:type, service:util

## service:security/policyevaluator
정책 평가 엔진. PolicyEvaluator, CompiledRule, RuleEvaluator의 SpEL 조건(isOwner, matchAnyTag 등), SubjectContext, SubjectCache, 팀 계층 해석, 권한 디버그 서비스, 리소스 컨텍스트를 둔다.
- 파일 29개
- 이어진 모듈: service:jdbi3, schema:type, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:resources/ontology

## service:security/saml
SAML 로그인 서블릿. SamlLoginServlet, SamlAssertionConsumerServlet, SamlLogoutServlet, SamlMetadataServlet, SamlSettingsHolder, 토큰 갱신, TestLoginSamlHandler를 제공한다.
- 파일 9개
- 이어진 모듈: service:security, service:, service:security/auth, schema:configuration

## service:security/session
사용자 세션 저장과 관리. SessionService 가 세션 생성, 활성화, 갱신 리스, 만료를 처리하고 제공자 토큰 갱신(ProviderTokenUpdate, withProviderTokens)을 반영한다. JdbcSessionStore 와 RedisSessionStore 가 UserSession 을 저장하고 SessionCookieUtil 이 쿠키를 다룬다.
- 파일 12개
- 이어진 모듈: service:security/auth, service:security, service:socket, service:jdbi3

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 10개 (폴더 전체 92개): AuthenticationMechanismBuilder.java, AzureTokenProvider.java, LdapUtil.java, OAuth2TokenManager.java, OutboundUrlBlockedException.java, OutboundUrlPolicy.java, OutboundUrlPolicyFilter.java, PasswordUtil.java, TokenUtil.java, URLValidator.java
- 이어진 모듈: schema:auth, service:security/auth, schema:configuration/ldapTrustStoreConfig, service:alerting/channel/webhook
