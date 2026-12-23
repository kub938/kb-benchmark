# 영역: access-users-teams

사용자, 팀, 역할, 정책, 봇의 목록과 상세 화면, 프로필, 토큰, 권한 제공자를 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ProfileCard
프로필 화면에서 사용자 상세 정보를 보여주는 ProfileSectionUserDetailsCard 카드 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ProfileSectionUserDetailsCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui-core:components/base/buttons, ui:components/Settings/Users

## ui:components/Settings/Bot/BotDetails
봇(Bot) 상세 화면. BotDetails 가 봇 정보를 보여 주고 AuthMechanism 과 AuthMechanismForm 이 봇 인증 토큰과 방식을 관리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AuthMechanism.tsx, AuthMechanismForm.tsx, BotDetails.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/Settings/Bot/BotListV1
봇 목록 화면. BotListV1 컴포넌트가 커서 기반 페이지네이션으로 봇을 조회해 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BotListV1.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui-core:components/base/buttons

## ui:components/Settings/Team/TeamDetails
팀 상세 화면 TeamDetailsV1. 팀 탭, TeamHierarchy 드래그 이동 계층 표, RolesAndPoliciesList 역할·정책 목록, getTabs 를 담당한다.
- 파일 7개
- 이어진 모듈: ui:utils, ui:enums, schema:entity/teams, ui:components/Settings/Team/TeamDetails/TeamsHeaderSection

## ui:components/Settings/Team/TeamDetails/TeamsHeaderSection
팀 상세 상단 영역. TeamsInfo 가 팀 정보, TeamsSubscription 이 구독 웹훅, TeamsHeadingLabel 이 제목을 보여 주고 TeamHierarchyNameCell 이 계층 표의 이름 셀을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(TeamHierarchyNameCell.tsx, TeamsHeadingLabel.component.tsx, TeamsInfo.component.tsx, TeamsSubscription.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Settings/Team/TeamDetails, ui:constants

## ui:components/Settings/Team/TeamDetails/UserTab
팀 상세의 사용자 탭. UserTab 컴포넌트가 팀 소속 사용자를 조회해 표로 보여 주고 사용자 추가와 제거를 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/teams, ui:components/common/EmptyPlaceholder, ui:constants

## ui:components/Settings/Team/TeamImportResult
팀 CSV 가져오기 결과 화면. TeamImportResult 컴포넌트가 TeamCSVRecord 별 성공과 실패를 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TeamImportResult.component.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:components/common/Table, ui-core:components/base/box, ui-core:components/foundations

## ui:components/Settings/Team/TeamsSelectable
팀을 선택하는 TeamsSelectable 컴포넌트와 buildTeamsSelectableTree 가 만드는 팀 트리. TeamsSelectableNew 신형 버전도 있다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TeamsSelectable.tsx, TeamsSelectable.utils.ts, TeamsSelectableNew.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/tree-select, ui:utils, schema:entity/teams, schema:entity

## ui:components/Settings/Team/UserImportResult
사용자 CSV 가져오기 결과 화면. UserImportResult 컴포넌트가 UserCSVRecord 별 성공과 실패를 표로 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserImportResult.component.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui:components/common/Table, ui-core:components/base/box, ui-core:components/foundations

## ui:components/Settings/Users
사용자 프로필 화면. Users 컴포넌트가 UserPageTabs 탭으로 활동, 자산, 토큰을 보여 주고 ChangePasswordForm 이 비밀번호 변경을 받는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ChangePasswordForm.tsx, Users.component.tsx, Users.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:auth, schema:entity/teams

## ui:components/Settings/Users/AccessTokenCard
사용자 액세스 토큰 카드. AccessTokenCard 컴포넌트가 개인 액세스 토큰을 보여 주고 생성, 재생성, 폐기를 제공한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AccessTokenCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Settings/Bot/BotDetails, schema:entity/teams, schema:auth, schema:entity

## ui:components/Settings/Users/AdminPermissionDebugger
관리자용 권한 디버거. AdminPermissionDebugger 컴포넌트가 PERMISSION_RESOURCES 와 PERMISSION_OPERATIONS 로 사용자의 권한 결과를 확인한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AdminPermissionDebugger.component.tsx, AdminPermissionDebugger.constants.ts); 이름은 그대로
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/access-control, schema:entity/policies/accessControl, ui:components/AppRouter, ui:components/PageLayoutV1

## ui:components/Settings/Users/CreateUser
사용자 생성 폼. CreateUser 컴포넌트가 이메일, 팀, 역할, 봇 여부 등 CreateUserFormData 를 받아 제출한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateUser.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui-core:icons, ui:rest, ui:utils

## ui:components/Settings/Users/UserProfileIcon
내비게이션 바의 사용자 프로필 아이콘 메뉴. UserProfileIcon 컴포넌트가 사용자 이름, 팀, 페르소나 전환, 로그아웃을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileIcon.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity, ui-core:components/base/badges

## ui:components/Settings/Users/UserProfilePersona
사용자 프로필의 페르소나 영역. UserProfilePersona 컴포넌트가 사용자에게 지정된 페르소나를 보여 주고 변경하게 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfilePersona.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, schema:entity/teams, ui-core:components/base/divider, ui-core:components/foundations

## ui:components/Settings/Users/UsersProfile/UserPermissions
사용자 프로필의 권한 탭. UserPermissions 컴포넌트가 사용자에게 적용되는 역할과 정책 권한을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserPermissions.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/accordion, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/Settings/Users/UsersProfile/UserProfileImage
사용자 프로필 화면에서 사용자 프로필 이미지를 보여주는 컴포넌트. UserProfileImageProps 로 속성을 받는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileImage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, ui:components/common/ProfilePicture

## ui:components/Settings/Users/UsersProfile/UserProfileInheritedRoles
사용자 프로필 화면에서 팀이나 폴리시를 통해 상속받은 역할을 보여주는 UserProfileInheritedRoles 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileInheritedRoles.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui-core:components/base/divider, ui-core:components/foundations, ui:components/Settings/Users/UsersProfile/UserProfileRoles

## ui:components/Settings/Users/UsersProfile/UserProfileRoles
사용자 프로필 화면에서 사용자에게 직접 지정된 역할을 보여주고 편집하는 UserProfileRoles 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileRoles.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/teams, ui:utils, ui-core:, ui-core:components/application/popover

## ui:components/Settings/Users/UsersProfile/UserProfileTeams
사용자 프로필 화면에서 사용자가 속한 팀 목록을 보여주고 편집하는 UserProfileTeams 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserProfileTeams.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity, schema:entity/teams, ui-core:components/application/popover, ui-core:components/base/box

## ui:components/Settings/Users/UsersTab
사용자 설정 화면의 탭에서 사용자 목록을 보여주는 UsersTab 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UsersTabs.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity, schema:entity/teams, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:context/PermissionProvider
로그인한 사용자의 리소스별 권한을 불러와 제공하는 PermissionProvider 와 usePermissionProvider 훅. UIPermission, OperationPermission 을 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(PermissionProvider.interface.ts, PermissionProvider.tsx); 없어진 이름: ResourceEntity, EntityPermissionMap
- 이어진 모듈: ui:utils, ui:components/discovery/personal-space/Profile/tabs/notification, ui:components/discovery/personal-space/Profile/tabs/members, ui:components/discovery/personal-space/Profile/tabs/access-control

## ui:pages/BotDetailsPage
봇(Bot) 상세 페이지. 봇 토큰, 설명, 연결된 사용자 정보를 보여주고 수정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BotDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/EmptyPlaceholder, ui:enums, ui:hooks, ui:rest

## ui:pages/BotsPageV1
봇 목록 페이지 BotsPageV1. 봇을 조회하고 추가하거나 삭제한다.
- 파일 1개
- 이어진 모듈: ui:components/AppRouter, ui:components/PageLayoutV1, ui:components/Settings/Bot/BotListV1, ui:utils

## ui:pages/CreateUserPage
사용자를 새로 만드는 CreateUserPage 폼. 제출 핸들러가 사용자 생성 요청을 보낸다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CreateUserPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Settings/Users/CreateUser, ui:rest, ui-core:components/base/card

## ui:pages/OnlineUsersPage
온라인 사용자 페이지. OnlineUsersPage.tsx 가 현재 접속 중인 사용자 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OnlineUsersPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/common/EmptyPlaceholder, ui:components/common/Table

## ui:pages/PoliciesPage/AddPolicyPage
정책 추가 페이지. AddPolicyPage.tsx 가 정책 이름과 규칙을 입력받아 새 정책을 만든다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddPolicyPage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui:components/discovery/personal-space/Profile/tabs/access-control, schema:api/policies

## ui:pages/PoliciesPage/PoliciesDetailPage
정책 상세·규칙 페이지. PoliciesDetailPage 와 PoliciesDetailsList 가 규칙 목록을 보이고, AddRulePage, EditRulePage 가 규칙을 추가하고 수정한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(AddRulePage.tsx, EditRulePage.tsx, PoliciesDetailPage.tsx, PoliciesDetailsList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui:constants, ui:components/discovery/personal-space/Profile/tabs/access-control

## ui:pages/PoliciesPage/PoliciesListPage
정책(Policy) 목록 화면 PoliciesListPage. 정책을 표로 보여 주고 추가, 삭제 같은 관리 동작을 연결한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PoliciesListPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui-core:components/base/buttons, ui:components/common/Table

## ui:pages/RolesPage/AddAttributeModal
역할(Role)에 정책이나 팀 같은 항목을 연결할 때 쓰는 AddAttributeModal. 선택 가능한 항목을 모달로 보여 주고 고른 값을 돌려준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddAttributeModal.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/policies, schema:entity/teams

## ui:pages/RolesPage/AddRolePage
새 역할(Role)을 만드는 AddRolePage. 이름, 설명, 정책 선택을 폼으로 받아 역할 생성 API 를 호출한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddRolePage.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, ui-core:components/base/input, schema:entity/policies

## ui:pages/RolesPage/RolesDetailPage
역할 상세 화면 RolesDetailPage 와 목록 컴포넌트 RolesDetailPageList. 역할에 연결된 정책, 팀, 사용자를 탭으로 보여 주고 수정한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RolesDetailPage.tsx, RolesDetailPageList.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:type, ui-core:components/base/buttons

## ui:pages/RolesPage/RolesListPage
역할(Role) 목록 화면 RolesListPage. 역할을 표로 나열하고 새 역할 추가와 삭제 동작을 연결한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RolesListPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui-core:components/base/buttons, ui:components/common/Table

## ui:pages/TeamsPage
팀(Team) 관리 화면 TeamsPage 와 팀 생성 폼 AddTeamForm. 팀 계층, 사용자, 역할을 보여 주고 팀을 만든다(AddTeamFormType).
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddTeamForm.tsx, TeamsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:rest, schema:entity/teams

## ui:pages/TeamsPage/ImportTeamsPage
팀 정보를 CSV 로 가져오는 ImportTeamsPage. 가져오기 유형(ImportType)을 고르고 파일 업로드와 결과 검증을 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ImportTeamsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/EmptyPlaceholder, ui:components/common/TitleBreadcrumb, schema:entity/teams

## ui:pages/UserListPage
사용자 목록 화면 UserListPageV1 과 샘플 데이터 MockUserPageData. 사용자를 검색하고 추가, 삭제하며 MOCK_USER_DATA 를 갖는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserListPageV1.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui-core:components/base/buttons, ui:components/common/EmptyPlaceholder

## ui:pages/UserPage
사용자 프로필 화면 UserPage.component. 사용자 정보, 역할, 팀, 활동 피드를 보여 주고 수정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/teams, schema:type
