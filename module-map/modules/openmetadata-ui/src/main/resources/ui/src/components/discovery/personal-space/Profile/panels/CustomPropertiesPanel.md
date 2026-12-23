# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/panels/CustomPropertiesPanel

프로필 모달의 커스텀 속성 관리 패널. 엔티티 유형별 랜딩, 상세, 추가, 편집 페이지와 속성 설정 payload 변환(toCustomPropertyPayload)을 맡는다.

## CustomPropertiesAddPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts, CustomPropertyFormFields.tsx; ui:rest/ metadataTypeAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## CustomPropertiesDetailPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (18): ui-core:/ index.ts; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Plus.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/Settings/CustomProperty/ CustomPropertiesListTable.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.types.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesEditPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/Settings/CustomProperty/CustomPropertyEditForm/ CustomPropertyEditForm.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.types.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ ToastUtils.ts

## CustomPropertiesLandingPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (16): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, PermissionsUtils.ts, ToastUtils.ts; ui:utils/Assets/ AssetsUtils.tsx

## CustomPropertiesPanel.constants.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.tsx, CustomPropertiesPanel.utils.ts, CustomPropertyFormFields.tsx

## CustomPropertiesPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (25): ui-core:components/base/box/ box.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Hint.tsx, Settings02.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, PermissionsUtils.ts, ToastUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesPanel.types.ts
- 이 파일을 씀 (8): ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.tsx, CustomPropertiesPanel.utils.ts, CustomPropertyFormFields.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesPanel.utils.ts
- 이 파일을 씀 (4): ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx, CustomPropertiesPanel.tsx, CustomPropertyFormFields.tsx
- 이 파일이 씀 (5): ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:constants/ CustomProperty.constants.ts; ui:utils/ EntityNameUtils.ts, GlobalSettingsUtils.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertyFormFields.tsx
- 이 파일을 씀 (2): ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesAddPage.tsx
- 이 파일이 씀 (14): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/panels/CustomPropertiesPanel/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ CustomProperty.constants.ts, regex.constants.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json
