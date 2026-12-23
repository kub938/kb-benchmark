# openmetadata-service/src/main/java/org/openmetadata/service/security/jwt

JWT 발급과 공개키 제공. JWTTokenGenerator 가 로그인, 세션, 봇, 가장(impersonation) 토큰을 만들고 getJWKSResponse 로 JWKSResponse 와 JWKSKey 를 구성한다.

## JWKSKey.java
- 이 파일을 씀 (2): service:security/jwt/ JWKSResponse.java, JWTTokenGenerator.java

## JWKSResponse.java
- 이 파일을 씀 (2): service:resources/system/ ConfigResource.java; service:security/jwt/ JWTTokenGenerator.java
- 이 파일이 씀 (1): service:security/jwt/ JWKSKey.java

## JWTTokenGenerator.java
- 이 파일을 씀 (19): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider/ UserSSOOAuthProvider.java; service:/ OpenMetadataApplication.java; service:jdbi3/ AppRepository.java; service:resources/system/ ConfigResource.java; service:resources/teams/ UserResource.java; service:security/ AuthenticationCodeFlowHandler.java, JwtFilter.java, LocalJwkProvider.java; service:security/auth/ AuthenticatorHandler.java, BasicAuthServletHandler.java, BasicAuthenticator.java, LdapAuthServletHandler.java, LdapAuthenticator.java, SamlAuthServletHandler.java, TestLoginService.java; service:security/saml/ JwtTokenCacheManager.java; service:socket/ SocketAddressFilter.java; service:util/ OpenMetadataOperations.java, UserUtil.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:security/ AuthenticationException.java; service:security/jwt/ JWKSKey.java, JWKSResponse.java; service:util/ UserUtil.java
- 쓰는 스키마 (5): schema:auth/ jwtAuth.json, serviceTokenEnum.json; schema:configuration/ authenticationConfiguration.json, jwtTokenConfiguration.json; schema:entity/teams/ user.json
