# openmetadata-ui/src/main/resources/ui/src/hooks/governance/dataContract

엔티티의 데이터 계약을 조회하는 훅. useEntityDataContract 가 계약과 실행 상태를 폴링하고 권한이 없는 경우(isContractForbidden)를 구분한다.

## useEntityDataContract.ts
- 이 파일을 씀 (6): ui:components/DataAssets/AssetHealthWidget/ useAssetHealth.ts; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataContract/ContractDetailTab/ ContractDetail.tsx; ui:components/DataContract/ContractTab/ ContractTab.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:pages/governance/ai-registry/ RegistryDetailContent.tsx
- 이 파일이 씀 (3): ui:constants/ Auth.constants.ts; ui:enums/ entity.enum.ts; ui:rest/ contractAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:type/ contractExecutionStatus.json
