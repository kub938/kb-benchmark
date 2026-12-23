# openmetadata-ui/src/main/resources/ui/src/pages/TagsPage

분류(Classification)와 태그 관리 화면 TagsPage. 분류, 태그 생성 드로어와 TagsForm, tagFormFields 의 폼 필드, 태그 삭제 및 이름 변경을 다룬다.

## ClassificationFormDrawer.tsx
- 이 파일을 씀 (1): ui:pages/TagsPage/ TagsPage.tsx
- 이 파일이 씀 (5): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:pages/TagsPage/ TagsForm.tsx, TagsPage.interface.ts

## TagFormDrawer.tsx
- 이 파일을 씀 (1): ui:pages/TagsPage/ TagsPage.tsx
- 이 파일이 씀 (5): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:pages/TagsPage/ TagsForm.tsx, TagsPage.interface.ts
- 쓰는 스키마 (1): schema:api/classification/ createTag.json

## TagsForm.tsx
- 이 파일을 씀 (2): ui:pages/TagsPage/ ClassificationFormDrawer.tsx, TagFormDrawer.tsx
- 이 파일이 씀 (27): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts, form-item-label.tsx; ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ hint-text.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Users01.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/IconPicker/ IconPicker.constants.ts; ui:components/common/RichTextEditor/ RichTextEditor.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ useEntityRules.ts; ui:pages/TagsPage/ TagsPage.interface.ts, tagFormFields.tsx; ui:rest/ domainAPI.ts, searchAPI.ts; ui:utils/ APIUtils.ts, ColorUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts, SearchPureUtils.ts, TagClassBase.ts
- 쓰는 스키마 (5): schema:api/classification/ createClassification.json, createTag.json; schema:entity/ type.json; schema:entity/classification/ classification.json, tag.json

## TagsPage.interface.ts
- 이 파일을 씀 (7): ui:components/Classifications/ClassificationDetails/ ClassificationDetails.interface.ts; ui:pages/TagsPage/ ClassificationFormDrawer.tsx, TagFormDrawer.tsx, TagsForm.tsx, TagsPage.tsx, tagFormFields.tsx; ui:utils/ ClassificationUtils.tsx
- 이 파일이 씀 (1): ui-core:components/application/form-field/ form-field.types.ts
- 쓰는 스키마 (5): schema:api/classification/ createClassification.json, createTag.json; schema:entity/ type.json; schema:entity/classification/ classification.json, tag.json

## TagsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ ClassificationRouter.tsx
- 이 파일이 씀 (36): ui-core:components/application/app-navigation/base-components/ nav-list.tsx; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Grid01.tsx, Plus.tsx, Star01.tsx, Tag01.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.interface.ts, ClassificationDetails.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizableLeftPanels.tsx; ui:components/common/Skeleton/Tags/ TagsLeftPanelSkeleton.component.tsx; ui:constants/ Auth.constants.ts, Learning.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hoc/ withPageLayout.tsx; ui:hooks/ useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/TagsPage/ ClassificationFormDrawer.tsx, TagFormDrawer.tsx, TagsPage.interface.ts; ui:rest/ tagAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts, RouterUtils.ts, StringUtils.ts, TagClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (6): schema:api/classification/ createClassification.json, createTag.json; schema:entity/ bot.json; schema:entity/classification/ classification.json, tag.json; schema:entity/policies/accessControl/ rule.json

## tagFormFields.tsx
- 이 파일을 씀 (1): ui:pages/TagsPage/ TagsForm.tsx
- 이 파일이 씀 (3): ui-core:components/application/form-field/ form-field.types.ts; ui:constants/ regex.constants.ts; ui:pages/TagsPage/ TagsPage.interface.ts
