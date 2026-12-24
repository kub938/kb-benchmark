# 영역: ml-models

ML models.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
엔티티별 Repository 와 CollectionDAO 로 DB 에 저장하고 조회한다. EntityRepository 를 상속해 테이블, 용어집, 태그, 사용자, 테스트, 워크플로 등 모든 엔티티를 다룬다.
- 이 영역의 파일 2개 (폴더 전체 142개): MlModelRepository.java, MlModelServiceRepository.java
- 이어진 모듈: schema:type, schema:entity/services, service:, service:exception

## service:resources/mlmodels
ML 모델 REST API. MlModelResource 가 MlModel 의 목록·조회·일괄 생성과 갱신·오래된 항목 삭제·팔로워 추가를 처리하고 MlModelMapper 가 변환한다.
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/services/mlmodel
ML 모델 서비스(MlModelService)를 조회·생성·수정·삭제하는 REST API. MlModelServiceResource 가 연결 테스트 결과와 팔로워를 다루고 MlModelServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils
