# 영역: teams-users

Users, teams, personas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 4개 (폴더 전체 142개): PersonaRepository.java, TeamRepository.java, UserPreferencesRepository.java, UserRepository.java
- 이어진 모듈: schema:type, service:util, service:security/auth, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/teams
사용자, 팀, 역할, 페르소나를 관리하는 REST API. UserResource, TeamResource, RoleResource, PersonaResource 가 CRUD 를 처리하고 토큰, 팀 계층, AI 컨텍스트 규칙도 다룬다.
- 파일 8개
- 이어진 모듈: schema:type, service:jdbi3, schema:auth, service:util

## service:util
서버 공통 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, JsonPatchUtils, DescriptionSanitizer, 고아 데이터 정리, CSV 가져오기·내보내기 메시지 모델을 담는다.
- 이 영역의 파일 1개 (폴더 전체 85개): UserUtil.java
- 이어진 모듈: service:security/auth, schema:type, service:jdbi3, schema:entity/teams
