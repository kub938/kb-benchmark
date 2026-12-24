# openmetadata-ui/src/main/resources/ui/src/components/common/atoms/domain/ui

도메인과 데이터 제품 목록의 UI 조각. useDomainColumns, useDomainTableColumns, useDomainFilters 훅과 이름, 유형, 소유자, 전문가, 태그 셀 렌더러(domainFieldRenderers)를 둔다.

## DataProductDescriptionField.tsx
- 이 파일을 씀 (1): ui:components/common/atoms/domain/ui/ useDomainCardTemplates.tsx
- 이 파일이 씀 (5): ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:constants/ constants.ts; ui:utils/ BlockEditorPureUtils.ts, RichTextStringUtils.ts

## domainFieldRenderers.tsx
- 이 파일을 씀 (4): ui:components/DataProduct/ DataProductListPage.tsx; ui:components/common/atoms/domain/ui/ useCustomizableListingColumns.tsx, useDomainCardTemplates.tsx, useDomainTableColumns.tsx
- 이 파일이 씀 (13): ui-core:components/application/owner/ owner.tsx; ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DomainListing/components/ DomainTypeChip.tsx; ui:components/Tag/TagsViewer/ TagsViewer.tsx; ui:components/common/DomainTags/ DomainTags.tsx; ui:constants/ constants.ts; ui:utils/ EntityNameUtils.ts, IconUtils.tsx, InteractiveTargetUtils.ts, TagsPureUtils.ts, TooltipUtils.tsx
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/domains/ dataProduct.json, domain.json; schema:type/ tagLabel.json

## useCustomizableListingColumns.tsx
- 이 파일을 씀 (2): ui:components/DataProduct/ DataProductListPage.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (13): ui:components/Database/SchemaTable/ ColumnCustomPropertyCell.tsx; ui:components/common/EntityListingTable/ EntityListingTable.interface.ts; ui:components/common/Table/ useColumnCustomization.ts; ui:components/common/Table/ColumnCustomizeDropdown/ ColumnCustomizeDropdown.tsx; ui:components/common/atoms/domain/ui/ domainFieldRenderers.tsx; ui:constants/ TableKeys.constants.ts; ui:context/RouteVisibilityProvider/ RouteVisibilityProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useEntityTypeCustomProperties.ts; ui:utils/ EntityNameUtils.ts, EntityStatusUtils.ts, TablePureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/domains/ dataProduct.json, domain.json

## useDataProductFilters.tsx
- 이 파일을 씀 (1): ui:components/DataProduct/ DataProductListPage.tsx
- 이 파일이 씀 (6): ui:components/Explore/ ExplorePage.interface.ts; ui:components/common/atoms/filters/ useQuickFiltersWithComponent.tsx; ui:enums/ Assets.enum.ts, search.enum.ts; ui:interface/ search.interface.ts; ui:utils/DataProduct/ DataProductClassBase.ts

## useDomainCardTemplates.tsx
- 이 파일을 씀 (3): ui:components/DataProduct/ DataProductListPage.tsx; ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (9): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/atoms/domain/ui/ DataProductDescriptionField.tsx, domainFieldRenderers.tsx; ui:utils/ EntityNameUtils.ts, IconUtils.tsx, TooltipUtils.tsx
- 쓰는 스키마 (2): schema:entity/domains/ dataProduct.json, domain.json

## useDomainColumns.tsx
- 이 파일을 씀 (1): ui:components/common/atoms/domain/compositions/ useDomainListing.tsx
- 이 파일이 씀 (2): ui:components/common/atoms/shared/ types.ts; ui:utils/ TagsPureUtils.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## useDomainFilters.tsx
- 이 파일을 씀 (2): ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (6): ui:components/Explore/ ExplorePage.interface.ts; ui:components/common/atoms/filters/ useQuickFiltersWithComponent.tsx; ui:enums/ Assets.enum.ts, search.enum.ts; ui:interface/ search.interface.ts; ui:utils/Domain/ DomainClassBase.ts

## useDomainRenderers.tsx
- 이 파일을 씀 (1): ui:components/common/atoms/domain/compositions/ useDomainListing.tsx
- 이 파일이 씀 (2): ui:components/DomainListing/components/ DomainTypeChip.tsx; ui:components/common/atoms/shared/ types.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## useDomainTableColumns.tsx
- 이 파일을 씀 (2): ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (4): ui:components/common/EntityListingTable/ EntityListingTable.interface.ts; ui:components/common/atoms/domain/ui/ domainFieldRenderers.tsx; ui:utils/ EntityStatusUtils.ts; ui:utils/Domain/ DomainClassBase.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json
