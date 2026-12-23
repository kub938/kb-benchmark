# openmetadata-ui/src/main/resources/ui/src/components/DomainListing/hooks

도메인 목록의 훅 모음. useDomainListingData 가 목록을 조회하고 useDomainCreateDrawer 가 도메인 생성 드로어와 커버 이미지 업로드를 맡는다.

## useDomainCreateDrawer.tsx
- 이 파일을 씀 (2): ui:components/DomainListing/ DomainListPage.tsx; ui:components/governance/marketplace/AddNewMenu/ AddNewMenu.tsx
- 이 파일이 씀 (8): ui:components/Domain/ DomainPage.interface.ts; ui:components/Domain/AddDomainForm/ AddDomainForm.component.tsx, AddDomainForm.interface.ts; ui:components/common/atoms/drawer/ useFormDrawer.tsx; ui:enums/ entity.enum.ts; ui:rest/ domainAPI.ts; ui:utils/ CoverImageUploadUtils.tsx, FormDrawerUtils.ts
- 쓰는 스키마 (1): schema:api/domains/ createDomain.json

## useDomainListingData.tsx
- 이 파일을 씀 (1): ui:components/DomainListing/ DomainListPage.tsx
- 이 파일이 씀 (5): ui:components/common/atoms/domain/compositions/ useDomainListing.tsx; ui:components/common/atoms/shared/ types.ts; ui:hooks/ useDomainStore.ts, useMarketplaceStore.ts; ui:pages/ExplorePage/ ExplorePage.interface.ts
- 쓰는 스키마 (1): schema:entity/domains/ domain.json
