# 영역: docker

Docker 로 배포하는 Fuseki RDF 저장소 서버의 업로드 크기와 시간 제한 확장 코드를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## docker/rdf-store/src/main/java/org/openmetadata/fuseki
Fuseki RDF 저장소 서버의 확장 모듈. BoundedGraphStore 가 업로드 크기와 시간을 제한하고 StagedUpload, WriteDeadline 으로 기한이 지난 쓰기를 되돌린다.
- 파일 4개
