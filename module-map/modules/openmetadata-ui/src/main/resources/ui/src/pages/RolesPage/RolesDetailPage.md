# openmetadata-ui/src/main/resources/ui/src/pages/RolesPage/RolesDetailPage

역할 상세 화면 RolesDetailPage 와 목록 컴포넌트 RolesDetailPageList. 역할에 연결된 정책, 팀, 사용자를 탭으로 보여 주고 수정한다.

## RolesDetailPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (22): ui:components/Entity/EntityHeaderTitle/ EntityHeaderTitle.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ common.enum.ts, entity.enum.ts; ui:hooks/ useFqn.ts; ui:pages/RolesPage/AddAttributeModal/ AddAttributeModal.tsx; ui:pages/RolesPage/RolesDetailPage/ RolesDetailPageList.component.tsx; ui:rest/ rolesAPIV1.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ role.json; schema:type/ entityReference.json

## RolesDetailPageList.component.tsx
- 이 파일을 씀 (1): ui:pages/RolesPage/RolesDetailPage/ RolesDetailPage.tsx
- 이 파일이 씀 (4): ui:components/common/Table/ Table.tsx; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, TableColumn.util.tsx
- 쓰는 스키마 (1): schema:type/ entityReference.json
