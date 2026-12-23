# openmetadata-ui/src/main/resources/ui/src/pages/RolesPage/RolesDetailPage

역할 상세 화면 RolesDetailPage 와 목록 컴포넌트 RolesDetailPageList. 역할에 연결된 정책, 팀, 사용자를 탭으로 보여 주고 수정한다.

## RolesDetailPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (30): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Database01.tsx, Role.tsx; ui:components/Entity/EntityHeaderTitle/ EntityHeaderTitle.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/RolesPage/AddAttributeModal/ AddAttributeModal.tsx; ui:pages/RolesPage/RolesDetailPage/ RolesDetailPageList.component.tsx; ui:rest/ rolesAPIV1.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ role.json; schema:type/ entityReference.json

## RolesDetailPageList.component.tsx
- 이 파일을 씀 (1): ui:pages/RolesPage/RolesDetailPage/ RolesDetailPage.tsx
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ MinusCircle.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, TableColumn.util.tsx
- 쓰는 스키마 (1): schema:type/ entityReference.json
