# openmetadata-ui-core-components/src/main/resources/ui/src/components/application/tag

엔티티 태그 칩 컴포넌트. ClassificationTag, GlossaryTag, DomainTag, DataProductTag, MetricTag, AutoClassificationTag와 크기·색상 상수를 제공한다.

## auto-classification-tag.tsx
- 이 파일을 씀 (3): ui-core:components/ index.ts; ui-core:stories/ EntityTags.stories.tsx; ui:components/Tag/TagsViewer/ TagsViewer.tsx
- 이 파일이 씀 (7): ui-core:components/application/tag/ tag-chip-content.tsx, tag.constants.ts, tag.types.ts; ui-core:components/base/badges/ badges.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ AutomatedTag.tsx; ui-core:utils/ cx.ts

## classification-tag.tsx
- 이 파일을 씀 (21): ui-core:components/ index.ts; ui-core:stories/ ContextCard.stories.tsx, EntityTags.stories.tsx; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Entity/EntityHoverCardDetails/ EntityHoverCardDetails.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/Tag/TagsViewer/ TagsViewer.tsx; ui:components/common/AsyncSelectList/ AsyncSelectList.tsx; ui:components/common/EntityImport/CsvCellPreview/ CsvCellPreview.component.tsx; ui:components/common/EntitySummaryDetails/ EntitySummaryDetails.tsx; ui:components/common/FieldCard/ FieldCard.tsx; ui:components/common/TagSuggestion/ TagSuggestion.tsx; ui:components/common/TagsSection/ TagsSection.tsx; ui:components/common/TierSection/ TierSection.tsx; ui:components/common/TierWidget/ TierWidget.tsx; ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx; ui:pages/governance/ai-registry/ RegistryAssetHeader.tsx, RegistryMetadata.tsx; ui:utils/ DataAssetSummaryPanelUtils.tsx
- 이 파일이 씀 (7): ui-core:components/application/tag/ tag-chip-content.tsx, tag.constants.ts, tag.types.ts; ui-core:components/base/badges/ badges.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ Tag01.tsx; ui-core:utils/ cx.ts

## data-product-tag.tsx
- 이 파일을 씀 (7): ui-core:components/ index.ts; ui-core:stories/ ContextCard.stories.tsx, EntityTags.stories.tsx; ui:components/DataProducts/DataProductsContainer/ DataProductsContainer.component.tsx; ui:components/common/DataProductsSection/ DataProductsSection.tsx; ui:pages/governance/ai-registry/ RegistryMetadata.tsx, RegistryResults.tsx
- 이 파일이 씀 (7): ui-core:components/application/tag/ tag-chip-content.tsx, tag.constants.ts, tag.types.ts; ui-core:components/base/badges/ badges.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ Package.tsx; ui-core:utils/ cx.ts

## domain-tag.tsx
- 이 파일을 씀 (8): ui-core:components/ index.ts; ui-core:stories/ ContextCard.stories.tsx, EntityTags.stories.tsx; ui:components/Entity/EntityHoverCardDetails/ EntityHoverCardDetails.tsx; ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/common/DomainTags/ DomainTags.tsx; ui:pages/governance/ai-registry/ RegistryAssetHeader.tsx, RegistryResults.tsx
- 이 파일이 씀 (8): ui-core:components/application/tag/ tag-chip-content.tsx, tag.constants.ts, tag.types.ts; ui-core:components/base/badges/ badges.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ Globe01.tsx, Inherit.tsx; ui-core:utils/ cx.ts

## glossary-tag.tsx
- 이 파일을 씀 (14): ui-core:components/ index.ts; ui-core:stories/ ContextCard.stories.tsx, EntityTags.stories.tsx, TreeSelect.stories.tsx; ui:components/Entity/EntityHoverCardDetails/ EntityHoverCardDetails.tsx; ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/Tag/TagsViewer/ TagsViewer.tsx; ui:components/common/AsyncSelectList/ AsyncSelectList.tsx; ui:components/common/EntityImport/CsvCellPreview/ CsvCellPreview.component.tsx; ui:components/common/FieldCard/ FieldCard.tsx; ui:components/common/GlossaryTermsSection/ GlossaryTermsSection.tsx; ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx; ui:pages/governance/ai-registry/ RegistryMetadata.tsx
- 이 파일이 씀 (7): ui-core:components/application/tag/ tag-chip-content.tsx, tag.constants.ts, tag.types.ts; ui-core:components/base/badges/ badges.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ GlossaryTerm.tsx; ui-core:utils/ cx.ts

## metric-tag.tsx
- 이 파일을 씀 (3): ui-core:components/ index.ts; ui:components/Entity/EntityHoverCardDetails/ EntityHoverCardDetails.tsx; ui:components/Metric/RelatedMetrics/ RelatedMetrics.tsx
- 이 파일이 씀 (7): ui-core:components/application/tag/ tag-chip-content.tsx, tag.constants.ts, tag.types.ts; ui-core:components/base/badges/ badges.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ Chart.tsx; ui-core:utils/ cx.ts

## tag-chip-content.tsx
- 이 파일을 씀 (7): ui-core:components/ index.ts; ui-core:components/application/tag/ auto-classification-tag.tsx, classification-tag.tsx, data-product-tag.tsx, domain-tag.tsx, glossary-tag.tsx, metric-tag.tsx
- 이 파일이 씀 (2): ui-core:components/foundations/icon/ icon.tsx; ui-core:utils/ cx.ts

## tag.constants.ts
- 이 파일을 씀 (6): ui-core:components/application/tag/ auto-classification-tag.tsx, classification-tag.tsx, data-product-tag.tsx, domain-tag.tsx, glossary-tag.tsx, metric-tag.tsx
- 이 파일이 씀 (1): ui-core:components/application/tag/ tag.types.ts

## tag.types.ts
- 이 파일을 씀 (9): ui-core:components/ index.ts; ui-core:components/application/tag/ auto-classification-tag.tsx, classification-tag.tsx, data-product-tag.tsx, domain-tag.tsx, glossary-tag.tsx, metric-tag.tsx, tag.constants.ts; ui:components/common/DomainTags/ DomainTags.types.ts
