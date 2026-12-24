# 영역: openmetadata-clients

OpenMetadata 서버에 접속하는 Java 클라이언트의 게이트웨이, 검색 API, 인증 제공자를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/api
Java 클라이언트의 ElasticSearchApi. 인덱스, 검색어(q), 정렬, 페이지 크기, queryFilter, postFilter 등을 받아 검색 API 를 호출한다.
- 파일 1개

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/gateway
Java 클라이언트의 진입점 OpenMetadata. initClient 와 buildClient 로 클라이언트를 만들고 서버와 클라이언트 버전을 비교(validateVersion)하며 추가 헤더를 적용한다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:api, schema:entity/services/connections/metadata

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/model
Java 클라이언트의 인증 응답 모델. AccessTokenResponse 는 토큰 타입, 만료 시간, 액세스 토큰, 범위를 담고 OktaSSOConfig 는 Okta SSO 설정을 담는다.
- 파일 2개

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security
Java 클라이언트의 OpenMetadataAuthenticationProvider. authToken 과 getAccessToken 으로 토큰을 얻어 apply 로 요청에 인증 정보를 붙인다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/interfaces, schema:entity/services/connections/metadata, schema:security/client

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory
AuthenticationProviderFactory. getAuthProvider 가 설정에 맞는 클라이언트 인증 제공자를 만들어 돌려준다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/gateway, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/interfaces, schema:entity/services/connections/metadata

## openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/interfaces
Java 클라이언트 인증 제공자가 따르는 AuthenticationProvider 인터페이스를 정의한다.
- 파일 1개
- 이어진 모듈: openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security, openmetadata-clients/openmetadata-java-client/src/main/java/org/openmetadata/client/security/factory, schema:entity/services/connections/metadata
