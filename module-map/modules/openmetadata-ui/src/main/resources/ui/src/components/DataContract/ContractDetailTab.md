# openmetadata-ui/src/main/resources/ui/src/components/DataContract/ContractDetailTab

데이터 계약의 상세 내용을 보여 주는 ContractDetail 화면. ContractAllResult 와 ContractResultFilter 로 실행 결과를 다룬다.

## ContractDetail.tsx
- 이 파일을 씀 (1): ui:components/DataContract/ContractTab/ ContractTab.tsx
- 이 파일이 씀 (32): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/AlertBar/ AlertBar.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/DataContract/ContractExecutionChart/ ContractExecutionChart.component.tsx; ui:components/DataContract/ContractQualityCard/ ContractQualityCard.component.tsx; ui:components/DataContract/ContractSLACard/ ContractSLA.component.tsx; ui:components/DataContract/ContractSchemaTable/ ContractSchemaTable.component.tsx; ui:components/DataContract/ContractSecurity/ ContractSecurityCard.component.tsx; ui:components/DataContract/ContractSemantics/ ContractSemantics.component.tsx; ui:components/DataContract/ContractViewSwitchTab/ ContractViewSwitchTab.component.tsx; ui:components/DataContract/ContractYaml/ ContractYaml.component.tsx; ui:components/DataContract/ODCSImportModal/ index.ts; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/OwnerLabel/ OwnerLabel.component.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:constants/ DataContract.constants.ts; ui:enums/ common.enum.ts; ui:rest/ contractAPI.ts; ui:utils/ BlockEditorPureUtils.ts, EntityNameUtils.ts, TablePureUtils.ts, ToastUtils.ts; ui:utils/DataContract/ DataContractUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ dataContract.json; schema:entity/datacontract/ dataContractResult.json; schema:type/ contractExecutionStatus.json

## contract.interface.ts
- 이 파일을 씀 (1): ui:rest/ contractAPI.ts
- 쓰는 스키마 (2): schema:entity/datacontract/ dataContractResult.json; schema:type/ paging.json
