# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/custom-properties

프로필 설정의 커스텀 속성 관리 탭. 엔티티 유형 그룹 목록, 속성 추가·수정·상세 페이지, 해시 경로 해석(parseCustomPropertiesHash), 페이로드 변환을 담당한다.

## CustomPropertiesAddPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (11): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts, CustomPropertyFormFields.tsx; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## CustomPropertiesDetailPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Plus.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/Settings/CustomProperty/ CustomPropertiesListTable.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.types.ts; ui:hooks/popover/ useAnchoredConfirm.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## CustomPropertiesEditPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/Settings/CustomProperty/CustomPropertyEditForm/ CustomPropertyEditForm.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.types.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ ToastUtils.ts

## CustomPropertiesLandingPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.tsx
- 이 파일이 씀 (14): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:utils/ GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, PermissionsUtils.ts; ui:utils/Assets/ AssetsUtils.tsx

## CustomPropertiesPanel.constants.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.tsx, CustomPropertiesPanel.utils.ts, CustomPropertyFormFields.tsx

## CustomPropertiesPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (27): ui-core:components/base/box/ box.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Customize.tsx, Hint.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ Assets.constants.ts, GlobalSettings.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ useSettingsHash.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ GlobalSettingsClassBase.ts, GlobalSettingsUtils.tsx, PermissionDerivation.ts, PermissionsUtils.ts, SettingsHistory.utils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesPanel.types.ts
- 이 파일을 씀 (8): ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesAddPage.tsx, CustomPropertiesDetailPage.tsx, CustomPropertiesEditPage.tsx, CustomPropertiesLandingPage.tsx, CustomPropertiesPanel.tsx, CustomPropertiesPanel.utils.ts, CustomPropertyFormFields.tsx
- 이 파일이 씀 (1): ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertiesPanel.utils.ts
- 이 파일을 씀 (5): ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesSection.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesAddPage.tsx, CustomPropertiesPanel.tsx, CustomPropertyFormFields.tsx
- 이 파일이 씀 (6): ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts; ui:constants/ CustomProperty.constants.ts; ui:utils/ EntityNameUtils.ts, GlobalSettingsUtils.tsx, SettingsHashUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ customProperty.json

## CustomPropertyFormFields.tsx
- 이 파일을 씀 (2): ui:components/Settings/CustomProperty/AddCustomProperty/ AddCustomProperty.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesAddPage.tsx
- 이 파일이 씀 (14): ui-core:components/application/form-field/ field-doc-context.tsx, form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.constants.ts, CustomPropertiesPanel.types.ts, CustomPropertiesPanel.utils.ts; ui:constants/ CustomProperty.constants.ts, regex.constants.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json
