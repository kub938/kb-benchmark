# 영역: teams-users

Users, teams, personas.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 142개): PersonaRepository.java, TeamRepository.java, UserPreferencesRepository.java, UserRepository.java
- 이어진 모듈: schema:type, service:util, service:security/auth, openmetadata-service/src/main/java/org/openmetadata/csv

## service:resources/teams
(설명 없음)
- 파일 8개
- 이어진 모듈: schema:type, service:jdbi3, schema:auth, service:util

## service:util
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 85개): UserUtil.java
- 이어진 모듈: service:security/auth, schema:type, service:jdbi3, schema:entity/teams
