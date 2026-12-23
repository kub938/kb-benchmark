# openmetadata-service/src/main/java/org/openmetadata/service/security/jwt

OpenMetadata가 발급하는 JWT를 만들고 공개 키를 제공한다. JWTTokenGenerator가 토큰과 JWKS 응답을 만들고, 설정된 이메일 클레임을 토큰에 넣는 putConfiguredEmailClaim 을 두며, InternalActionTokenSigner가 용도 한정 토큰에 서명한다.

## InternalActionTokenSigner.java
- 이 파일을 씀 (1): service:ontology/ OntologyImpactService.java
- 이 파일이 씀 (1): service:security/jwt/ JWTTokenGenerator.java

## JWKSKey.java
- 이 파일을 씀 (2): service:security/jwt/ JWKSResponse.java, JWTTokenGenerator.java

## JWKSResponse.java
- 이 파일을 씀 (2): service:resources/system/ ConfigResource.java; service:security/jwt/ JWTTokenGenerator.java
- 이 파일이 씀 (1): service:security/jwt/ JWKSKey.java

## JWTTokenGenerator.java
- 이 파일을 씀 (20): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:/ OpenMetadataApplication.java; service:jdbi3/ AppRepository.java; service:resources/system/ ConfigResource.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java, LocalJwkProvider.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginService.java; service:security/jwt/ InternalActionTokenSigner.java; service:security/saml/ JwtTokenCacheManager.java; service:socket/ SocketAddressFilter.java; service:util/ OpenMetadataOperations.java, UserUtil.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ AuthenticationException.java, JwtFilter.java, SecurityUtil.java; service:security/jwt/ JWKSKey.java, JWKSResponse.java; service:util/ UserUtil.java
- 쓰는 스키마 (5): schema:auth/ jwtAuth.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, jwtTokenConfiguration.json; schema:entity/teams/ user.json
