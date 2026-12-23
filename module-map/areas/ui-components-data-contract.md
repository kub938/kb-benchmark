# 영역: ui-components-data-contract

데이터 계약(Data Contract)을 만들고 보여 주는 UI 컴포넌트 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/data-contract/ContractDetailSections
데이터 계약 상세 화면의 섹션들을 그리는 ContractDetailSections 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:utils/DataContract, schema:entity/data, schema:entity/datacontract

## ui:components/data-contract/ContractDiffText
데이터 계약 버전 비교에서 변경된 텍스트를 diff 스타일로 보여주는 ContractDiffText 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:components/DataContract/ContractSLACard, ui:components/DataContract/ContractSchemaTable, ui:components/DataContract/ContractSecurity, ui:components/DataContract/ContractSemantics

## ui:components/data-contract/ContractYamlDiff
데이터 계약 두 버전의 YAML 차이를 줄 단위로 보여주는 ContractYamlDiff 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils/DataContract, schema:entity/data, ui-core:components/base/box, ui-core:components/base/card

## ui:components/data-contract/ODCSExportModal
데이터 계약을 ODCS 형식으로 내보내는 모달 ODCSExportModal.
- 파일 1개
- 이어진 모듈: ui-core:, ui-core:components/application/modals, ui-core:components/base/buttons, ui:components/DataContract/ContractDetailTab

## ui:components/data-contract/ODCSImportReport
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:entity/datacontract, ui-core:icons, ui:components/DataContract/ODCSImportModal, ui:components/data-contract/ODCSImportSummary

## ui:components/data-contract/ODCSImportSummary
ODCS 가져오기 대화상자 오른쪽의 상태 카드. ODCSImportSummary 가 가져오기 보고서의 결과를 요약해 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ODCSImportSummary.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/data-contract/ODCSImportReport, schema:entity/datacontract, ui-core:components/base/badges
