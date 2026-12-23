# openmetadata-ui/src/main/resources/ui/src/components/Database/ColumnDetailPanel

테이블 컬럼 상세 사이드 패널 ColumnDetailPanel. 컬럼 설명·태그 편집 권한, 표시 이름 수정, 중첩 컬럼 섹션(NestedColumnsSection)을 다룬다.

## ColumnDetailPanel.component.tsx
- 이 파일을 씀 (1): ui:components/Customization/GenericProvider/ GenericProvider.tsx
- 이 파일이 씀 (34): ui-core:components/base/buttons/ button.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.interface.ts, NestedColumnsSection.tsx; ui:components/Database/ColumnDetailPanel/KeyProfileMetrics/ KeyProfileMetrics.component.tsx; ui:components/Entity/EntityRightPanel/ EntityRightPanelVerticalNav.interface.ts, EntityRightPanelVerticalNav.tsx; ui:components/Explore/EntitySummaryPanel/CustomPropertiesSection/ CustomPropertiesSection.tsx; ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx, EntityNameModal.interface.ts; ui:components/common/DataQualitySection/ DataQualitySection.interface.ts, DataQualitySection.tsx; ui:components/common/DescriptionSection/ DescriptionSection.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TagsSection/ TagsSection.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ lineage.interface.ts; ui:rest/ metadataTypeAPI.ts, tableAPI.ts, testAPI.ts; ui:utils/ EntityLink.ts, EntityNameUtils.ts, EntitySearchUtils.tsx, EntitySummaryPanelPureUtils.ts, PermissionDerivation.ts, TablePureUtils.ts, ToastUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/data/ table.json; schema:type/ tagLabel.json

## ColumnDetailPanel.interface.ts
- 이 파일을 씀 (5): ui:components/Customization/GenericProvider/ GenericProvider.interface.ts, GenericProvider.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx, ColumnDetailPanel.utils.ts; ui:utils/ EntitySummaryPanelPureUtils.ts
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:utils/ ColumnUpdateUtils.interface.ts
- 쓰는 스키마 (6): schema:entity/data/ apiEndpoint.json, mlmodel.json, pipeline.json, searchIndex.json, table.json, topic.json

## ColumnDetailPanel.utils.ts
- 이 파일이 씀 (4): ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.interface.ts; ui:enums/ entity.enum.ts; ui:rest/ changeSummaryAPI.ts; ui:utils/ EntityLink.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## NestedColumnsSection.interface.ts
- 이 파일을 씀 (1): ui:components/Database/ColumnDetailPanel/ NestedColumnsSection.tsx
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## NestedColumnsSection.tsx
- 이 파일을 씀 (1): ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui:components/Database/ColumnDetailPanel/ NestedColumnsSection.interface.ts; ui:utils/ EntityNameUtils.ts, TablePureUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json
