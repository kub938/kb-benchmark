# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/teams

SDK의 팀과 사용자 클라이언트. PersonaService, RoleService, TeamService(자산 수 포함 팀 목록), UserService(패치 정규화, generateToken)를 제공한다.

## PersonaService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/teams/ createPersona.json; schema:entity/teams/ persona.json

## RoleService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/teams/ createRole.json; schema:entity/teams/ role.json

## TeamService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Team.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Teams.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ TeamBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/teams/ createTeam.json; schema:entity/teams/ team.json

## UserService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ User.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Users.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ UserBuilder.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (4): schema:api/teams/ createUser.json; schema:auth/ generateToken.json, jwtAuth.json; schema:entity/teams/ user.json
