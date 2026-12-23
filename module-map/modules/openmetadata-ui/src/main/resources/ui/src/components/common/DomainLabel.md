# openmetadata-ui/src/main/resources/ui/src/components/common/DomainLabel

엔티티의 도메인을 라벨로 보여주는 DomainLabel 컴포넌트와, 엔티티 컨텍스트에서 props 를 얻는 useGenericDomainLabel 훅.

## DomainLabel.component.tsx
- 이 파일을 씀 (20): ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/DataAssets/CommonWidgets/widgets/ DomainWidget.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataAssets/DataAssetsVersionHeader/ DataAssetsVersionHeader.tsx; ui:components/DataProducts/DataProductDomainWidget/ DataProductDomainWidget.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.component.tsx; ui:components/Explore/EntitySummaryPanel/DataProductSummary/ DataProductSummary.component.tsx; ui:components/Glossary/AddGlossary/ AddGlossary.component.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsInfo.component.tsx; ui:components/Settings/Users/ Users.component.tsx; ui:components/Settings/Users/CreateUser/ CreateUser.component.tsx; ui:components/observability/TestSuiteDetail/ TestSuiteDetail.tsx; ui:pages/TeamsPage/ AddTeamForm.tsx; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.component.tsx; ui:utils/ DataAssetSummaryPanelUtils.tsx, LazyTagComponents.tsx, TableColumn.util.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (13): ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.interface.ts; ui:components/common/DomainLabel/ DomainLabel.interface.ts; ui:components/common/DomainSelect/ DomainSelect.tsx, DomainSelectTrigger.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:components/common/DomainTags/ DomainTags.tsx; ui:components/common/WidgetActionButton/ WidgetActionButton.tsx; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:constants/ constants.ts; ui:utils/ DomainSyncUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## DomainLabel.interface.ts
- 이 파일을 씀 (5): ui:components/common/DomainLabel/ DomainLabel.component.tsx, useGenericDomainLabel.ts; ui:utils/ DomainSyncUtils.ts, LazyTagComponents.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx
- 이 파일이 씀 (2): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.interface.ts; ui:enums/ entity.enum.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ user.json

## useGenericDomainLabel.ts
- 이 파일을 씀 (5): ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/DataAssets/CommonWidgets/widgets/ DomainWidget.tsx; ui:components/DataProducts/DataProductDomainWidget/ DataProductDomainWidget.tsx; ui:utils/ LazyTagComponents.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (5): ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/common/DomainLabel/ DomainLabel.interface.ts; ui:enums/ entity.enum.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json
