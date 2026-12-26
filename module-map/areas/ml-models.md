# 영역: ml-models

ML models.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 2개 (폴더 전체 224개): MlModelRepository.java, MlModelServiceRepository.java
- 이어진 모듈: schema:type, service:util, schema:entity/services, service:

## service:resources/mlmodels
ML 모델 REST API. MlModelResource 가 MlModel 의 목록·조회·일괄 생성과 갱신·오래된 항목 삭제·팔로워 추가를 처리하고 MlModelMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MlModelResource.java); 새 이름: MlModelFeatureList, getFeaturesPaginatedByFQN
- 이어진 모듈: schema:type, service:jdbi3, service:resources, schema:api/data

## service:resources/services/mlmodel
ML 모델 서비스(MlModelService)를 조회·생성·수정·삭제하는 REST API. MlModelServiceResource 가 연결 테스트 결과와 팔로워를 다루고 MlModelServiceMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MlModelServiceMapper.java, MlModelServiceResource.java); 이름은 그대로
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, service:resources
