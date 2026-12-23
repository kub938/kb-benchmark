# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/personas

프로필 모달의 Personas 탭. 페르소나 목록, 추가 폼, 상세, 사용자 탭, 커스터마이즈 카테고리 그리드와 전체 화면 카테고리 판단을 맡는다.

## PersonaAddForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx
- 이 파일이 씀 (13): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx; ui:constants/ constants.ts; ui:hooks/ usePersonaUsersField.tsx; ui:rest/ PersonaAPI.ts; ui:utils/ APIUtils.ts, ToastUtils.ts

## PersonaCustomizeGrid.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaDetail.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ LandingIcon.constants.ts; ui:components/discovery/personal-space/Profile/tabs/personas/ personaCategoryIcons.ts; ui:utils/Persona/ PersonaUtils.ts

## PersonaDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx
- 이 파일이 씀 (29): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, Copy01.tsx, Edit01.tsx, Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaCustomizeGrid.tsx, PersonaUsersTab.tsx, Personas.types.ts, Personas.utils.ts; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ SubCategoryGrid.tsx; ui:constants/ HelperTextUtil.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useClipBoard.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ PersonaAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ persona.json

## PersonaUsersTab.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaDetail.tsx
- 이 파일이 씀 (18): ui-core:/ index.ts; ui-core:components/application/form-field/ form-field.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Trash01.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:constants/ HelperTextUtil.ts; ui:enums/ search.enum.ts; ui:hooks/ usePersonaUsersField.tsx; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts, SearchPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ user.json

## Personas.types.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaDetail.tsx, Personas.utils.ts, PersonasLanding.tsx, PersonasPanel.tsx

## Personas.utils.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/PersonaFullscreenPortal/ PersonaFullscreenPortal.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaDetail.tsx, PersonasPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx; ui:components/platform/ai-shell/ AppShell.tsx; ui:utils/ SettingsModalLinkUtils.ts
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/personas/ Personas.types.ts; ui:utils/ SettingsHashUtils.ts
- 쓰는 스키마 (1): schema:system/ui/ page.json

## PersonasLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonasPanel.tsx
- 이 파일이 씀 (17): ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Persona.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ Personas.types.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ PersonaAPI.ts; ui:utils/ CursorPaging.utils.ts, EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/teams/ persona.json; schema:type/ paging.json

## PersonasPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (18): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Persona.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Modals/UnsavedChangesModal/ UnsavedChangesModal.component.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaAddForm.tsx, PersonaDetail.tsx, Personas.types.ts, Personas.utils.ts, PersonasLanding.tsx, personaCategoryIcons.ts; ui:components/discovery/personal-space/Profile/tabs/personas/customize/ PersonaCustomizeView.tsx, customizeEditor.types.ts; ui:hooks/ usePersonalSpaceStore.ts, useSettingsHash.ts; ui:utils/Persona/ PersonaUtils.ts

## personaCategoryIcons.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaCustomizeGrid.tsx, PersonasPanel.tsx
- 이 파일이 씀 (7): ui-core:icons/ AssetsOwned.tsx, Building01.tsx, Building02.tsx, GridView.tsx, Home02.tsx, Menu03.tsx, Stars01.tsx
