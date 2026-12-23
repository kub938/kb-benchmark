# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/panels/CustomPropertiesPanel

프로필의 커스텀 속성 패널. 목록, 추가, 수정, 상세 페이지와 buildCustomPropertyConfig 및 엔티티 그룹 상수(ENTITY_GROUP_MAP)로 엔티티 유형별 커스텀 속성을 관리한다.

## CustomPropertiesAddPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (17): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ CustomProperty.constants.ts, regex.constants.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesDetailPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (24): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Delete.tsx, Edit.tsx, Expand.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:constants/ CustomProperty.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesEditPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ CustomProperty.constants.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## CustomPropertiesLandingPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (16): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, PermissionsUtils.ts, ToastUtils.ts; ui:utils/Assets/ AssetsUtils.tsx

## CustomPropertiesPanel.constants.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesDetailPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.tsx, CustomPropertiesPanel.utils.ts

## CustomPropertiesPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (21): ui-core:components/base/box/ box.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Hint.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:utils/ GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, PermissionsUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesPanel.types.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.tsx, CustomPropertiesPanel.utils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesPanel.utils.ts
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesPanel.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:utils/ EntityNameUtils.ts, GlobalSettingsUtils.tsx
