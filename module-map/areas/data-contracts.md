# 영역: data-contracts

Data contracts and their validation.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps/bundles/dataContracts
DataContractValidationApp. 기존 데이터 계약과 데이터 제품 계약을 주기적으로 검증하고 실패를 통계에 기록한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataContractValidationApp.java); 새 이름: validateWithInheritance
- 이어진 모듈: service:jdbi3, schema:system, schema:type, service:util

## service:datacontract/odcs
ODCS 데이터 계약 가져오기·내보내기. 품질 규칙을 테스트 케이스로 바꾸고(ODCSQualityRuleMapper) SLA 를 변환하며 ODCSImportAnalyzer 가 가져오기 결과를 미리 보여준다.
- 파일 27개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ODCSRuleOperators.java, ODCSSqlQuote.java, ODCSTestCaseBuilder.java); 새 이름: lowerStrictIsBinding, upperStrictIsBinding
- 이어진 모듈: schema:entity/datacontract/odcs, common/src/main/java/org/openmetadata/common/utils, schema:tests, service:util

## service:datacontract/sla
데이터 계약 SLA 검증. ContractSlaValidator 가 SlaCheck 로 갱신 주기·지연·가용 시각을 확인하고 TableRefreshHistoryLoader 가 프로파일러 데이터에서 테이블 갱신 시각을 읽는다.
- 파일 7개
- 이어진 모듈: service:jdbi3, schema:entity/data, schema:entity/datacontract, schema:type

## service:jdbi3
jdbi3 저장소 계층. EntityRepository 와 테이블·대시보드·용어집·태그·KPI 등 엔티티별 Repository, CollectionDAO, ListFilter 가 DB 저장과 조회, 필드 채우기를 맡는다.
- 이 영역의 파일 1개 (폴더 전체 201개): DataContractRepository.java
- 이어진 모듈: schema:type, schema:entity/datacontract, service:util, service:exception

## service:resources/data
데이터 계약 REST API. DataContractResource 가 계약 CRUD, 버전, YAML 생성을 제공하고 ODCSTestCaseWriteGuard 가 가져오기 시 테스트 케이스 쓰기 권한을 검사한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DataContractResource.java, ODCSTestCaseWriteGuard.java); 새 이름: hasSupportedTarget, authorizeContractTargetView, isResolvableReference; 없어진 이름: tableContext, createRequests, updateRequests
- 이어진 모듈: schema:type, service:datacontract/odcs, service:security/policyevaluator, service:jdbi3

## service:util
서버 공용 유틸. EntityUtil, FullyQualifiedName, EntityETag, AsyncService, DescriptionSanitizer, ChildFieldResolver, FlowableCleanup, OutboundUrlPolicy, ODCSConverter 등이 있다.
- 이 영역의 파일 2개 (폴더 전체 93개): ODCSConverter.java, ODPSConverter.java
- 이어진 모듈: schema:type, service:datacontract/odcs, schema:entity/data, schema:entity/datacontract/odcs

## ui:components/DataContract/AddDataContract
데이터 계약을 추가하고 수정하는 AddDataContract 단계별 폼. FormStepProps 로 각 탭 폼 단계를 이어 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddDataContract.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:enums, ui:utils, ui-core:components/application/tabs

## ui:components/DataContract/ContractDetailFormTab
데이터 계약 추가 폼에서 기본 상세 정보를 입력하는 ContractDetailFormTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractDetailFormTab.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui:components/Glossary/AddGlossary, schema:entity/data, ui-core:components/base/box

## ui:components/DataContract/ContractDetailTab
데이터 계약 상세 탭 화면. ContractDetail 컴포넌트가 계약의 내용을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractDetail.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/base/buttons, schema:entity/data

## ui:components/DataContract/ContractExecutionChart
데이터 계약 실행 결과를 차트로 보여 주는 ContractExecutionChart 와 툴팁 컴포넌트.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ContractExecutionChart.component.tsx, ContractExecutionChart.interface.ts, ContractExecutionChartTooltip.component.tsx); 새 이름: ContractExecutionChartTooltipProps
- 이어진 모듈: ui-core:charts, ui:constants, schema:entity/datacontract, ui:utils/DataContract

## ui:components/DataContract/ContractFormStep
데이터 계약 생성·수정 폼의 단계 컴포넌트 ContractFormStep과 ContractFormStepProps 타입을 둔다.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/card

## ui:components/DataContract/ContractLatestResultBadge
데이터 계약 최신 검증 결과 배지. ContractLatestResultBadge가 자산의 Contract 탭으로 이동하는 링크형 상태 표시를 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractLatestResultBadge.tsx); 이름은 그대로
- 이어진 모듈: schema:type, ui-core:components/base/buttons, ui:components/DataAssets/DataAssetsHeader, ui:components/DataProducts/DataProductsDetailsPage

## ui:components/DataContract/ContractQualityCard
데이터 계약의 품질 테스트 상태를 카드로 보여 주는 ContractQualityCard.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractQualityCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:entity/data, schema:tests

## ui:components/DataContract/ContractQualityFormTab
데이터 계약 추가 폼에서 품질 테스트를 고르는 ContractQualityFormTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractQualityFormTab.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/common/EmptyPlaceholder, schema:entity/data, schema:type

## ui:components/DataContract/ContractSLACard
데이터 계약의 SLA 항목을 카드로 보여 주는 ContractSLA 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSLA.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, schema:entity/datacontract, ui-core:components/base/box

## ui:components/DataContract/ContractSLAFormTab
데이터 계약 추가 폼에서 SLA 를 입력하는 ContractSLAFormTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSLAFormTab.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, schema:entity/data, ui-core:components/base/box, ui-core:components/base/form

## ui:components/DataContract/ContractSchemaFormTab
데이터 계약 추가 폼에서 스키마 컬럼을 고르는 ContractSchemaFormTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractScehmaFormTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:rest, ui:constants

## ui:components/DataContract/ContractSchemaTable
데이터 계약에 포함된 스키마 컬럼을 표로 보여 주는 ContractSchemaTable.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSchemaTable.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/Table, schema:entity/data, schema:entity/datacontract, ui-core:components/base/badges

## ui:components/DataContract/ContractSecurity
데이터 계약의 보안 설정을 카드로 보여 주는 ContractSecurityCard.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSecurityCard.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:components/base/badges, ui-core:components/base/card, ui-core:components/base/divider

## ui:components/DataContract/ContractSecurityFormTab
데이터 계약 추가 폼에서 보안 정책을 입력하는 ContractSecurityFormTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSecurityFormTab.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, ui-core:components/application/form-field, ui-core:components/base/buttons

## ui:components/DataContract/ContractSemanticFormTab
데이터 계약 추가 폼에서 시맨틱 규칙을 입력하는 ContractSemanticFormTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSemanticFormTab.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui-core:icons, ui-core:components/base/buttons, schema:entity/data

## ui:components/DataContract/ContractSemantics
데이터 계약의 시맨틱 규칙 목록을 보여 주는 ContractSemantics 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractSemantics.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, schema:entity/datacontract, ui-core:components/base/box

## ui:components/DataContract/ContractStatusAlert
데이터 계약 상태 알림 배너. ContractStatusAlert와 ContractStatusAlertProps 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui-core:components/base/alert, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/DataContract/ContractTab
엔티티 상세 페이지의 계약 탭 ContractTab. 계약의 보기와 추가, 수정을 연결한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, ui:enums, schema:entity/data

## ui:components/DataContract/ContractTermOfService
데이터 계약의 이용 약관 항목을 보여 주는 ContractTermsOfService.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractTermsOfService.component.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:components/BlockEditor, ui:components/DataContract/AddDataContract, ui:components/DataContract/ContractFormStep

## ui:components/DataContract/ContractViewSwitchTab
계약 화면에서 카드 보기와 YAML 보기를 전환하는 ContractViewSwitchTab.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContractViewSwitchTab.component.tsx); 이름은 그대로
- 이어진 모듈: ui:constants, ui-core:components/base/button-group, ui:components/DataContract/ContractDetailTab

## ui:components/DataContract/ContractYaml
데이터 계약을 YAML 문서로 보여 주는 ContractYaml 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/AppRouter, ui:components/DataContract/ContractDetailTab, ui:components/Database/SchemaEditor

## ui:components/DataContract/ODCSImportModal
ODCS 또는 OpenMetadata 형식의 계약 파일을 가져오는 ODCSImportModal. ImportMode 와 파싱된 계약 타입을 쓴다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ODCSImportModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/data-contract/ODCSImportReport, schema:entity/data, ui-core:components/base/buttons

## ui:pages/DataContractRedirectPage
데이터 계약 리다이렉트 페이지. 계약은 자체 페이지가 없어 getContractAssetFqn 으로 자산 FQN 을 구해 해당 자산의 Contract 탭으로 보낸다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/common/Loader, ui:constants, ui:enums
