# openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets/widgets

데이터 자산 공통 위젯 구현. Description, Tags, Owner, Domain, Tier, Certification, Glossary, DataProducts, Reviewer, CustomProperties 위젯이 있다.

## CertificationWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (4): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/common/CertificationWidget/ CertificationWidget.tsx; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx

## CustomPropertiesWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (9): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesWidget.utils.ts; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:enums/ entity.enum.ts; ui:utils/ PermissionDerivation.ts

## DataProductsWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (8): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/DataProducts/DataProductsContainer/ DataProductsContainer.component.tsx; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityReferenceUtils.ts, PermissionDerivation.ts
- 쓰는 스키마 (1): schema:entity/domains/ dataProduct.json

## DescriptionWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (9): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.hooks.tsx, CommonWidgets.types.ts; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts
- 쓰는 스키마 (11): schema:entity/data/ dashboard.json, dashboardDataModel.json, directory.json, glossary.json, mlmodel.json, pipeline.json, searchIndex.json, spreadsheet.json, storedProcedure.json, table.json, topic.json

## DomainWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (6): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/common/DomainLabel/ DomainLabel.component.tsx, useGenericDomainLabel.ts; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx

## ExpertsWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (4): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/Domain/DomainExpertsWidget/ DomainExpertWidget.tsx; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx

## GlossaryWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (8): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.hooks.tsx, CommonWidgets.types.ts; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Tag/TagsViewer/ TagsViewer.interface.ts; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:utils/ PermissionDerivation.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## LeftPanelWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (7): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Customization/GenericTab/ LeftPanelContainer.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:constants/ Customize.constants.ts; ui:interface/ customization.interface.ts

## OwnerWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (12): ui-core:components/application/owner/ owner.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Edit01.tsx, Plus.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityVersionUtils.tsx, PermissionDerivation.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## ReviewerWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (4): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/DataAssets/ReviewerLabelV2/ ReviewerLabelV2.tsx; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx

## TagsWidget.tsx
- 설명: 분류 태그 위젯. useGenericContext 의 data 와 useTierSplit 으로 태그를 고르고 useTagsUpdateHandler 의 onTagsChange 를 TagsContainerV2 의 onSelectionChange 에 연결한다. CommonWidgets 레지스트리가 렌더한다.
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (8): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.hooks.tsx, CommonWidgets.types.ts; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Tag/TagsViewer/ TagsViewer.interface.ts; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:utils/ PermissionDerivation.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## TierWidget.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts
- 이 파일이 씀 (4): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/common/Skeleton/EntityDetailWidgetSkeleton/ EntityDetailWidgetSkeleton.component.tsx; ui:components/common/TierWidget/ TierWidget.tsx
