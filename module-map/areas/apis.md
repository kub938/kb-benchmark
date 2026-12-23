# 영역: apis

API collections and endpoints.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티 저장소 계층. EntityRepository 와 엔티티별 Repository, CollectionDAO 와 DAO 인터페이스가 DB 조회와 저장을 맡고, 태그 적용과 컬럼, 활동 스트림, 리니지, 컨텍스트 메모리를 처리한다.
- 이 영역의 파일 3개 (폴더 전체 211개): APICollectionRepository.java, APIEndpointRepository.java, APIServiceRepository.java
- 이어진 모듈: schema:type, service:util, service:resources/apis, service:

## service:resources/apis
API 컬렉션(APICollectionResource)과 API 엔드포인트(APIEndpointResource)를 다루는 REST API. 목록·조회·일괄 생성과 갱신, 오래된 항목 삭제(deleteStale)를 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(APICollectionResource.java, APIEndpointResource.java); 새 이름: ApiEndpointSchemaFieldList, getSchemaFieldsByFQN
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/services/apiservices
API 서비스 REST API. APIServiceResource 가 API 서비스의 목록·조회·생성·수정·삭제와 테스트 연결 결과 추가를 처리하고 APIServiceMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(APIServiceMapper.java, APIServiceResource.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services, schema:type, service:jdbi3
