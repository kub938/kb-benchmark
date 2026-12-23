# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/domains

SDK의 데이터 제품과 도메인 클라이언트. DataProductService 는 자산 일괄 추가·삭제와 입력·출력 포트를, DomainService 는 도메인 생성과 태스크 목록을 다룬다.

## DataProductService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ DataProduct.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ DataProducts.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ DataProductBuilder.java
- 이 파일이 씀 (6): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (4): schema:api/ bulkAssets.json; schema:api/domains/ createDataProduct.json, dataProductPortsView.json; schema:type/ bulkOperationResult.json

## DomainService.java
- 이 파일을 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/entities/ Domain.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ Domains.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/builders/ DomainBuilder.java
- 이 파일이 씀 (7): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/models/ AllModels.java, ListResponse.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/domains/ createDomain.json; schema:entity/tasks/ task.json
