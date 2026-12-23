# 영역: ui-components-data-contract

데이터 계약(Data Contract)을 만들고 보여 주는 UI 컴포넌트 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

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
