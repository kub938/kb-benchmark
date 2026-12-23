# openmetadata-service/src/main/java/org/openmetadata/service/fernet/rotation

Fernet 키 교체 도구. FernetKeyRotation 이 SQL 테이블과 Redis 의 저장된 토큰을 기본 키로 다시 암호화하고, FernetSweep 과 FernetTokens 가 토큰을 찾아 분류한다.

## Dialect.java
- 이 파일을 씀 (5): service:fernet/rotation/ FernetKeyRotation.java, SqlCatalog.java, SqlTableStore.java, TokenStores.java, VersionsStore.java
- 이 파일이 씀 (3): service:fernet/ Fernet.java; service:fernet/rotation/ SqlCatalog.java; service:jdbi3/locator/ ConnectionType.java

## Encoding.java
- 이 파일을 씀 (3): service:fernet/rotation/ RedisTokenStore.java, SqlCatalog.java, StoredText.java

## FernetKeyRotation.java
- 이 파일을 씀 (2): service:fernet/rotation/ TokenStores.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (16): service:cache/ CacheConfig.java, CacheKeys.java, RedisCacheProvider.java; service:fernet/ Fernet.java, KeyRing.java; service:fernet/rotation/ Dialect.java, FernetSweep.java, Outcome.java, Problem.java, Problems.java, RedisTokenStore.java, StoreTally.java, TokenStores.java, Verdict.java; service:jdbi3/locator/ ConnectionType.java; service:security/session/ RedisSessionStore.java
- 쓰는 스키마 (1): schema:configuration/ fernetConfiguration.json

## FernetSweep.java
- 이 파일을 씀 (1): service:fernet/rotation/ FernetKeyRotation.java
- 이 파일이 씀 (9): service:fernet/ KeyRing.java; service:fernet/rotation/ FernetTokens.java, Location.java, Outcome.java, Problem.java, Problems.java, StoreTally.java, StoredText.java, TokenStore.java

## FernetTokens.java
- 이 파일을 씀 (1): service:fernet/rotation/ FernetSweep.java
- 이 파일이 씀 (7): service:fernet/ Fernet.java, KeyRing.java, Opening.java; service:fernet/rotation/ Outcome.java, StoredText.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## LargeTables.java
- 이 파일을 씀 (1): service:fernet/rotation/ TokenStores.java

## Location.java
- 이 파일을 씀 (7): service:fernet/rotation/ FernetSweep.java, Problem.java, RedisTokenStore.java, SqlTableStore.java, StoredText.java, TokenStore.java, VersionsStore.java

## Outcome.java
- 이 파일을 씀 (7): service:fernet/rotation/ FernetKeyRotation.java, FernetSweep.java, FernetTokens.java, Problem.java, Problems.java, StoreTally.java, Verdict.java

## Problem.java
- 이 파일을 씀 (3): service:fernet/rotation/ FernetKeyRotation.java, FernetSweep.java, Problems.java
- 이 파일이 씀 (2): service:fernet/rotation/ Location.java, Outcome.java

## Problems.java
- 이 파일을 씀 (2): service:fernet/rotation/ FernetKeyRotation.java, FernetSweep.java
- 이 파일이 씀 (2): service:fernet/rotation/ Outcome.java, Problem.java

## RedisTokenStore.java
- 이 파일을 씀 (2): service:fernet/rotation/ FernetKeyRotation.java, TokenStores.java
- 이 파일이 씀 (7): service:cache/ CacheValueCodec.java; service:fernet/ Fernet.java; service:fernet/rotation/ Encoding.java, Location.java, StoredText.java, TokenStore.java, Writability.java

## SqlCatalog.java
- 이 파일을 씀 (4): service:fernet/rotation/ Dialect.java, SqlTableStore.java, TokenStores.java, VersionsStore.java
- 이 파일이 씀 (2): service:fernet/rotation/ Dialect.java, Encoding.java

## SqlTableStore.java
- 이 파일을 씀 (2): service:fernet/rotation/ TokenStores.java, VersionsStore.java
- 이 파일이 씀 (5): service:fernet/rotation/ Dialect.java, Location.java, SqlCatalog.java, StoredText.java, TokenStore.java

## StoreTally.java
- 이 파일을 씀 (3): service:fernet/rotation/ FernetKeyRotation.java, FernetSweep.java, Verdict.java
- 이 파일이 씀 (1): service:fernet/rotation/ Outcome.java

## StoredText.java
- 이 파일을 씀 (6): service:fernet/rotation/ FernetSweep.java, FernetTokens.java, RedisTokenStore.java, SqlTableStore.java, TokenStore.java, VersionsStore.java
- 이 파일이 씀 (3): service:fernet/rotation/ Encoding.java, Location.java, Writability.java

## TokenStore.java
- 이 파일을 씀 (5): service:fernet/rotation/ FernetSweep.java, RedisTokenStore.java, SqlTableStore.java, TokenStores.java, VersionsStore.java
- 이 파일이 씀 (2): service:fernet/rotation/ Location.java, StoredText.java

## TokenStores.java
- 이 파일을 씀 (1): service:fernet/rotation/ FernetKeyRotation.java
- 이 파일이 씀 (8): service:fernet/rotation/ Dialect.java, FernetKeyRotation.java, LargeTables.java, RedisTokenStore.java, SqlCatalog.java, SqlTableStore.java, TokenStore.java, VersionsStore.java

## Verdict.java
- 이 파일을 씀 (1): service:fernet/rotation/ FernetKeyRotation.java
- 이 파일이 씀 (2): service:fernet/rotation/ Outcome.java, StoreTally.java

## VersionsStore.java
- 이 파일을 씀 (1): service:fernet/rotation/ TokenStores.java
- 이 파일이 씀 (6): service:fernet/rotation/ Dialect.java, Location.java, SqlCatalog.java, SqlTableStore.java, StoredText.java, TokenStore.java

## Writability.java
- 이 파일을 씀 (2): service:fernet/rotation/ RedisTokenStore.java, StoredText.java
