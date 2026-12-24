# 영역: teams-users

Users, teams, personas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 4개 (폴더 전체 224개): PersonaRepository.java, TeamRepository.java, UserPreferencesRepository.java, UserRepository.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:util, service:security/auth, service:security/policyevaluator

## service:resources/teams
팀, 사용자, 역할, 페르소나 엔티티의 REST API 와 Mapper. TeamGrantAuthorizer 가 팀에 역할과 정책을 추가하는 권한을 검사하고 UserResource 가 사용자 목록, 토큰, 자격증명 제거를 처리한다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TeamMapper.java, UserResource.java); 새 이름: ActiveSessionList, listActiveSessions, revokeActiveSession, revokeActiveSessions, activeSessionsOf, currentUserId, sessionServiceOf, currentSessionIdOf, sessionIdOfBearerToken, changedToken, redeployPipelinesOfBot
- 이어진 모듈: schema:type, service:security, service:jdbi3, schema:auth

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 104개): UserUtil.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:security/auth, service:security, service:jdbi3, schema:type
