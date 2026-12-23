# openmetadata-ui/src/main/resources/ui/src/utils/Glossary

글로서리 용어 상세 페이지 유틸. getGlossaryTermDetailPageTabs 로 탭을 구성하고 GlossaryTermClassBase 로 확장하며 deriveCardinality 로 용어 관계의 카디널리티를 계산한다.

## GlossaryTermClassBase.ts
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:utils/Glossary/ GlossaryTermUtils.tsx
- 이 파일이 씀 (11): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ entity.enum.ts; ui:interface/ feed.interface.ts; ui:utils/CustomizePage/ CustomizePagePureUtils.ts; ui:utils/Glossary/ GlossaryTermUtils.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:system/ui/ uiCustomization.json

## GlossaryTermUtils.tsx
- 이 파일을 씀 (1): ui:utils/Glossary/ GlossaryTermClassBase.ts
- 이 파일이 씀 (17): ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericTab/ GenericTab.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/OntologyExplorer/ OntologyExplorer.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.interface.ts, CustomPropertyTable.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityDisplayPureUtils.tsx; ui:utils/Glossary/ GlossaryTermClassBase.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:system/ui/ page.json

## glossaryTermRelationUtils.ts
- 이 파일을 씀 (2): ui:components/OntologyExplorer/hooks/ useGraphData.ts; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx
- 쓰는 스키마 (1): schema:configuration/ glossaryTermRelationSettings.json
