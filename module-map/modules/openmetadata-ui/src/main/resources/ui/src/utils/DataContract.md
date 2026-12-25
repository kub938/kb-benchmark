# openmetadata-ui/src/main/resources/ui/src/utils/DataContract

데이터 계약 유틸. DataContractUtils 의 상태·SLA 판정과 YAML 내보내기, DataContractVersionUtils 의 버전 diff(getContractYamlDiff).

## DataContractSemanticRuleUtils.ts
- 이 파일을 씀 (1): ui:components/DataContract/ContractSemanticFormTab/ ContractSemanticFormTab.tsx
- 이 파일이 씀 (8): ui:constants/ DataContract.constants.ts; ui:enums/ AdvancedSearch.enum.ts, search.enum.ts; ui:utils/ JSONLogicSearchClassBase.ts, SearchPureUtils.ts; ui:utils/i18next/ LocalUtil.tsx; ui:utils/queryBuilder/ hasParent.ts; ui:utils/queryBuilderWidgets/ glossaryTermQueryField.ts

## DataContractUtils.ts
- 이 파일을 씀 (15): ui:components/DataContract/AddDataContract/ AddDataContract.tsx; ui:components/DataContract/ContractDetailTab/ ContractDetail.tsx; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/DataContract/ContractLatestResultBadge/ ContractLatestResultBadge.tsx; ui:components/DataContract/ContractQualityCard/ ContractQualityCard.component.tsx; ui:components/DataContract/ContractQualityFormTab/ ContractQualityFormTab.tsx; ui:components/DataContract/ContractSLACard/ ContractSLA.component.tsx; ui:components/DataContract/ContractSLAFormTab/ ContractSLAFormTab.tsx; ui:components/DataContract/ContractSchemaTable/ ContractSchemaTable.component.tsx; ui:components/DataContract/ContractSemanticFormTab/ ContractSemanticFormTab.tsx; ui:components/DataContract/ContractSemantics/ ContractSemantics.component.tsx; ui:components/DataContract/ContractYaml/ ContractYaml.component.tsx; ui:components/data-contract/ContractDetailSections/ ContractDetailSections.tsx; ui:components/data-contract/ContractYamlDiff/ ContractYamlDiff.tsx; ui:components/data-contract/ODCSExportModal/ ODCSExportModal.tsx
- 이 파일이 씀 (11): ui-core:icons/ ContractAborted.tsx, ContractFailed.tsx, ContractRunning.tsx; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.interface.ts; ui:components/common/StatusBadge/ StatusBadge.interface.ts; ui:constants/ DataContract.constants.ts; ui:enums/ TestSuite.enum.ts, entity.enum.ts; ui:utils/ RouterUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/datacontract/ dataContractResult.json

## DataContractVersionUtils.ts
- 이 파일을 씀 (8): ui:components/DataContract/ContractSLACard/ ContractSLA.component.tsx; ui:components/DataContract/ContractSchemaTable/ ContractSchemaTable.component.tsx; ui:components/DataContract/ContractSecurity/ ContractSecurityCard.component.tsx; ui:components/DataContract/ContractSemantics/ ContractSemantics.component.tsx; ui:components/data-contract/ContractDetailSections/ ContractDetailSections.tsx; ui:components/data-contract/ContractDiffText/ ContractDiffText.tsx; ui:components/data-contract/ContractYamlDiff/ ContractYamlDiff.tsx; ui:pages/data-contract/DataContractVersionPage/ DataContractVersionPage.tsx
- 이 파일이 씀 (3): ui:utils/ BlockEditorPureUtils.ts, EntityDiffPureUtils.ts, TablePureUtils.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/data/ dataContract.json, table.json; schema:type/ entityHistory.json
