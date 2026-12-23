# openmetadata-ui/src/main/resources/ui/src/components/Glossary/GlossaryTerms/tabs

용어집 용어 상세의 탭들. 연결된 자산 AssetsTabs, 동의어, 참조, 관련 용어(RelatedTerms, TermsRowEditor)를 보여주고 편집한다.

## AssetsTabs.component.tsx
- 이 파일을 씀 (11): ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:pages/TagPage/ TagPage.tsx; ui:utils/ DataProductUtils.tsx, DomainUtils.tsx; ui:utils/Domain/ DomainClassBase.ts; ui:utils/Glossary/ GlossaryTermClassBase.ts, GlossaryTermUtils.tsx
- 이 파일이 씀 (39): ui:/ queryClient.ts; ui:components/DataAssets/DomainAssetDryRunModal/ DomainAssetDryRunModal.component.tsx; ui:components/Explore/ ExplorePage.interface.ts, ExploreQuickFilters.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.interface.ts; ui:components/Modals/ConfirmationModal/ ConfirmationModal.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolderNew.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ Assets.constants.ts, constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ search.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts; ui:rest/ dataProductAPI.ts, domainAPI.ts, glossaryAPI.ts, searchAPI.ts, tagAPI.ts; ui:rest/queries/ domainQuery.ts; ui:utils/ AdvancedSearchPureUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts, ExplorePureUtils.ts, SearchPureUtils.ts, StringUtils.ts, TagsPureUtils.ts, ToastUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/Domain/ DomainDryRunUtils.ts; ui:utils/ExplorePage/ ExplorePageUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (6): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:entity/domains/ dataProduct.json, domain.json; schema:type/ bulkOperationResult.json, entityReference.json

## AssetsTabs.interface.ts
- 이 파일을 씀 (21): ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionDrawer.tsx, AssetSelectionModal.interface.ts, AssetSelectionModal.tsx, useAssetSelectionState.ts; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/common/atoms/domain/ui/ useDataProductFilters.tsx, useDomainFilters.tsx; ui:components/common/atoms/filters/ useQuickFiltersWithComponent.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/hooks/ useColumnGridFilters.tsx; ui:pages/TagPage/ TagPage.tsx; ui:rest/ dataProductAPI.ts; ui:utils/ AdvancedSearchPureUtils.ts, DataProductUtils.tsx, DomainUtils.tsx; ui:utils/Assets/ AssetsUtils.tsx
- 이 파일이 씀 (3): ui:components/Explore/ ExplorePage.interface.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts

## GlossaryTermReferences.tsx
- 이 파일을 씀 (1): ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (8): ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/GlossaryTerms/ GlossaryTermReferencesModal.component.tsx; ui:components/common/ExpandableCard/ ExpandableCard.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:constants/ Feeds.constants.ts, constants.ts; ui:utils/ EntityDiffPureUtils.ts, GlossaryUtils.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## GlossaryTermSynonyms.tsx
- 이 파일을 씀 (1): ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (7): ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/common/ExpandableCard/ ExpandableCard.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/TagButton/ TagButton.component.tsx; ui:constants/ Feeds.constants.ts, constants.ts; ui:utils/ EntityDiffPureUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## RelatedTerms.interface.ts
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx, TermsRowEditor.component.tsx
- 이 파일이 씀 (1): ui:utils/ EntityVersionUtils.interface.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## RelatedTerms.tsx
- 이 파일을 씀 (1): ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (20): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.interface.ts, TermsRowEditor.component.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/common/ExpandableCard/ ExpandableCard.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:constants/ Feeds.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:rest/ glossaryAPI.ts; ui:utils/ BlockEditorPureUtils.ts, EntityDiffPureUtils.ts, EntityNameUtils.ts, EntityVersionUtils.interface.ts, PermissionsUtils.ts, RouterUtils.ts
- 쓰는 스키마 (5): schema:configuration/ glossaryTermRelationSettings.json; schema:entity/ type.json; schema:entity/data/ glossaryTerm.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ termRelation.json

## TermsRowEditor.component.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.interface.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts, EntityReferenceUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json
