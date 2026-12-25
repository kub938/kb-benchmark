# 영역: security

Authentication, authorization, policies, roles, bots, tokens, SCIM.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:auth
로그인 성공 시 돌려주는 JWT 토큰 응답 모델 JwtResponse 를 담은 인증 모듈.
- 파일 1개
- 이어진 모듈: service:security/auth, service:resources/teams, service:security

## service:fernet
Fernet 암호화. Fernet 이 문자열 비밀값을 암호화하고 복호화하며, KeyRing 이 설정된 키 목록에서 기본 키로 봉인하고 여러 키로 토큰을 열어 본다.
- 파일 3개
- 이어진 모듈: service:fernet/rotation, service:secrets, service:secrets/masker, service:alerting/channel

## service:fernet/rotation
Fernet 키 교체 도구. FernetKeyRotation 이 SQL 테이블과 Redis 의 저장된 토큰을 기본 키로 다시 암호화하고, FernetSweep 과 FernetTokens 가 토큰을 찾아 분류한다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RedisTokenStore.java, VersionsStore.java); 새 이름: compareAndSetStored, stored, decoded, bindableId
- 이어진 모듈: service:fernet, service:cache, service:jdbi3/locator, service:security/session

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 6개 (폴더 전체 224개): AccessControlDAOs.java, BotRepository.java, OAuthDAOs.java, PolicyRepository.java, RoleRepository.java, TokenRepository.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:util, service:, service:jdbi3/locator

## service:jdbi3/oauth
OAuth 2.0 클라이언트, 인가 코드, 액세스와 리프레시 토큰, MCP 인증 요청을 DB 에 저장하는 레코드 클래스 OAuthRecords.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OAuthRecords.java); 새 이름: SsoTestLoginSession
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider

## service:resources/bots
봇 REST API. BotResource 가 봇을 조회, 생성, 수정, 삭제하고 BotMapper 가 요청을 Bot 엔터티로 바꾸며 BotUserSeeder 가 시작 때 봇 사용자를 시드한다.
- 파일 3개
- 이어진 모듈: service:jdbi3, schema:type, service:, schema:entity/teams

## service:resources/permissions
PermissionsResource 가 사용자 권한 API 를 제공한다. 리소스별 권한 조회, 엔티티 유형 필드 권한, 정책 기준 권한과 권한 평가 디버그를 맡는다.
- 파일 1개
- 이어진 모듈: service:security/policyevaluator, service:, schema:entity/policies/accessControl, schema:type

## service:resources/policies
정책 REST API. PolicyResource 가 정책의 목록·조회·생성·수정과 정책 리소스 설명자, 조건 함수 목록(listPolicyFunctions)을 제공하고 기본 정책을 적재한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PolicyResource.java); 새 이름: search; 없어진 이름: upgrade
- 이어진 모듈: service:, schema:type, service:jdbi3, service:resources

## service:resources/rbac
RBAC 설정 REST API. RbacPreferencesResource 가 검색, 지식 그래프, 목록에서 역할과 정책을 적용할지 정하는 rbacPreferences 설정을 읽고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RbacPreferencesResource.java); 새 이름: answer
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:, service:resources, service:security

## service:resources/scim
ScimResource 가 SCIM 2.0 프로비저닝 API 를 제공한다. 사용자와 그룹의 목록·생성·수정·삭제·패치를 처리하고 ServiceProviderConfig 와 SCIM 활성 여부를 확인한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ScimResource.java); 이름은 그대로
- 이어진 모듈: schema:api/scim, service:security, service:security/policyevaluator, schema:type

## service:scim
SCIM 사용자와 그룹 프로비저닝 작업을 정의한 ScimProvisioningService 인터페이스. 외부 ID 공급자가 호출하는 계정 동기화 계약을 담는다.
- 파일 1개
- 이어진 모듈: schema:api/scim, service:resources/scim, service:scim/impl

## service:scim/impl
ScimProvisioningService 의 기본 구현 DefaultScimProvisioningService. 사용자와 그룹의 목록, 생성, 조회, 패치, 수정, 삭제 메서드를 두며 지원하지 않는 동작은 notImplemented 로 응답한다.
- 파일 1개
- 이어진 모듈: schema:api/scim, service:scim

## service:security
서버 인증과 인가. JwtFilter 가 토큰을 검증하고, DefaultAuthorizer 가 권한을 판단하며, OIDC 로그인 서블릿, 봇 가장(Impersonation), 키 집합 조회를 맡는다.
- 파일 67개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(AuthenticationCodeFlowHandler.java, ColumnFieldAccess.java, DefaultAuthorizer.java, JwtFilter.java, LocalJwkProvider.java, PagePermissionsResolver.java 외 1개); 새 이름: readableSortBy, jwkValues, putIfPresent, resolveByIds, distinctIds, isPermittedAny
- 이어진 모듈: service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:security/auth, service:security/policyevaluator

## service:security/auth
인증 방식별 처리. Basic, LDAP, SAML 의 AuthServletHandler 와 Authenticator, 로그인 시도 차단(LoginAttemptCache), SecurityConfigurationManager, 관리자용 Test Login 흐름(TestLoginService)을 포함한다.
- 파일 29개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(LdapAuthenticator.java, SecurityConfigurationManager.java); 새 이름: warnWhenAnyCertificateIsTrusted, isOidcProvider
- 이어진 모듈: service:security, schema:auth, schema:configuration, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## service:security/auth/validator
SSO 설정 검증기. Auth0, Azure, Cognito, Okta, Google, 사용자 지정 OIDC 의 클라이언트와 JWKS URL 을 확인하고 SamlValidator 가 SAML IdP 인증서와 로그인 응답을 점검한다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GoogleAuthValidator.java); 이름은 그대로
- 이어진 모듈: service:util, common/src/main/java/org/openmetadata/common/utils, service:jdbi3, schema:configuration

## service:security/credentials
토큰 자격 검증 캐시. CredentialVerifier 가 DB 의 JdbiCredentialSource 를 읽어 OpenMetadata 발급 토큰의 유효성과 폐기를 확인하고 CredentialVerificationConfig 로 설정한다.
- 파일 17개
- 이어진 모듈: service:, service:jdbi3, service:security, service:cache

## service:security/jwt
JWT 발급과 서명. JWTTokenGenerator 가 사용자와 봇, 세션 토큰을 만들고 BotTokenRegenerator 가 봇 토큰을 다시 발급하며 InternalActionTokenSigner 가 용도 한정 토큰에 서명한다. JWKS 응답 모델도 있다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:security, service:jdbi3, service:util, service:security/auth

## service:security/listaccess
목록 조회의 행 단위 접근 제어. RowFilterCompiler 와 ListAccess 가 정책을 RowPredicate 로 바꾸고, SqlRowFilterRenderer 가 SQL WHERE 로, 다른 렌더러가 검색과 Fuseki 질의로 바꾼다.
- 파일 24개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:search/security, service:security/policyevaluator, service:search, service:

## service:security/mask
민감 정보 마스킹. PIIMasker 가 PII 컬럼의 샘플 데이터와 프로파일을 가리고 TestCaseSearchMasker 와 TestCaseAggregationMasker 가 권한 없는 사용자의 테스트 케이스 검색, 집계 결과를 가린다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PIIMasker.java); 새 이름: isColumnMasked
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/data, schema:tests

## service:security/policyenforcement
정책 적용 범위 설정. PolicyEnforcement 가 rbacPreferences 설정을 읽어 검색, 지식 그래프, 목록 같은 노출 지점마다 역할과 정책을 적용할지 알려 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PolicyEnforcement.java); 새 이름: enabledIn
- 이어진 모듈: service:resources/settings, service:rdf, service:resources/rbac, service:search

## service:security/policyevaluator
정책 평가 엔진. PolicyEvaluator 와 CompiledRule 이 SpEL 규칙을 평가하고 RuleEvaluator 의 isOwner, matchAnyTag 같은 조건 함수, SubjectContext, SubjectCache, ResourceContext 류가 주체와 대상을 제공한다.
- 파일 30개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 10개 바뀜(CompiledRule.java, CreateResourceContext.java, ExpressionValidator.java, OperationContext.java, PolicyEvaluator.java, ResourceContext.java 외 4개); 새 이름: appliesTo, matchesOperation, governedEntityDomains, hasConditionalAllow, isConditionalAllow, isTypeLevel, PolicyStamp, membershipGeneration, newPoliciesCache, cachedPolicyStamp, userPolicyShardGeneration, policyLoadRevision 외 15개
- 이어진 모듈: service:jdbi3, schema:type, service:security, service:resources/ontology

## service:security/saml
SAML 로그인 서블릿. 로그인, 로그아웃, ACS(SamlAssertionConsumerServlet), 메타데이터, 토큰 갱신을 처리하고 SamlSettingsHolder 가 설정을 만들며 SamlResponseValidator 가 응답을, JwtTokenCacheManager 가 로그아웃 토큰을 검사한다.
- 파일 12개
- 이어진 모듈: service:security, service:security/auth, service:, common/src/main/java/org/openmetadata/common/utils

## service:security/session
로그인 세션 저장소. SessionService 가 UserSession 을 만들고 갱신하며, JdbcSessionStore 와 RedisSessionStore 가 저장하고 SessionCookieUtil 이 세션 쿠키를 다룬다.
- 파일 16개
- 이어진 모듈: service:security/auth, service:security, service:socket, common/src/main/java/org/openmetadata/common/utils

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 9개 (폴더 전체 104개): AuthenticationMechanismBuilder.java, LdapUtil.java, OAuth2TokenManager.java, OutboundUrlBlockedException.java, OutboundUrlPolicy.java, OutboundUrlPolicyFilter.java, PasswordUtil.java, TokenUtil.java, URLValidator.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:auth, service:security/auth, schema:configuration/ldapTrustStoreConfig, service:alerting/channel/webhook
