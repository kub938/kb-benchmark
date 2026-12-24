# openmetadata-service/src/main/java/org/openmetadata/service/security/credentials

토큰 자격 검증 캐시. CredentialVerifier 가 DB 의 JdbiCredentialSource 를 읽어 OpenMetadata 발급 토큰의 유효성과 폐기를 확인하고 CredentialVerificationConfig 로 설정한다.

## CheckDecision.java
- 이 파일을 씀 (3): service:security/credentials/ CredentialMetrics.java, CredentialVerificationConfig.java, CredentialVerifier.java
- 이 파일이 씀 (2): service:security/credentials/ TokenDigest.java, VerifiedCredentials.java

## CredentialMetrics.java
- 이 파일을 씀 (4): service:security/credentials/ CredentialRecord.java, CredentialVerifier.java, Credentials.java, JdbiCredentialSource.java
- 이 파일이 씀 (1): service:security/credentials/ CheckDecision.java

## CredentialRecord.java
- 이 파일을 씀 (5): service:security/credentials/ CredentialSource.java, CredentialVerifier.java, Credentials.java, JdbiCredentialSource.java, VerifiedCredentials.java
- 이 파일이 씀 (3): service:security/credentials/ CredentialMetrics.java, SourceFingerprint.java, TokenDigest.java

## CredentialSource.java
- 이 파일을 씀 (3): service:security/credentials/ CredentialVerifier.java, Credentials.java, JdbiCredentialSource.java
- 이 파일이 씀 (3): service:security/credentials/ CredentialRecord.java, CredentialSubject.java, SourceFingerprint.java

## CredentialSourceDAO.java
- 이 파일을 씀 (1): service:security/credentials/ JdbiCredentialSource.java
- 이 파일이 씀 (2): service:jdbi3/locator/ ConnectionAwareSqlQuery.java, ConnectionType.java

## CredentialSubject.java
- 이 파일을 씀 (6): service:security/credentials/ CredentialSource.java, CredentialVerifier.java, Credentials.java, JdbiCredentialSource.java, OmCredential.java, ReadBackoff.java
- 이 파일이 씀 (3): service:jdbi3/ UserRepository.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java

## CredentialUnavailableException.java
- 이 파일을 씀 (7): openmetadata-mcp/src/main/java/org/openmetadata/mcp/ McpServer.java; openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport/ OAuthHttpStatelessServerTransportProvider.java; service:/ OpenMetadataApplication.java; service:exception/ CredentialUnavailableExceptionMapper.java; service:security/credentials/ CredentialVerifier.java, Credentials.java; service:socket/ SocketAddressFilter.java

## CredentialVerificationConfig.java
- 이 파일을 씀 (5): service:/ OpenMetadataApplicationConfig.java, OpenMetadataApplication.java; service:security/credentials/ CredentialVerifier.java, Credentials.java, JdbiCredentialSource.java
- 이 파일이 씀 (2): service:jdbi3/ EntityDAO.java; service:security/credentials/ CheckDecision.java

## CredentialVerifier.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:security/ JwtFilter.java; service:security/credentials/ Credentials.java
- 이 파일이 씀 (15): service:secrets/ SecretsManager.java; service:security/ AuthenticationException.java; service:security/credentials/ CheckDecision.java, CredentialMetrics.java, CredentialRecord.java, CredentialSource.java, CredentialSubject.java, CredentialUnavailableException.java, CredentialVerificationConfig.java, JdbiCredentialSource.java, OmCredential.java, ReadBackoff.java, SourceFingerprint.java, TokenDigest.java, VerifiedCredentials.java

## Credentials.java
- 이 파일을 씀 (7): service:/ OpenMetadataApplication.java; service:cache/ CacheBundle.java; service:jdbi3/ TokenRepository.java, UserRepository.java; service:resources/teams/ UserResource.java; service:security/ JwtFilter.java; service:security/auth/ UserTokenCache.java
- 이 파일이 씀 (11): service:cache/ CacheBundle.java, CacheInvalidationPubSub.java; service:security/credentials/ CredentialMetrics.java, CredentialRecord.java, CredentialSource.java, CredentialSubject.java, CredentialUnavailableException.java, CredentialVerificationConfig.java, CredentialVerifier.java, SourceFingerprint.java; service:util/ PostCommitActionQueue.java

## JdbiCredentialSource.java
- 이 파일을 씀 (1): service:security/credentials/ CredentialVerifier.java
- 이 파일이 씀 (10): service:secrets/ SecretsManager.java; service:security/credentials/ CredentialMetrics.java, CredentialRecord.java, CredentialSource.java, CredentialSourceDAO.java, CredentialSubject.java, CredentialVerificationConfig.java, SourceFingerprint.java, TokenDigest.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:auth/ jwtAuth.json, personalAccessToken.json; schema:entity/teams/ user.json

## OmCredential.java
- 이 파일을 씀 (2): service:security/ JwtFilter.java; service:security/credentials/ CredentialVerifier.java
- 이 파일이 씀 (1): service:security/credentials/ CredentialSubject.java
- 쓰는 스키마 (1): schema:auth/ serviceTokenEnum.json

## ReadBackoff.java
- 이 파일을 씀 (1): service:security/credentials/ CredentialVerifier.java
- 이 파일이 씀 (1): service:security/credentials/ CredentialSubject.java

## Sha256Words.java
- 이 파일을 씀 (2): service:security/credentials/ SourceFingerprint.java, TokenDigest.java

## SourceFingerprint.java
- 이 파일을 씀 (6): service:security/credentials/ CredentialRecord.java, CredentialSource.java, CredentialVerifier.java, Credentials.java, JdbiCredentialSource.java, VerifiedCredentials.java
- 이 파일이 씀 (1): service:security/credentials/ Sha256Words.java

## TokenDigest.java
- 이 파일을 씀 (6): service:security/credentials/ CheckDecision.java, CredentialRecord.java, CredentialVerifier.java, JdbiCredentialSource.java, VerifiedCredentials.java; service:security/saml/ JwtTokenCacheManager.java
- 이 파일이 씀 (1): service:security/credentials/ Sha256Words.java

## VerifiedCredentials.java
- 이 파일을 씀 (2): service:security/credentials/ CheckDecision.java, CredentialVerifier.java
- 이 파일이 씀 (3): service:security/credentials/ CredentialRecord.java, SourceFingerprint.java, TokenDigest.java
