# 영역: teams-users

Users, teams, personas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 4개 (폴더 전체 187개): PersonaRepository.java, TeamRepository.java, UserPreferencesRepository.java, UserRepository.java
- 이어진 모듈: schema:type, service:security/auth, service:util, service:security/policyevaluator

## service:resources/teams
사용자, 팀, 역할, 페르소나를 관리하는 REST API. UserResource, TeamResource, RoleResource, PersonaResource 가 CRUD 를 처리하고 UserMapper 가 사용자 생성 요청을 변환한다. 토큰, 팀 계층, AI 컨텍스트 규칙, 자가 가입 여부(isSelfSignUpEnabled), 사용자 이름 중복 방지(ensureUniqueUsername), 역할 상승과 권한 필드 PATCH 검사(isPrivilegedUserPatchPath, hasRoleElevation)를 다룬다.
- 파일 8개
- 이어진 모듈: schema:type, service:jdbi3, schema:auth, service:util

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, ChildFieldResolver, 정리 작업(EntityRelationshipCleanup), CSV·삭제·이동 메시지, URL 검증과 설명 새니타이저를 둔다.
- 이 영역의 파일 1개 (폴더 전체 92개): UserUtil.java
- 이어진 모듈: service:security/auth, service:security, service:jdbi3, schema:type
