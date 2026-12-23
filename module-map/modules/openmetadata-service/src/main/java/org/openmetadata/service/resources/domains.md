# openmetadata-service/src/main/java/org/openmetadata/service/resources/domains

도메인과 데이터 제품 REST API. DomainResource 와 DataProductResource 가 목록·조회·생성·수정, 스타일 목록(listStyles), 자산 일괄 추가·제거(bulkAddAssets)와 그 결과 응답(buildBulkAssetsResponse)을 처리한다.

## DataProductMapper.java
- 이 파일을 씀 (1): service:resources/domains/ DataProductResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/domains/ createDataProduct.json; schema:entity/domains/ dataProduct.json

## DataProductResource.java
- 이 파일을 씀 (1): service:jdbi3/ DataProductRepository.java
- 이 파일이 씀 (19): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:exception/ EntityNotFoundException.java; service:governance/approval/ ApprovalGate.java; service:jdbi3/ DataProductRepository.java, ListFilter.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/domains/ DataProductMapper.java; service:resources/tags/ TagLabelUtil.java; service:security/ Authorizer.java, ChangeActor.java, DefaultAuthorizer.java, PatchRequester.java; service:security/policyevaluator/ OperationContext.java; service:util/ FullyQualifiedName.java, ODPSConverter.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (12): schema:api/ bulkAssets.json; schema:api/domains/ createDataProduct.json, dataProductPortsView.json; schema:entity/domains/ dataProduct.json; schema:entity/domains/odps/ odpsDataProduct.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:type/ basic.json, bulkOperationResult.json, changeEvent.json, entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ dataProductAPI.ts

## DomainMapper.java
- 이 파일을 씀 (1): service:resources/domains/ DomainResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/domains/ createDomain.json; schema:entity/domains/ domain.json; schema:type/ include.json

## DomainResource.java
- 이 파일을 씀 (1): service:jdbi3/ DomainRepository.java
- 이 파일이 씀 (20): service:/ Entity.java; service:governance/approval/ ApprovalGate.java; service:jdbi3/ DomainRepository.java, DomainStyleReader.java, ListFilter.java, TaskRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/domains/ DomainMapper.java; service:resources/tasks/ TaskAboutVisibility.java; service:security/ Authorizer.java, DefaultAuthorizer.java, PatchRequester.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java; service:util/ EntityHierarchyList.java, EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (11): schema:api/ bulkAssets.json; schema:api/domains/ createDomain.json, domainStyles.json; schema:entity/domains/ domain.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/tasks/ task.json; schema:type/ bulkOperationResult.json, changeEvent.json, entityHierarchy.json, entityHistory.json, include.json
- API (1): ui:rest/ domainAPI.ts
