# openmetadata-ui/src/main/resources/ui/src/components/common/CustomPropertyTable/CustomPropertyCard/renderers

커스텀 속성 카드의 유형별 값 렌더러. 날짜, 엔티티 참조, enum, 하이퍼링크, 마크다운, SQL, 테이블, 텍스트, 시간 간격 속성을 표시하고 편집한다.

## DatePropertyValue.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx
- 이 파일이 씀 (1): ui-core:components/application/date-picker/ date-picker.tsx

## DatePropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (10): ui-core:components/application/date-picker/ date-picker.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/time-picker/ time-picker.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts, CustomPropertyCard.utils.ts, PropertyValueChip.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.interface.ts, DatePropertyValue.utils.ts; ui:hooks/common/ useReportDirty.ts; ui:utils/ CustomProperty.utils.ts

## DatePropertyValue.utils.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx
- 이 파일이 씀 (1): ui:utils/ CustomProperty.utils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## EntityReferencePropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (16): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/select/ select.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CollapsibleChipList.tsx, CustomPropertyCard.interface.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:hooks/common/ useReportDirty.ts; ui:rest/ searchAPI.ts; ui:utils/ CustomProperty.utils.ts, EntityIconUtils.tsx, EntityNameUtils.ts, EntityReferenceUtils.ts, EntityUtilClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## EnumPropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/select/ select.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CollapsibleChipList.tsx, CustomPropertyCard.interface.ts, PropertyValueChip.tsx; ui:hooks/common/ useReportDirty.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## HyperlinkPropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Link01.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:hooks/common/ useReportDirty.ts; ui:utils/ CustomProperty.utils.ts
- 쓰는 스키마 (1): schema:type/customProperties/ complexTypes.json

## MarkdownPropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (5): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:components/common/RichTextEditor/ RichTextEditor.tsx, RichTextEditorPreviewerV1.tsx; ui:hooks/common/ useReportDirty.ts

## SqlPropertyEdit.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ SqlPropertyValue.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:enums/ codemirror.enum.ts; ui:hooks/common/ useReportDirty.ts

## SqlPropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (5): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ SqlPropertyEdit.tsx; ui:enums/ codemirror.enum.ts

## TablePropertyValue.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TablePropertyValue.tsx

## TablePropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/application/scroll-shadow/ scroll-shadow.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/input/ input.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TablePropertyValue.interface.ts; ui:hooks/common/ useReportDirty.ts; ui:utils/ CustomProperty.utils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## TextPropertyValue.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TextPropertyValue.tsx

## TextPropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts, CustomPropertyCard.utils.ts, PropertyValueChip.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TextPropertyValue.interface.ts; ui:constants/ regex.constants.ts; ui:hooks/common/ useReportDirty.ts

## TimeIntervalPropertyValue.interface.ts
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TimeIntervalPropertyValue.tsx
- 이 파일이 씀 (1): ui-core:components/application/date-picker/ range-calendar.tsx

## TimeIntervalPropertyValue.tsx
- 이 파일을 씀 (1): ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyRenderers.ts
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/application/date-picker/ range-calendar.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/base/time-picker/ time-picker.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Clock.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.interface.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TimeIntervalPropertyValue.interface.ts, TimeIntervalPropertyValue.utils.ts; ui:hooks/common/ useReportDirty.ts

## TimeIntervalPropertyValue.utils.ts
- 이 파일을 씀 (2): ui:components/common/CustomPropertyTable/CustomPropertiesWidget/ CustomPropertyListItem.utils.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ TimeIntervalPropertyValue.tsx
