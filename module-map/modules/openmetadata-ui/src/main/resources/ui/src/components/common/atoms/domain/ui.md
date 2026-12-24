# openmetadata-ui/src/main/resources/ui/src/components/common/atoms/domain/ui

도메인과 데이터 프로덕트 목록의 셀 렌더러와 열, 카드 템플릿, 필터를 만드는 훅 모음. 이름·유형·소유자·용어집 태그 셀을 그린다.

## domainFieldRenderers.tsx
- 이 파일을 씀 (3): ui:components/DataProduct/ DataProductListPage.tsx; ui:components/common/atoms/domain/ui/ useDomainCardTemplates.tsx, useDomainTableColumns.tsx
- 이 파일이 씀 (11): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DomainListing/components/ DomainTypeChip.tsx; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/TagBadgeList/ TagBadgeList.component.tsx; ui:constants/ constants.ts; ui:utils/ EntityNameUtils.ts, IconUtils.tsx, TagsPureUtils.ts, TooltipUtils.tsx
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/domains/ dataProduct.json, domain.json; schema:type/ tagLabel.json

## useDataProductFilters.tsx
- 이 파일을 씀 (1): ui:components/DataProduct/ DataProductListPage.tsx
- 이 파일이 씀 (6): ui:components/Explore/ ExplorePage.interface.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.interface.ts; ui:components/common/atoms/filters/ useQuickFiltersWithComponent.tsx; ui:constants/ DataProduct.constants.ts; ui:enums/ search.enum.ts; ui:interface/ search.interface.ts

## useDomainCardTemplates.tsx
- 이 파일을 씀 (3): ui:components/DataProduct/ DataProductListPage.tsx; ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (9): ui-core:components/base/avatar/ avatar.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/atoms/domain/ui/ domainFieldRenderers.tsx; ui:utils/ EntityNameUtils.ts, IconUtils.tsx, TooltipUtils.tsx
- 쓰는 스키마 (2): schema:entity/domains/ dataProduct.json, domain.json

## useDomainColumns.tsx
- 이 파일을 씀 (1): ui:components/common/atoms/domain/compositions/ useDomainListing.tsx
- 이 파일이 씀 (2): ui:components/common/atoms/shared/types/ index.ts; ui:utils/ TagsPureUtils.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## useDomainFilters.tsx
- 이 파일을 씀 (2): ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (6): ui:components/Explore/ ExplorePage.interface.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.interface.ts; ui:components/common/atoms/filters/ useQuickFiltersWithComponent.tsx; ui:constants/ Domain.constants.ts; ui:enums/ search.enum.ts; ui:interface/ search.interface.ts

## useDomainRenderers.tsx
- 이 파일을 씀 (1): ui:components/common/atoms/domain/compositions/ useDomainListing.tsx
- 이 파일이 씀 (2): ui:components/DomainListing/components/ DomainTypeChip.tsx; ui:components/common/atoms/shared/types/ index.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json

## useDomainTableColumns.tsx
- 이 파일을 씀 (2): ui:components/Domain/SubDomainsTable/ SubDomainsTable.component.tsx; ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (2): ui:components/common/EntityListingTable/ EntityListingTable.interface.ts; ui:components/common/atoms/domain/ui/ domainFieldRenderers.tsx
- 쓰는 스키마 (1): schema:entity/domains/ domain.json
