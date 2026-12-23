# 영역: access-users-teams

정책, 역할, 팀, 사용자 관리 화면. PoliciesListPage, RolesListPage, TeamsPage, UserPage 등이 접근 권한과 소속을 다룬다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ProfileCard
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:hooks, ui:utils, ui:components/Settings/Users, schema:auth

## ui:components/Settings/Bot/BotDetails
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/teams, ui:components/Settings/Users/AccessTokenCard, ui:constants

## ui:components/Settings/Bot/BotListV1
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:type

## ui:components/Settings/Team/TeamDetails
(설명 없음)
- 파일 6개
- 이어진 모듈: ui:utils, ui:enums, ui:constants, schema:entity/teams

## ui:components/Settings/Team/TeamDetails/TeamsHeaderSection
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/Settings/Team/TeamDetails, ui:constants, ui:hooks

## ui:components/Settings/Team/TeamDetails/UserTab
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/teams, ui:constants, ui:enums

## ui:components/Settings/Team/TeamImportResult
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, ui:components/common/RichTextEditor, ui:components/common/Table, ui:pages/TeamsPage/ImportTeamsPage

## ui:components/Settings/Team/TeamsSelectable
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity, schema:entity/teams, ui:rest

## ui:components/Settings/Team/UserImportResult
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, ui:components/common/RichTextEditor, ui:components/common/Table, ui:pages/TeamsPage/ImportTeamsPage

## ui:components/Settings/Users
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, schema:auth

## ui:components/Settings/Users/AccessTokenCard
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/Settings/Bot/BotDetails, schema:entity/teams, schema:auth, schema:entity

## ui:components/Settings/Users/AdminPermissionDebugger
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/policies/accessControl, ui:components/common/TitleBreadcrumb, ui:rest, ui:utils

## ui:components/Settings/Users/CreateUser
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:rest, schema:api/teams, ui:constants

## ui:components/Settings/Users/UserProfileIcon
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity, ui:components/Auth/AuthProviders, ui:components/NavBar

## ui:components/Settings/Users/UserProfilePersona
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:hooks, schema:entity/teams, ui:components/MyData/Persona/PersonaSelectableList, ui:components/Settings/Users

## ui:components/Settings/Users/UsersProfile/UserPermissions
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Settings/Users, ui:components/Settings/Users/AdminPermissionDebugger, ui:enums

## ui:components/Settings/Users/UsersProfile/UserProfileImage
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, ui:components/common/ProfilePicture

## ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/teams, ui:components/Settings/Users/UsersProfile/UserProfileRoles, ui:components/common/Chip, ui:enums

## ui:components/Settings/Users/UsersProfile/UserProfileRoles
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/teams, ui:utils, ui:components/Settings/Users, ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles

## ui:components/Settings/Users/UsersProfile/UserProfileTeams
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity, schema:entity/teams, ui:components/Settings/Team/TeamsSelectable, ui:components/Settings/Users

## ui:components/Settings/Users/UsersTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:enums, schema:entity, schema:entity/teams, ui:components/common/ErrorWithPlaceholder

## ui:context/PermissionProvider
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui:pages/APICollectionPage, ui:pages/DataInsightPage

## ui:pages/BotDetailsPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:context/PermissionProvider, ui:enums, ui:hooks, ui:rest

## ui:pages/BotsPageV1
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/PageLayoutV1, ui:components/Settings/Bot/BotListV1, ui:utils

## ui:pages/CreateUserPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/Settings/Users/CreateUser, ui:rest, ui:components/AppRouter

## ui:pages/OnlineUsersPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:components/common/ErrorWithPlaceholder

## ui:pages/PoliciesPage/AddPolicyPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, schema:api/policies, ui:components/AppRouter

## ui:pages/PoliciesPage/PoliciesDetailPage
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui:constants, ui:rest, schema:api/policies

## ui:pages/PoliciesPage/PoliciesListPage
정책(Policy) 목록 화면인 PoliciesListPage 를 구성한다. 정책을 나열하고 관리하는 설정 페이지다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/TitleBreadcrumb, ui:context/PermissionProvider

## ui:pages/PoliciesPage/RuleForm
정책의 규칙(Rule)을 입력하는 RuleForm 컴포넌트. 정책에 지정된 리소스를 바탕으로 규칙에서 고를 리소스 목록을 만든다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/PoliciesPage/PoliciesDetailPage, schema:api/policies, schema:entity/policies/accessControl

## ui:pages/RolesPage/AddAttributeModal
역할(Role) 페이지에서 정책이나 팀 같은 속성을 역할에 추가하는 AddAttributeModal 모달 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, schema:entity/policies, schema:entity/teams

## ui:pages/RolesPage/AddRolePage
새 역할을 만드는 AddRolePage 화면. 역할 이름과 설명, 연결할 정책을 입력받는다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, schema:entity/policies, ui:components/AppRouter

## ui:pages/RolesPage/RolesDetailPage
역할 상세 화면 RolesDetailPage 와, 역할에 연결된 항목을 나열하는 RolesDetailPageList 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:rest, schema:type, ui:context/PermissionProvider

## ui:pages/RolesPage/RolesListPage
역할(Role) 목록을 보여 주고 관리하는 RolesListPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/TitleBreadcrumb, ui:context/PermissionProvider

## ui:pages/TeamsPage
팀 관리 화면 TeamsPage 와 팀 생성 폼 AddTeamForm. 팀 데이터를 받아 팀을 만든다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:enums, ui:rest, schema:entity/teams

## ui:pages/TeamsPage/ImportTeamsPage
팀을 CSV 로 가져오는 ImportTeamsPage 화면. ImportType 으로 가져오기 방식을 구분한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/common/TitleBreadcrumb, ui:context/PermissionProvider, schema:entity/teams

## ui:pages/UserListPage
사용자 목록 화면 UserListPageV1 과 화면에 쓰는 목업 데이터 MOCK_USER_DATA, MOCK_EMPTY_USER_DATA.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:components/common/ErrorWithPlaceholder

## ui:pages/UserPage
개별 사용자 프로필 화면 UserPage. 사용자 정보와 소속, 활동을 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/teams, schema:type
