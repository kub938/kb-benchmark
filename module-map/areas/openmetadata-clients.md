# 영역: openmetadata-clients

Java 클라이언트. OpenMetadata 게이트웨이, ElasticSearchApi, 인증 제공자 OpenMetadataAuthenticationProvider 와 인증 모델을 담는다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/api
Java 클라이언트의 ElasticSearchApi. index, q, size, from, sortField, queryFilter, postFilter 등 파라미터로 검색 API 를 호출하고 집계 필드를 가져온다.
- 파일 1개

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/gateway
Java 클라이언트의 진입점 OpenMetadata 게이트웨이. initClient, buildClient 로 클라이언트를 만들고 validateVersion 으로 서버와 클라이언트 버전을 비교한다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:api, schema:entity/services/connections/metadata

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/model
클라이언트 인증에 쓰는 모델. AccessTokenResponse 는 토큰 응답을, OktaSSOConfig 는 Okta SSO 설정을 담는다.
- 파일 2개

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security
OpenMetadataAuthenticationProvider. 설정된 토큰이나 getAccessToken 으로 얻은 액세스 토큰을 apply 로 요청 헤더에 붙인다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/interfaces, schema:entity/services/connections/metadata, schema:security/client

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory
AuthenticationProviderFactory. getAuthProvider 가 인증 설정에 맞는 AuthenticationProvider 구현을 골라 돌려준다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/gateway, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/interfaces, schema:entity/services/connections/metadata

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/interfaces
Java 클라이언트의 인증 방식을 정의하는 AuthenticationProvider 인터페이스.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory, schema:entity/services/connections/metadata
