# openmetadata-ui/src/main/resources/ui/src/components/Glossary/GlossaryTerms/tabs

용어집 용어 상세의 탭들. 자산(AssetsTabs) 추가·삭제 일괄 작업, 실현 자산, 참조, 동의어, 관련 용어(RelatedTerms, TermsRowEditor) 편집을 맡는다.

## AssetsTabs.component.tsx
- 이 파일을 씀 (14): ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Metric/MetricAssetsTab/ MetricAssetsTab.tsx; ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/discovery/personal-space/MyData/components/ MyDataAssetsList.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersAssetsTab.tsx; ui:pages/TagPage/ TagPage.tsx; ui:utils/ DataProductUtils.tsx, DomainUtils.tsx; ui:utils/Domain/ DomainClassBase.ts; ui:utils/Glossary/ GlossaryTermClassBase.ts, GlossaryTermUtils.tsx
- 이 파일이 씀 (56): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton-paragraph.tsx; ui-core:components/foundations/ typography.tsx; ui:/ queryClient.ts; ui:components/DataAssets/DomainAssetDryRunModal/ DomainAssetDryRunModal.component.tsx; ui:components/Explore/ ExplorePage.interface.ts, ExploreQuickFilters.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.interface.ts, AssetsTabs.utils.ts; ui:components/Modals/ConfirmationModal/ ConfirmationModal.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolderNew.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:enums/ Assets.enum.ts, entity.enum.ts, search.enum.ts; ui:hooks/paging/ usePaging.ts; ui:interface/ search.interface.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts; ui:rest/ dataProductAPI.ts, domainAPI.ts, glossaryAPI.ts, metricTabsAPI.ts, metricsAPI.ts, searchAPI.ts, tagAPI.ts; ui:rest/queries/ domainQuery.ts; ui:utils/ AdvancedSearchPureUtils.ts, EntityNameUtils.ts, EntityReferenceUtils.ts, ExplorePureUtils.ts, PermissionDerivation.ts, SearchPureUtils.ts, StringUtils.ts, TagsPureUtils.ts, ToastUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/Domain/ DomainDryRunUtils.ts; ui:utils/ExplorePage/ ExplorePageUtils.ts; ui:utils/MetricEntityUtils/ MetricPureUtils.ts; ui:utils/common/ layout.utils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (7): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json, metric.json; schema:entity/domains/ dataProduct.json, domain.json; schema:type/ bulkOperationResult.json, entityReference.json

## AssetsTabs.interface.ts
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/Settings/Users/ Users.component.tsx
- 이 파일이 씀 (4): ui:components/Explore/ ExplorePage.interface.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ Assets.enum.ts

## AssetsTabs.utils.ts
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx
- 이 파일이 씀 (4): ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.interface.ts; ui:constants/ constants.ts; ui:utils/ ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:type/ bulkOperationResult.json

## GlossaryTermRealizedAssets.component.tsx
- 이 파일을 씀 (1): ui:utils/Glossary/ GlossaryTermUtils.tsx
- 이 파일이 씀 (3): ui-core:components/foundations/ typography.tsx; ui:components/OntologyExplorer/ OntologyConceptRealization.component.tsx; ui:rest/ glossaryAPI.ts
- 쓰는 스키마 (1): schema:type/ assetRealization.json

## GlossaryTermReferences.tsx
- 이 파일을 씀 (1): ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (9): ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/GlossaryTermBadges/ GlossaryTermBadges.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermReferencesModal.component.tsx; ui:components/common/WidgetActionButton/ WidgetActionButton.tsx; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:constants/ Feeds.constants.ts, constants.ts; ui:utils/ EntityDiffPureUtils.ts, PermissionDerivation.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## GlossaryTermSynonyms.tsx
- 이 파일을 씀 (1): ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/GlossaryTermBadges/ GlossaryTermBadges.tsx; ui:components/common/WidgetActionButton/ WidgetActionButton.tsx; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:constants/ Feeds.constants.ts, Glossary.contant.ts, constants.ts; ui:utils/ EntityDiffPureUtils.ts, PermissionDerivation.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## RelatedTerms.interface.ts
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx, TermsRowEditor.component.tsx
- 이 파일이 씀 (1): ui:utils/ EntityVersionUtils.interface.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json

## RelatedTerms.tsx
- 이 파일을 씀 (1): ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (21): ui-core:components/application/tag/ glossary-tag.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.interface.ts, TermsRowEditor.component.tsx; ui:components/OntologyExplorer/ OntologyExplorer.constants.ts; ui:components/common/WidgetActionButton/ WidgetActionButton.tsx; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:constants/ Feeds.constants.ts, constants.ts; ui:enums/ entity.enum.ts; ui:rest/ glossaryAPI.ts, ontologyAPI.ts; ui:utils/ BlockEditorPureUtils.ts, EntityDiffPureUtils.ts, EntityNameUtils.ts, EntityVersionUtils.interface.ts, PermissionDerivation.ts, RouterUtils.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/data/ glossaryTerm.json, relationshipType.json; schema:type/ termRelation.json

## TermsRowEditor.component.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.tsx
- 이 파일이 씀 (8): ui-core:/ index.ts; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Trash01.tsx; ui:components/Glossary/GlossaryTerms/tabs/ RelatedTerms.interface.ts; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, GlossaryTermPicker.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityReferenceUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ container.json, glossaryTerm.json; schema:type/ tagLabel.json
