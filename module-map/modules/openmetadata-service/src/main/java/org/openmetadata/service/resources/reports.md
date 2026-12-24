# openmetadata-service/src/main/java/org/openmetadata/service/resources/reports

ReportResource 가 Report 엔티티 REST API 를 제공한다. 보고서의 목록·조회·생성·수정과 투표(updateVote), 보고서에 항목 추가를 처리한다.

## ReportResource.java
- 이 파일을 씀 (1): service:jdbi3/ ReportRepository.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:jdbi3/ ListFilter.java, ReportRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:security/ Authorizer.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (5): schema:api/ voteRequest.json; schema:entity/data/ report.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ changeEvent.json, include.json
