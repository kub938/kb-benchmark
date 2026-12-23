# openmetadata-ui/src/main/resources/ui/src/components/DataAssets/EntityHeaderProperties

엔티티 상세 헤더에 표시할 커스텀 속성 UI. EntityHeaderProperties, CustomizeEntityHeaderPanel, HeaderCustomPropertyEditor 와 useHeaderCustomProperties 훅이 고정할 속성을 고르고 편집한다.

## CustomizeEntityHeaderPanel.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/EntityHeaderProperties/ EntityHeaderProperties.tsx
- 이 파일이 씀 (19): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx, close-button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ DotsGrid.tsx, Info.tsx, Lock01.tsx, Search.tsx, Sliders02.tsx; ui:components/DataAssets/EntityHeaderProperties/ EntityHeaderProperties.types.ts; ui:components/Settings/CustomProperty/ CustomPropertyTable.utils.ts; ui:constants/ EntityHeaderProperties.constants.ts; ui:hooks/common/ useDebouncedValue.ts; ui:utils/ EntityHeaderProperties.utils.ts
- 쓰는 스키마 (1): schema:system/ui/ page.json

## EntityHeaderProperties.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx
- 이 파일이 씀 (11): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ ChevronDown.tsx, ChevronUp.tsx, Sliders02.tsx; ui:components/DataAssets/EntityHeaderProperties/ CustomizeEntityHeaderPanel.tsx, EntityHeaderProperties.types.ts, HeaderPropertyField.tsx; ui:constants/ EntityHeaderProperties.constants.ts; ui:utils/ EntityHeaderProperties.utils.ts
- 쓰는 스키마 (1): schema:system/ui/ page.json

## EntityHeaderProperties.types.ts
- 이 파일을 씀 (8): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx, DataAssetsHeader.interface.ts; ui:components/DataAssets/EntityHeaderProperties/ CustomizeEntityHeaderPanel.tsx, EntityHeaderProperties.tsx, HeaderPropertyField.tsx, useHeaderCustomProperties.tsx; ui:utils/ DataAssetsHeader.utils.tsx, EntityHeaderProperties.utils.ts
- 이 파일이 씀 (1): ui:constants/ EntityHeaderProperties.constants.ts
- 쓰는 스키마 (1): schema:system/ui/ page.json

## HeaderCustomPropertyEditor.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/EntityHeaderProperties/ useHeaderCustomProperties.tsx
- 이 파일이 씀 (4): ui-core:components/application/modals/ modal.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.utils.ts, CustomPropertyEditModal.tsx; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## HeaderPropertyField.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/EntityHeaderProperties/ EntityHeaderProperties.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ Edit01.tsx, Plus.tsx; ui:components/DataAssets/EntityHeaderProperties/ EntityHeaderProperties.types.ts; ui:constants/ constants.ts; ui:utils/ EntityHeaderProperties.utils.ts

## useHeaderCustomProperties.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx
- 이 파일이 씀 (15): ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.interface.ts; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts; ui:components/DataAssets/EntityHeaderProperties/ EntityHeaderProperties.types.ts, HeaderCustomPropertyEditor.tsx; ui:components/Settings/CustomProperty/ CustomPropertyTable.utils.ts; ui:components/common/CustomPropertyTable/ useCustomPropertyValueSave.interface.ts, useCustomPropertyValueSave.ts; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.utils.ts, CustomPropertyRenderers.ts; ui:constants/ EntityHeaderProperties.constants.ts; ui:hooks/ useEntityTypeCustomProperties.ts; ui:utils/ EntityHeaderProperties.utils.ts, EntityNameUtils.ts; ui:utils/Assets/ AssetsUtils.tsx
- 쓰는 스키마 (1): schema:system/ui/ page.json
