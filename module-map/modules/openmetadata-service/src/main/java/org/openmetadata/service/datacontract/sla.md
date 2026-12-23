# openmetadata-service/src/main/java/org/openmetadata/service/datacontract/sla

데이터 계약 SLA 검증. ContractSlaValidator 가 SlaCheck 로 갱신 주기·지연·가용 시각을 확인하고 TableRefreshHistoryLoader 가 프로파일러 데이터에서 테이블 갱신 시각을 읽는다.

## ContractSlaValidator.java
- 이 파일을 씀 (1): service:jdbi3/ DataContractRepository.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSTableTarget.java; service:datacontract/sla/ RefreshHistoryLoader.java, SlaCheck.java
- 쓰는 스키마 (4): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/ slaValidation.json; schema:type/ entityReference.json

## RefreshHistory.java
- 이 파일을 씀 (3): service:datacontract/sla/ RefreshHistoryLoader.java, SlaCheck.java, TableRefreshHistoryLoader.java
- 쓰는 스키마 (1): schema:entity/datacontract/ slaValidation.json

## RefreshHistoryLoader.java
- 이 파일을 씀 (2): service:datacontract/sla/ ContractSlaValidator.java, TableRefreshHistoryLoader.java
- 이 파일이 씀 (1): service:datacontract/sla/ RefreshHistory.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## RefreshTimes.java
- 이 파일을 씀 (2): service:datacontract/sla/ SlaCheck.java, TableRefreshHistoryLoader.java

## SlaCheck.java
- 이 파일을 씀 (1): service:datacontract/sla/ ContractSlaValidator.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/sla/ RefreshHistory.java, RefreshTimes.java, SlaTimeZone.java
- 쓰는 스키마 (1): schema:entity/datacontract/ slaValidation.json

## SlaTimeZone.java
- 이 파일을 씀 (1): service:datacontract/sla/ SlaCheck.java

## TableRefreshHistoryLoader.java
- 이 파일을 씀 (1): service:jdbi3/ DataContractRepository.java
- 이 파일이 씀 (6): service:datacontract/sla/ RefreshHistory.java, RefreshHistoryLoader.java, RefreshTimes.java; service:jdbi3/ EntityProfileRepository.java, TimeSeriesDAOs.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (4): schema:entity/data/ table.json; schema:entity/datacontract/ slaValidation.json; schema:type/ entityProfile.json, lifeCycle.json
