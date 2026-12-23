# openmetadata-ui/src/main/resources/ui/src/components/MlModel/MlModelDetail

ML 모델 상세 화면. MlModelDetail 이 MlModelFeaturesList 로 피처 목록을, SourceList 로 피처 소스를 보여 준다.

## MlModelDetail.component.tsx
- 이 파일을 씀 (1): ui:pages/MlModelPage/ MlModelPage.component.tsx
- 이 파일이 씀 (37): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Collapse.tsx, Expand.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/MlModel/MlModelDetail/ MlModelDetail.interface.ts; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts, service.enum.ts; ui:hoc/ LimitWrapper.tsx; ui:hooks/ useApplicationStore.ts, useCustomPages.ts, useEntityFeedCounts.ts, useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ mlModelAPI.ts; ui:utils/ ConnectionsRouterClassBase.ts, EntityNameUtils.ts, FqnUtils.ts, RouterUtils.ts, StringUtils.ts, TablePureUtils.ts, TagsPureUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts; ui:utils/MlModel/ MlModelClassBase.ts
- 쓰는 스키마 (4): schema:api/data/ createMlModel.json; schema:entity/classification/ tag.json; schema:entity/data/ mlmodel.json; schema:system/ui/ page.json

## MlModelDetail.interface.ts
- 이 파일을 씀 (1): ui:components/MlModel/MlModelDetail/ MlModelDetail.component.tsx
- 이 파일이 씀 (2): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts; ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (1): schema:entity/data/ mlmodel.json

## MlModelFeaturesList.tsx
- 이 파일을 씀 (2): ui:utils/ MlModelDetailsUtils.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx
- 이 파일이 씀 (24): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Database/TableDescription/ TableDescription.component.tsx; ui:components/Database/TableTags/ TableTags.component.tsx; ui:components/MlModel/MlModelDetail/ SourceList.component.tsx; ui:components/Modals/ModalWithMarkdownEditor/ ModalWithMarkdownEditor.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useColumnSearch.ts, useFqn.ts, useFqnDeepLink.ts; ui:utils/ EntityNameUtils.ts, EntitySearchUtils.tsx, PermissionDerivation.ts, TagsPureUtils.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ mlmodel.json; schema:type/ schema.json

## SourceList.component.tsx
- 이 파일을 씀 (2): ui:components/MlModel/MlModelDetail/ MlModelFeaturesList.tsx; ui:components/MlModel/MlModelVersion/ MlModelVersion.component.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, ChevronRight.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityUtilClassBase.ts, KeyboardUtil.ts
- 쓰는 스키마 (1): schema:entity/data/ mlmodel.json
