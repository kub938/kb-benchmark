# openmetadata-ui/src/main/resources/ui/src/pages/PoliciesPage/PoliciesDetailPage

정책 상세·규칙 페이지. PoliciesDetailPage 와 PoliciesDetailsList 가 규칙 목록을 보이고, AddRulePage, EditRulePage 가 규칙을 추가하고 수정한다.

## AddRulePage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (12): ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ Auth.constants.ts, GlobalSettings.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useFqn.ts; ui:pages/PoliciesPage/RuleForm/ RuleForm.tsx; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/policies/ createPolicy.json; schema:entity/policies/ policy.json

## EditRulePage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (12): ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ Auth.constants.ts, GlobalSettings.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useFqn.ts; ui:pages/PoliciesPage/RuleForm/ RuleForm.tsx; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/policies/ createPolicy.json; schema:entity/policies/ policy.json

## PoliciesDetailPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (22): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui:components/Entity/EntityHeaderTitle/ EntityHeaderTitle.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/PoliciesPage/PoliciesDetailPage/ PoliciesDetailsList.component.tsx; ui:rest/ rolesAPIV1.ts, teamsAPI.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:api/policies/ createPolicy.json; schema:entity/policies/ policy.json; schema:type/ entityReference.json

## PoliciesDetailsList.component.tsx
- 이 파일을 씀 (1): ui:pages/PoliciesPage/PoliciesDetailPage/ PoliciesDetailPage.tsx
- 이 파일이 씀 (5): ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, TableColumn.util.tsx
- 쓰는 스키마 (1): schema:type/ entityReference.json
