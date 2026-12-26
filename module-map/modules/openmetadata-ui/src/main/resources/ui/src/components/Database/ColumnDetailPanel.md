# openmetadata-ui/src/main/resources/ui/src/components/Database/ColumnDetailPanel

UI 테이블 컬럼 상세 패널. ColumnDetailPanel 이 컬럼의 설명, 태그, 커스텀 속성, 테스트를 보여 주고 NestedColumnsSection 이 중첩 컬럼을 보여 준다.

## ColumnDetailPanel.component.tsx
- 설명: 컬럼 상세 우측 패널. fetchTestCases 가 generateEntityLink 로 만든 entityLink 로 listTestCases 를 호출해 상태 개수를 채우고, Data Quality 탭에서는 Explore 의 DataQualityTab 을 isColumnDetailPanel 과 컬럼 FQN 으로 렌더한다. entityType 이 TABLE 이고 canViewTests 일 때만 조회한다.
- 이 파일을 씀 (1): ui:components/Customization/GenericProvider/ GenericProvider.tsx
- 이 파일이 씀 (45): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, ChevronRight.tsx, ChevronUp.tsx, Column.tsx, ConstraintKey.tsx, Edit01.tsx, XClose.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.constants.ts, ColumnDetailPanel.interface.ts, NestedColumnsSection.tsx; ui:components/Database/ColumnDetailPanel/KeyProfileMetrics/ KeyProfileMetrics.component.tsx; ui:components/Entity/EntityRightPanel/ EntityRightPanelVerticalNav.interface.ts, EntityRightPanelVerticalNav.tsx; ui:components/Explore/EntitySummaryPanel/CustomPropertiesSection/ CustomPropertiesSection.tsx; ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx, EntityNameModal.interface.ts; ui:components/common/DataQualitySection/ DataQualitySection.interface.ts, DataQualitySection.tsx; ui:components/common/DescriptionSection/ DescriptionSection.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TagsSection/ TagsSection.tsx; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:hooks/ useEntityTypeCustomProperties.ts; ui:interface/ lineage.interface.ts; ui:rest/ tableAPI.ts, testAPI.ts; ui:utils/ EntityLink.ts, EntityNameUtils.ts, EntitySearchUtils.tsx, EntitySummaryPanelPureUtils.ts, PermissionDerivation.ts, TablePureUtils.ts, ToastUtils.ts; ui:utils/DataQuality/ DataQualityPureUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ tagLabel.json

## ColumnDetailPanel.constants.ts
- 이 파일을 씀 (1): ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx
- 이 파일이 씀 (2): ui:constants/ constants.ts; ui:enums/ entity.enum.ts

## ColumnDetailPanel.interface.ts
- 이 파일을 씀 (4): ui:components/Customization/GenericProvider/ GenericProvider.interface.ts, GenericProvider.tsx; ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:utils/ EntitySummaryPanelPureUtils.ts
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:utils/ ColumnUpdateUtils.interface.ts
- 쓰는 스키마 (6): schema:entity/data/ apiEndpoint.json, mlmodel.json, pipeline.json, searchIndex.json, table.json, topic.json

## NestedColumnsSection.interface.ts
- 이 파일을 씀 (1): ui:components/Database/ColumnDetailPanel/ NestedColumnsSection.tsx
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## NestedColumnsSection.tsx
- 이 파일을 씀 (1): ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Column.tsx; ui:components/Database/ColumnDetailPanel/ NestedColumnsSection.interface.ts; ui:utils/ EntityNameUtils.ts, TablePureUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json
