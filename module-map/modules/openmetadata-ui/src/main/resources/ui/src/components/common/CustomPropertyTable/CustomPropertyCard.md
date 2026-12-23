# openmetadata-ui/src/main/resources/ui/src/components/common/CustomPropertyTable/CustomPropertyCard

엔티티의 커스텀 속성 카드 화면. CustomPropertyCard 와 CustomPropertyCardList 가 속성을 검색·정렬해 보여 주고, 편집 모달, 값 칩(PropertyValueChip), 버전 비교 목록을 제공한다.

## CollapsibleChipList.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CollapsibleChipList.tsx

## CollapsibleChipList.tsx
- 이 파일을 씀 (2): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ EntityReferencePropertyValue.tsx, EnumPropertyValue.tsx
- 이 파일이 씀 (2): ui-core:components/base/buttons/ button.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CollapsibleChipList.interface.ts

## CustomPropertyCard.constants.ts
- 이 파일을 씀 (8): ui:components/Settings/CustomProperty/ CustomPropertyTable.utils.ts; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertyListItem.tsx, CustomPropertyPicker.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.tsx, CustomPropertyCard.utils.ts, CustomPropertyCardList.tsx, CustomPropertyHeader.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx
- 이 파일이 씀 (14): ui-core:icons/ AlignLeft.tsx, Calendar.tsx, Clock.tsx, Code01.tsx, Database01.tsx, Hash02.tsx, Hourglass01.tsx, Link01.tsx, List.tsx, Mail01.tsx, Table.tsx, Type01.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:constants/ CustomProperty.constants.ts

## CustomPropertyCard.interface.ts
- 이 파일을 씀 (19): ui:components/Settings/CustomProperty/ CustomPropertyTable.interface.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.constants.ts, CustomPropertyCard.tsx, CustomPropertyCard.utils.ts, CustomPropertyCardList.interface.ts, CustomPropertyCardList.tsx, CustomPropertyHeader.tsx, CustomPropertyRenderers.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx, EntityReferencePropertyValue.tsx, EnumPropertyValue.tsx, HyperlinkPropertyValue.tsx, MarkdownPropertyValue.tsx, SqlPropertyEdit.tsx, SqlPropertyValue.tsx, TablePropertyValue.tsx, TextPropertyValue.tsx, TimeIntervalPropertyValue.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx
- 이 파일이 씀 (2): ui-core:components/base/badges/ badge-types.ts; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesWidget.interface.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## CustomPropertyCard.tsx
- 이 파일을 씀 (3): ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesRightPanel.tsx, CustomPropertyLayoutEditor.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCardList.tsx
- 이 파일이 씀 (15): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Plus.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.constants.ts, CustomPropertyCard.interface.ts, CustomPropertyCard.utils.ts, CustomPropertyEditModal.tsx, CustomPropertyHeader.tsx, CustomPropertyRenderers.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts

## CustomPropertyCard.utils.ts
- 이 파일을 씀 (18): ui:components/DataAssets/EntityHeaderProperties/ HeaderCustomPropertyEditor.tsx, useHeaderCustomProperties.tsx; ui:components/Database/SchemaTable/ ColumnCustomPropertyCell.tsx; ui:components/Settings/CustomProperty/ CustomPropertyTable.utils.ts; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesRightPanel.tsx, CustomPropertiesWidget.utils.ts, CustomPropertyListItem.tsx, CustomPropertyListItem.utils.ts, CustomPropertyPicker.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.tsx, CustomPropertyCardList.tsx, CustomPropertyEditModal.tsx, CustomPropertyHeader.tsx, CustomPropertyVersionList.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx, TextPropertyValue.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx, CustomPropertyRow.tsx
- 이 파일이 씀 (3): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.constants.ts, CustomPropertyCard.interface.ts; ui:constants/ CustomProperty.constants.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## CustomPropertyCardList.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCardList.tsx
- 이 파일이 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts

## CustomPropertyCardList.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesWidget.interface.ts, CustomPropertiesWidget.utils.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.constants.ts, CustomPropertyCard.interface.ts, CustomPropertyCard.tsx, CustomPropertyCard.utils.ts, CustomPropertyCardList.interface.ts, CustomPropertySearchSortBar.tsx; ui:components/common/EmptyPlaceholder/ NoSearchResultsPlaceholder.tsx

## CustomPropertyEditModal.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyEditModal.tsx
- 쓰는 스키마 (1): schema:type/ customProperty.json

## CustomPropertyEditModal.tsx
- 이 파일을 씀 (4): ui:components/DataAssets/EntityHeaderProperties/ HeaderCustomPropertyEditor.tsx; ui:components/Database/SchemaTable/ ColumnCustomPropertyCell.tsx; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertyListItem.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.tsx
- 이 파일이 씀 (6): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.utils.ts, CustomPropertyEditModal.interface.ts, CustomPropertyRenderers.ts; ui:utils/ EntityNameUtils.ts

## CustomPropertyHeader.tsx
- 이 파일을 씀 (2): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertyRow.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.constants.ts, CustomPropertyCard.interface.ts, CustomPropertyCard.utils.ts, CustomPropertyRenderers.ts; ui:utils/ BlockEditorPureUtils.ts, EntityNameUtils.ts

## CustomPropertyRenderers.ts
- 이 파일을 씀 (6): ui:components/DataAssets/EntityHeaderProperties/ useHeaderCustomProperties.tsx; ui:components/Database/SchemaTable/ ColumnCustomPropertyCell.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.tsx, CustomPropertyEditModal.tsx, CustomPropertyHeader.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertyRow.tsx
- 이 파일이 씀 (11): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx, EntityReferencePropertyValue.tsx, EnumPropertyValue.tsx, HyperlinkPropertyValue.tsx, MarkdownPropertyValue.tsx, SqlPropertyValue.tsx, TablePropertyValue.tsx, TextPropertyValue.tsx, TimeIntervalPropertyValue.tsx; ui:constants/ CustomProperty.constants.ts

## CustomPropertySearchSortBar.tsx
- 이 파일을 씀 (2): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCardList.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ ChevronDown.tsx, FilterLines.tsx, Search.tsx

## CustomPropertyVersionList.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyVersionList.tsx
- 쓰는 스키마 (1): schema:type/ customProperty.json

## CustomPropertyVersionList.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx
- 이 파일이 씀 (5): ui-core:components/base/card/ card.tsx; ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertyListItem.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.utils.ts, CustomPropertyVersionList.interface.ts, CustomPropertyVersionValue.tsx

## CustomPropertyVersionValue.tsx
- 이 파일을 씀 (2): ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertiesRightPanel.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyVersionList.tsx
- 이 파일이 씀 (2): ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertyListItem.utils.ts; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx
- 쓰는 스키마 (1): schema:type/ customProperty.json

## PropertyValueChip.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ PropertyValueChip.tsx

## PropertyValueChip.tsx
- 이 파일을 씀 (3): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx, EnumPropertyValue.tsx, TextPropertyValue.tsx
- 이 파일이 씀 (2): ui-core:components/base/badges/ badges.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ PropertyValueChip.interface.ts
