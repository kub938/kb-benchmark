# openmetadata-service/src/main/java/org/openmetadata/service/security/auth

로그인 방식별 인증 처리. BasicAuthenticator, LdapAuthenticator, SamlAuthServletHandler, LoginAttemptCache, BotTokenCache, UserTokenCache, SecurityConfigurationManager, UserActivityTracker가 있다.

## AuthenticatorHandler.java
- 이 파일을 씀 (10): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:/ OpenMetadataApplication.java; service:resources/ CollectionRegistry.java; service:resources/teams/ UserResource.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java, NoopAuthenticator.java, SecurityConfigurationManager.java
- 이 파일이 씀 (7): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ UserUtil.java
- 쓰는 스키마 (10): schema:api/teams/ createUser.json; schema:auth/ changePasswordRequest.json, jwtAuth.json, loginRequest.json, passwordResetRequest.json, refreshToken.json, registrationRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:entity/teams/ user.json

## BasicAuthServletHandler.java
- 이 파일을 씀 (1): service:security/ AuthServeletHandlerFactory.java
- 이 파일이 씀 (18): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java, EntityRepository.java; service:security/ AuthServeletHandler.java, SecurityUtil.java; service:security/auth/ BasicAuthenticator.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:auth/ loginRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## BasicAuthenticator.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/auth/ BasicAuthServletHandler.java
- 이 파일이 씀 (28): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ TokenRepository.java, UserRepository.java, EntityRepository.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationException.java, SecurityUtil.java; service:security/auth/ AuthenticatorHandler.java, LoginAttemptCache.java, SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ EntityUtil.java, PasswordUtil.java, RestUtil.java, TokenUtil.java, UserUtil.java; service:util/email/ EmailUtil.java, TemplateConstants.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ TokenInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (14): schema:api/teams/ createUser.json; schema:auth/ basicAuth.json, changePasswordRequest.json, emailVerificationToken.json, jwtAuth.json, loginRequest.json, passwordResetRequest.json, passwordResetToken.json, refreshToken.json, registrationRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authorizerConfiguration.json; schema:entity/teams/ user.json

## BotTokenCache.java
- 이 파일을 씀 (3): service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:security/ JwtFilter.java
- 이 파일이 씀 (9): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:secrets/ SecretsManager.java, SecretsManagerFactory.java; service:security/auth/ CredentialTokenState.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:auth/ jwtAuth.json; schema:entity/teams/ user.json; schema:type/ include.json

## CatalogSecurityContext.java
- 이 파일을 씀 (38): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts/ DefaultPromptsContext.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools/ CommonUtils.java, CompanyContextTool.java, CreateEntityTool.java, CreateTestCaseTool.java, DefaultToolContext.java, DescribeEntityTypeTool.java, EntityNeighborhoodTool.java, FindByTagTool.java, FindContextTool.java, GetEntityTool.java, GetLineageTool.java, GetPersonaContextTool.java, GetUserContextTool.java, LineageTool.java, McpTool.java, OntologyDescribeTool.java, PatchEntityTool.java, PersonaSearchScope.java, RdfMcpTool.java, RootCauseAnalysisTool.java, SearchMetadataTool.java, SemanticSearchTool.java, ShaclValidateTool.java, SparqlQueryTool.java, TestDefinitionsTool.java, TypedMcpTool.java; service:resources/rdf/ RdfResource.java; service:resources/teams/ UserResource.java; service:security/ CatalogOpenIdAuthorizationRequestFilter.java, DefaultAuthorizer.java, ImpersonationRestrictionFilter.java, JwtFilter.java, NoopFilter.java, SecurityUtil.java; service:security/auth/ UserActivityFilter.java; service:util/ UserUtil.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java

## CredentialTokenState.java
- 이 파일을 씀 (2): service:security/auth/ BotTokenCache.java, UserTokenCache.java
- 이 파일이 씀 (4): service:cache/ CacheBundle.java, CacheConfig.java, CacheKeys.java, CacheProvider.java

## LdapAuthServletHandler.java
- 이 파일을 씀 (1): service:security/ AuthServeletHandlerFactory.java
- 이 파일이 씀 (19): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ UserRepository.java, EntityRepository.java; service:security/ AuthServeletHandler.java, SecurityUtil.java; service:security/auth/ LdapAuthenticator.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (6): schema:auth/ loginRequest.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json

## LdapAuthenticator.java
- 이 파일을 씀 (2): service:/ OpenMetadataApplication.java; service:security/auth/ LdapAuthServletHandler.java
- 이 파일이 씀 (24): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ RoleRepository.java, TokenRepository.java, UserRepository.java, EntityRepository.java; service:security/ AuthenticationException.java, EmailFirstUserProvisioner.java, SecurityUtil.java; service:security/auth/ AuthenticatorHandler.java, LoginAttemptCache.java, SecurityConfigurationManager.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ LdapUtil.java, TokenUtil.java, UserUtil.java; service:util/email/ EmailUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ TokenInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (14): schema:api/teams/ createUser.json; schema:auth/ emailVerificationToken.json, jwtAuth.json, loginRequest.json, refreshToken.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, ldapConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:entity/teams/ role.json, user.json; schema:type/ entityReference.json

## LoginAttemptCache.java
- 이 파일을 씀 (4): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java; service:jdbi3/ SystemRepository.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java
- 이 파일이 씀 (1): service:resources/settings/ SettingsCache.java
- 쓰는 스키마 (2): schema:configuration/ loginConfiguration.json; schema:settings/ settings.json

## NoopAuthenticator.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (5): service:/ OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java; service:security/auth/ AuthenticatorHandler.java
- 쓰는 스키마 (2): schema:auth/ loginRequest.json; schema:entity/teams/ user.json

## SamlAuthServletHandler.java
- 이 파일을 씀 (2): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:security/ AuthServeletHandlerFactory.java
- 이 파일이 씀 (21): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:audit/ AuditLogRepository.java; service:auth/ JwtResponse.java; service:exception/ AuthenticationException.java; service:jdbi3/ UserRepository.java; service:security/ AuthServeletHandler.java, AuthServeletHandlerRegistry.java, EmailFirstUserProvisioner.java, SamlIdentityResolver.java, SecurityUtil.java; service:security/jwt/ JWTTokenGenerator.java; service:security/policyevaluator/ SubjectCache.java; service:security/saml/ SamlSettingsHolder.java; service:security/session/ SessionRefreshInProgressException.java, SessionService.java, SessionStatus.java, UserSession.java; service:util/ TokenUtil.java, UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (9): schema:api/teams/ createUser.json; schema:auth/ jwtAuth.json, refreshToken.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/teams/ user.json; schema:security/client/ samlSSOClientConfig.json; schema:type/ include.json

## SecurityConfigurationManager.java
- 이 파일을 씀 (18): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ BasicAuthLoginServlet.java, McpCallbackServlet.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:migration/api/ MigrationProcessImpl.java; service:resources/system/ ConfigResource.java, SystemResource.java; service:resources/teams/ UserResource.java; service:security/ AuthServeletHandlerFactory.java, AuthenticationCodeFlowHandler.java; service:security/auth/ BasicAuthenticator.java, LdapAuthenticator.java; service:security/saml/ SamlSettingsHolder.java; service:util/ OpenMetadataOperations.java, UserUtil.java
- 이 파일이 씀 (6): service:/ Entity.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java; service:exception/ AuthenticationException.java; service:resources/settings/ SettingsCache.java; service:security/auth/ AuthenticatorHandler.java
- 쓰는 스키마 (6): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, mcpConfiguration.json, securityConfiguration.json; schema:entity/services/connections/metadata/ openMetadataConnection.json; schema:settings/ settings.json

## TestLoginService.java
- 이 파일을 씀 (1): service:resources/system/ SystemResource.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ JwtFilter.java, JwtIdentityResolver.java, SecurityUtil.java; service:security/jwt/ JWTTokenGenerator.java
- 쓰는 스키마 (4): schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json, securityConfiguration.json; schema:system/ testLoginResult.json

## UserActivityFilter.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplication.java
- 이 파일이 씀 (2): service:security/auth/ CatalogSecurityContext.java, UserActivityTracker.java

## UserActivityTracker.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:jdbi3/ UserRepository.java; service:security/auth/ UserActivityFilter.java
- 이 파일이 씀 (2): service:/ Entity.java; service:jdbi3/ UserRepository.java

## UserTokenCache.java
- 이 파일을 씀 (3): service:jdbi3/ UserRepository.java; service:resources/teams/ UserResource.java; service:security/ JwtFilter.java
- 이 파일이 씀 (8): service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:jdbi3/ TokenRepository.java, UserRepository.java; service:resources/teams/ UserResource.java; service:security/auth/ CredentialTokenState.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ TokenInterface.java
- 쓰는 스키마 (4): schema:auth/ emailVerificationToken.json, personalAccessToken.json; schema:entity/teams/ user.json; schema:type/ include.json
