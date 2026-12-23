# openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators

OIDC ID 토큰을 JWKS 서명으로 검증하는 IdTokenValidator. validateAndDecode 가 토큰을 해독하고 JWK 제공자는 결과를 캐시한다.

## IdTokenValidator.java
- 이 파일을 씀 (1): openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers/ McpCallbackServlet.java
- 이 파일이 씀 (3): service:security/ AuthenticationCodeFlowHandler.java, IdentityProviderKeys.java, ProviderTokenValidator.java
- 쓰는 스키마 (1): schema:entity/services/connections/metadata/ openMetadataConnection.json
