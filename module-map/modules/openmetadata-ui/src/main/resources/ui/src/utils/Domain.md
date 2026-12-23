# openmetadata-ui/src/main/resources/ui/src/utils/Domain

도메인 상세 페이지 설정. DomainClassBase 의 탭 구성, getDomainDryRunImpacts 로 도메인 변경 시 영향 미리보기, LazyDataQualityDashboard 지연 로딩을 제공한다.

## DomainClassBase.ts
- 이 파일을 씀 (10): ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/common/CoverImage/ useEditCoverImage.tsx; ui:components/common/atoms/domain/compositions/ useDomainListing.tsx; ui:components/common/atoms/domain/ui/ useDomainFilters.tsx, useDomainTableColumns.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearchFilterBar.utils.ts; ui:utils/ DomainUtils.tsx; ui:utils/CustomizePage/ CustomizePageDispatchUtils.ts; ui:utils/GenericWidget/ GenericWidgetUtils.tsx
- 이 파일이 씀 (18): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Domain/DomainTabs/DataProductsTab/ DataProductsTab.interface.ts; ui:components/Explore/ ExplorePage.interface.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:components/common/atoms/shared/ types.ts; ui:constants/ CustomizeWidgets.constants.ts, Domain.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ CustomizeDetailPage.enum.ts, entity.enum.ts; ui:interface/ feed.interface.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts; ui:utils/ DomainUtils.tsx; ui:utils/CustomizePage/ CustomizePagePureUtils.ts; ui:utils/Domain/ LazyDomainComponents.tsx; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:api/domains/ createDomain.json; schema:entity/domains/ domain.json; schema:system/ui/ uiCustomization.json

## DomainDryRunUtils.ts
- 이 파일을 씀 (2): ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx
- 쓰는 스키마 (1): schema:type/ bulkOperationResult.json

## LazyDomainComponents.tsx
- 이 파일을 씀 (4): ui:pages/TagPage/ TagPage.tsx; ui:utils/ DataProductUtils.tsx; ui:utils/Domain/ DomainClassBase.ts; ui:utils/Glossary/ GlossaryTermClassBase.ts
- 이 파일이 씀 (2): ui:components/DataQuality/DataQualityDashboard/ DataQualityDashboard.component.tsx; ui:components/common/Loader/ Loader.tsx
