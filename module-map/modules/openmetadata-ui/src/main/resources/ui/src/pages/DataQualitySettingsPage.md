# openmetadata-ui/src/main/resources/ui/src/pages/DataQualitySettingsPage

데이터 품질 차원을 관리하는 설정 페이지. DataQualitySettingsPage 와 DimensionForm 으로 만들고 수정하며 DeleteDimensionModal 로 삭제한다.

## DataQualitySettingsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (25): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ PlusCircle.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:components/common/atoms/drawer/ useFormDrawer.tsx; ui:constants/ DataQualityDimension.constants.ts, GlobalSettings.constants.ts, constants.ts; ui:pages/DataQualitySettingsPage/ DeleteDimensionModal.tsx, DimensionForm.tsx; ui:rest/ dataQualityDimensionAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, TableColumn.util.tsx, ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## DeleteDimensionModal.tsx
- 이 파일을 씀 (1): ui:pages/DataQualitySettingsPage/ DataQualitySettingsPage.tsx
- 이 파일이 씀 (3): ui-core:components/foundations/ typography.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## DimensionForm.tsx
- 이 파일을 씀 (1): ui:pages/DataQualitySettingsPage/ DataQualitySettingsPage.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ DataQualityDimension.constants.ts
