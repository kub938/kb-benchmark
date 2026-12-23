# 영역: ml-models

ML models.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 142개): MlModelRepository.java, MlModelServiceRepository.java
- 이어진 모듈: schema:type, schema:entity/services, service:, service:exception

## service:resources/mlmodels
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/services/mlmodel
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/services, schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils
