# openmetadata-service/src/main/java/org/openmetadata/service/security/auth

인증 방식별 처리. Basic, LDAP, SAML 의 AuthServletHandler 와 Authenticator, 로그인 시도 차단(LoginAttemptCache), SecurityConfigurationManager, 관리자용 Test Login 흐름(TestLoginService)을 포함한다.

## ActiveProviderValidator.java
- 이 파일을 씀 (3): service:config/source/ SettingsSourceService.java; service:jdbi3/ SystemRepository.java; service:resources/system/ SystemResource.java
- 이 파일이 씀 (1): service:util/ ValidatorUtil.java
- 쓰는 스키마 (5): schema:configuration/ authenticationConfiguration.json, ldapConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:security/client/ oidcClientConfig.json, samlSSOClientConfig.json

## AuthenticatorHandler.java
- 이 파일을 씀 (8): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:/ OpenMetadataApplication.java; service:resources/ CollectionRegistry.java; service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java, NoopAuthenticator.java, SecurityConfigurationManager.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ UserUtil.java
- 쓰는 스키마 (10): schema:api/teams/ createUser.json; schema:auth/ changePasswordRequest.json, jwtAuth.json, loginRequest.json, passwordResetRequest.json, refreshToken.json, registrationRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:entity/teams/ user.json

## BasicAuthServletHandler.java
- 이 파일을 씀 (1): service:security/ AuthServeletHandlerFactory.java
- 이 파일이 씀 (19): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java, EntityRepository.java; service:security/ AuthServeletHandler.java, NoopAuthServeletHandler.java, SecurityUtil.java; service:security/auth/ BasicAuthenticator.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:auth/ loginRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## BasicAuthenticator.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:security/auth/ BasicAuthServletHandler.java, TestLoginCredentialHandler.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ TokenRepository.java, UserRepository.java, EntityRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationException.java, SecurityUtil.java; service:security/auth/ AuthenticatorHandler.java, LoginAttemptCache.java, SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ EntityUtil.java, PasswordUtil.java, RestUtil.java, TokenUtil.java, UserUtil.java; service:util/email/ EmailUtil.java, TemplateConstants.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ TokenInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (15): schema:api/teams/ createUser.json; schema:auth/ basicAuth.json, changePasswordRequest.json, emailVerificationToken.json, jwtAuth.json, loginRequest.json, passwordResetRequest.json, passwordResetToken.json, refreshToken.json, registrationRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## BotTokenCache.java
- 이 파일이 씀 (9): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:util/ EntityUtil.java, FreshReadScope.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:auth/ jwtAuth.json; schema:entity/teams/ user.json; schema:type/ include.json

## CatalogSecurityContext.java
- 이 파일을 씀 (45): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java, CreateEntityTool.java, CreateTermRelationTool.java, CreateTestCaseTool.java, DefaultToolContext.java, DescribeEntityTypeTool.java, EntityNeighborhoodTool.java, FindByTagTool.java, FindContextTool.java, GetConceptContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, McpTool.java, OntologyDescribeTool.java, PatchEntityTool.java, PersonaSearchScope.java, RdfMcpTool.java, ReadableTestDefinitions.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, ShaclValidateTool.java, SparqlQueryTool.java, TestDefinitionsTool.java, TypedMcpTool.java; service:resources/ai/ AIGovernanceAssetReader.java; service:resources/rdf/ RdfResource.java; service:resources/teams/ TeamGrantAuthorizer.java, UserResource.java; service:search/lineage/ SearchLineagePermissionFilter.java; service:search/security/ ContextMemorySearchEvidence.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, DefaultAuthorizer.java, JwtFilter.java, NoopFilter.java, SecurityUtil.java; service:security/auth/ UserActivityFilter.java; service:util/ EntityUtil.java, UserUtil.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## JdbiTestLoginSessionStore.java
- 이 파일을 씀 (2): service:security/auth/ TestLoginRoundTrip.java, TestLoginSessionSweeper.java
- 이 파일이 씀 (9): service:/ Entity.java; service:jdbi3/ CollectionDAO.java, OAuthDAOs.java; service:jdbi3/oauth/ OAuthRecords.java; service:security/auth/ TestLoginPendingState.java, TestLoginSessionEntry.java, TestLoginSessionStore.java, TestLoginSessions.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:system/ testLoginResult.json

## LdapAuthServletHandler.java
- 이 파일을 씀 (1): service:security/ AuthServeletHandlerFactory.java
- 이 파일이 씀 (20): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ UserRepository.java, EntityRepository.java; service:security/ AuthServeletHandler.java, NoopAuthServeletHandler.java, SecurityUtil.java; service:security/auth/ LdapAuthenticator.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:auth/ loginRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## LdapAuthenticator.java
- 이 파일을 씀 (5): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:/ OpenMetadataApplication.java; service:security/auth/ LdapAuthServletHandler.java, LdapDirectoryValidation.java, TestLoginCredentialHandler.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ RoleRepository.java, TokenRepository.java, UserRepository.java, EntityRepository.java; service:security/ AuthenticationException.java, EmailFirstUserProvisioner.java, SecurityUtil.java; service:security/auth/ AuthenticatorHandler.java, LoginAttemptCache.java, SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ LdapUtil.java, TokenUtil.java, UserUtil.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ TokenInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (14): schema:api/teams/ createUser.json; schema:auth/ emailVerificationToken.json, jwtAuth.json, loginRequest.json, refreshToken.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, ldapConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ role.json, user.json; schema:type/ entityReference.json

## LdapDirectoryValidation.java
- 이 파일을 씀 (1): service:jdbi3/ SystemRepository.java
- 이 파일이 씀 (2): service:security/auth/ LdapAuthenticator.java, TestLoginService.java
- 쓰는 스키마 (2): schema:configuration/ ldapConfiguration.json; schema:system/ validationResponse.json

## LoginAttemptCache.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:jdbi3/ SystemRepository.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java
- 이 파일이 씀 (1): service:resources/settings/ SettingsCache.java
- 쓰는 스키마 (2): schema:configuration/ loginConfiguration.json; schema:settings/ settings.json

## NoopAuthenticator.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:/ OpenMetadataApplication.java
- 이 파일이 씀 (5): service:/ OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:security/auth/ AuthenticatorHandler.java
- 쓰는 스키마 (2): schema:auth/ loginRequest.json; schema:entity/teams/ user.json

## SamlAuthServletHandler.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:security/ AuthServeletHandlerFactory.java; service:security/saml/ SamlAssertionConsumerServlet.java, SamlLoginCompletionServlet.java
- 이 파일이 씀 (26): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ AuthenticationException.java, EntityNotFoundException.java; service:jdbi3/ EntityRepository.java, UserRepository.java; service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, EmailFirstUserProvisioner.java, SamlIdentityResolver.java, SecurityUtil.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/saml/ SamlLoginCompletionServlet.java, SamlResponseValidator.java, SamlSettingsHolder.java; service:security/session/ SessionCookieUtil.java, SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ TokenUtil.java, UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/teams/ createUser.json; schema:auth/ jwtAuth.json, refreshToken.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json; schema:security/client/ samlSSOClientConfig.json; schema:type/ include.json

## SecurityConfigurationManager.java
- 이 파일을 씀 (26): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpAvailabilityFilter.java, McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ AuthorizationHandler.java, BasicAuthLoginServlet.java, McpCallbackServlet.java, RegistrationHandler.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/util/ McpResponseTrim.java; service:/ OpenMetadataApplication.java; service:config/source/ LocalSettingsRefresher.java; service:jdbi3/ SystemRepository.java, UserRepository.java; service:migration/api/ MigrationProcessImpl.java; service:resources/bots/ BotResource.java; service:resources/system/ ConfigResource.java, SystemResource.java; service:resources/teams/ TeamResource.java, UserResource.java; service:security/ AuthServeletHandlerFactory.java, DefaultAuthorizer.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java; service:security/saml/ SamlSettingsHolder.java; service:util/ OpenMetadataOperations.java, UserUtil.java
- 이 파일이 씀 (8): service:/ Entity.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java; service:config/source/ ConfigSources.java; service:exception/ AuthenticationException.java; service:resources/settings/ SettingsCache.java; service:security/auth/ AuthenticatorHandler.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, mcpConfiguration.json, securityConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:settings/ settings.json

## TestLoginAccountChecks.java
- 이 파일을 씀 (1): service:security/auth/ TestLoginRoundTrip.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java; service:security/ AuthenticationException.java, EmailFirstUserProvisioner.java, SecurityUtil.java; service:security/auth/ TestLoginService.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, securityConfiguration.json; schema:entity/teams/ user.json; schema:system/ testLoginResult.json

## TestLoginCandidates.java
- 이 파일을 씀 (1): service:resources/system/ SystemResource.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:secrets/masker/ PasswordEntityMasker.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (7): schema:configuration/ authenticationConfiguration.json, ldapConfiguration.json, securityConfiguration.json; schema:configuration/ldapTrustStoreConfig/ customTrustManagerConfig.json, truststoreConfig.json; schema:security/client/ oidcClientConfig.json, samlSSOClientConfig.json

## TestLoginCredentialHandler.java
- 이 파일을 씀 (1): service:security/auth/ TestLoginRoundTrip.java
- 이 파일이 씀 (13): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ TokenRepository.java, UserRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationException.java, SecurityUtil.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java, TestLoginService.java, TestLoginStageRecorder.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:configuration/ authenticationConfiguration.json, ldapConfiguration.json, securityConfiguration.json; schema:entity/teams/ user.json; schema:system/ testLoginResult.json; schema:type/ entityReference.json

## TestLoginHandshake.java
- 이 파일을 씀 (4): service:security/ TestLoginOidcHandler.java; service:security/auth/ TestLoginPendingState.java, TestLoginRoundTrip.java, TestLoginSessionEntry.java

## TestLoginPendingState.java
- 이 파일을 씀 (1): service:security/auth/ JdbiTestLoginSessionStore.java
- 이 파일이 씀 (4): service:fernet/ Fernet.java; service:security/auth/ TestLoginHandshake.java, TestLoginSessionEntry.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:configuration/ securityConfiguration.json

## TestLoginRoundTrip.java
- 이 파일을 씀 (3): service:resources/system/ SystemResource.java; service:security/ AuthCallbackServlet.java; service:security/saml/ SamlAssertionConsumerServlet.java
- 이 파일이 씀 (13): service:/ Entity.java; service:jdbi3/ UserRepository.java; service:security/ TestLoginOidcHandler.java; service:security/auth/ JdbiTestLoginSessionStore.java, TestLoginAccountChecks.java, TestLoginCredentialHandler.java, TestLoginHandshake.java, TestLoginService.java, TestLoginSessionEntry.java, TestLoginSessionStore.java, TestLoginSessions.java, TestLoginStageRecorder.java; service:security/saml/ TestLoginSamlHandler.java
- 쓰는 스키마 (5): schema:configuration/ authenticationConfiguration.json, securityConfiguration.json; schema:system/ testLoginCredentialsRequest.json, testLoginResult.json, testLoginSession.json

## TestLoginService.java
- 이 파일을 씀 (7): service:resources/system/ SystemResource.java; service:security/ TestLoginOidcHandler.java; service:security/auth/ LdapDirectoryValidation.java, TestLoginAccountChecks.java, TestLoginCredentialHandler.java, TestLoginRoundTrip.java; service:security/saml/ TestLoginSamlHandler.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ JwtFilter.java, JwtIdentityResolver.java, OidcIdentityResolver.java, SamlIdentityResolver.java, SecurityUtil.java; service:security/auth/ TestLoginStageRecorder.java; service:security/jwt/ JWTTokenGenerator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, securityConfiguration.json; schema:system/ testLoginResult.json

## TestLoginSessionEntry.java
- 이 파일을 씀 (4): service:security/auth/ JdbiTestLoginSessionStore.java, TestLoginPendingState.java, TestLoginRoundTrip.java, TestLoginSessionStore.java
- 이 파일이 씀 (1): service:security/auth/ TestLoginHandshake.java
- 쓰는 스키마 (2): schema:configuration/ securityConfiguration.json; schema:system/ testLoginResult.json

## TestLoginSessionStore.java
- 이 파일을 씀 (2): service:security/auth/ JdbiTestLoginSessionStore.java, TestLoginRoundTrip.java
- 이 파일이 씀 (2): service:exception/ EntityNotFoundException.java; service:security/auth/ TestLoginSessionEntry.java
- 쓰는 스키마 (1): schema:system/ testLoginResult.json

## TestLoginSessionSweeper.java
- 이 파일이 씀 (1): service:security/auth/ JdbiTestLoginSessionStore.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java

## TestLoginSessions.java
- 이 파일을 씀 (4): service:security/ AuthCallbackServlet.java; service:security/auth/ JdbiTestLoginSessionStore.java, TestLoginRoundTrip.java; service:security/saml/ SamlAssertionConsumerServlet.java

## TestLoginStageRecorder.java
- 이 파일을 씀 (5): service:security/ TestLoginOidcHandler.java; service:security/auth/ TestLoginCredentialHandler.java, TestLoginRoundTrip.java, TestLoginService.java; service:security/saml/ TestLoginSamlHandler.java
- 쓰는 스키마 (1): schema:system/ testLoginResult.json

## UserActivityFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/auth/ CatalogSecurityContext.java, UserActivityTracker.java

## UserActivityTracker.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:security/auth/ UserActivityFilter.java
- 이 파일이 씀 (2): service:/ Entity.java; service:jdbi3/ UserRepository.java

## UserTokenCache.java
- 이 파일이 씀 (1): service:security/credentials/ Credentials.java
