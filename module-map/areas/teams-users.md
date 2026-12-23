# 영역: teams-users

Users, teams, personas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 4개 (폴더 전체 175개): PersonaRepository.java, TeamRepository.java, UserPreferencesRepository.java, UserRepository.java
- 이어진 모듈: schema:type, service:util, service:security/auth, service:security/policyevaluator

## service:resources/teams
사용자, 팀, 역할, 페르소나를 관리하는 REST API. UserResource, TeamResource, RoleResource, PersonaResource 가 CRUD 를 처리하고 토큰, 팀 계층, AI 컨텍스트 규칙도 다룬다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(PersonaResource.java, TeamResource.java, UserResource.java); 새 이름: storedDefinition, ensureUniqueUsername, isPrivilegedUserPatchPath, grantsPrivileges, loadPrivilegedFields, hasRoleElevation, joinsClosedTeam, isClosedTeam, grantsRolesFromRequestBody, authorizeAdminForPrivilegedFields, entityIds; 없어진 이름: editableDefinition
- 이어진 모듈: schema:type, service:jdbi3, schema:auth, service:util

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 1개 (폴더 전체 90개): UserUtil.java
- 이어진 모듈: service:security/auth, service:security, schema:type, service:jdbi3
