# openmetadata-service/src/main/java/org/openmetadata/service/security/jwt

JWT 발급과 서명. JWTTokenGenerator 가 사용자와 봇, 세션 토큰을 만들고 BotTokenRegenerator 가 봇 토큰을 다시 발급하며 InternalActionTokenSigner 가 용도 한정 토큰에 서명한다. JWKS 응답 모델도 있다.

## BotTokenRegenerator.java
- 이 파일을 씀 (2): service:security/jwt/ PersonalAccessTokenRegenerator.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (12): service:/ Entity.java; service:exception/ PreconditionFailedException.java; service:jdbi3/ BotRepository.java, ListFilter.java, UserRepository.java, EntityRepository.java; service:secrets/ SecretsManager.java; service:security/ AuthenticationException.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ RestUtil.java, UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:auth/ jwtAuth.json; schema:entity/ bot.json; schema:entity/teams/ user.json; schema:type/ changeEventType.json, include.json

## InternalActionTokenSigner.java
- 이 파일을 씀 (1): service:ontology/ OntologyImpactService.java
- 이 파일이 씀 (1): service:security/jwt/ JWTTokenGenerator.java

## JWKSKey.java
- 이 파일을 씀 (3): service:security/ LocalJwkProvider.java; service:security/jwt/ JWKSResponse.java, JwtSigningKey.java

## JWKSResponse.java
- 이 파일을 씀 (2): service:resources/system/ ConfigResource.java; service:security/jwt/ JWTTokenGenerator.java
- 이 파일이 씀 (1): service:security/jwt/ JWKSKey.java

## JWTTokenGenerator.java
- 이 파일을 씀 (26): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage/ McpCaller.java; service:/ OpenMetadataApplication.java; service:jdbi3/ AppRepository.java, SystemRepository.java; service:resources/system/ ConfigResource.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java, JwtIdentityResolver.java, LocalJwkProvider.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginService.java; service:security/jwt/ BotTokenRegenerator.java, InternalActionTokenSigner.java, JwtSigningKey.java, PersonalAccessTokenRegenerator.java; service:socket/ SocketAddressFilter.java; service:util/ OpenMetadataOperations.java, UserUtil.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ AuthenticationException.java, JwtFilter.java, SecurityUtil.java; service:security/jwt/ JWKSResponse.java, JwtSigningKey.java; service:util/ UserUtil.java
- 쓰는 스키마 (5): schema:auth/ jwtAuth.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, jwtTokenConfiguration.json; schema:entity/teams/ user.json

## JwtSigningKey.java
- 이 파일을 씀 (5): service:jdbi3/ SystemRepository.java; service:security/ JwtFilter.java, LocalJwkProvider.java; service:security/jwt/ JWTTokenGenerator.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:security/ AuthenticationException.java; service:security/jwt/ JWKSKey.java, JWTTokenGenerator.java, MlDsaJwtAlgorithm.java
- 쓰는 스키마 (2): schema:configuration/ authenticationConfiguration.json, jwtTokenConfiguration.json

## MlDsaJwtAlgorithm.java
- 이 파일을 씀 (1): service:security/jwt/ JwtSigningKey.java

## PersonalAccessTokenRegenerator.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (9): service:exception/ EntityNotFoundException.java; service:jdbi3/ TokenRepository.java, UserRepository.java, EntityRepository.java; service:security/ AuthenticationException.java; service:security/jwt/ BotTokenRegenerator.java, JWTTokenGenerator.java; service:util/ UserUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ TokenInterface.java
- 쓰는 스키마 (6): schema:auth/ emailVerificationToken.json, jwtAuth.json, personalAccessToken.json, serviceTokenEnum.json; schema:entity/teams/ user.json; schema:type/ include.json
