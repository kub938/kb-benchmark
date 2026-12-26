# 영역: messaging-pipelines-storage

Topics, pipelines, containers and search-index entities.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 7개 (폴더 전체 224개): ContainerRepository.java, PipelineImpactLoader.java, PipelineRepository.java, PipelineServiceRepository.java, PipelineStatusTimeSeriesDAO.java, SearchIndexRepository.java, TopicRepository.java
- 이어진 모듈: schema:type, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, common/src/main/java/org/openmetadata/common/utils

## service:resources/pipelines
파이프라인 REST API. PipelineResource 가 파이프라인의 목록·조회·일괄 생성과 갱신, 실행 상태(PipelineStatus)와 요약 조회를 처리하고 PipelineMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(PipelineResource.java); 새 이름: PipelineTaskList, getTasksPaginatedByFQN
- 이어진 모듈: schema:type, service:jdbi3, service:resources, service:util

## service:resources/searchindex
검색 인덱스 엔티티 REST API. SearchIndexResource 가 SearchIndex 의 목록·조회·일괄 생성과 갱신·오래된 항목 삭제·설명 수정을 처리하고 Mapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SearchIndexResource.java); 새 이름: SearchIndexFieldList, getFieldsPaginatedByFQN
- 이어진 모듈: schema:type, service:jdbi3, service:resources, schema:api/data

## service:resources/storages
스토리지 컨테이너(Container)를 관리하는 REST API. ContainerResource 가 목록, 조회, 일괄 생성, 오래된 항목 삭제, 패치, 팔로워를 처리하고 ContainerMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ContainerResource.java); 새 이름: ContainerDataModelColumnList, getDataModelColumnsByFQN
- 이어진 모듈: schema:type, service:jdbi3, service:resources, schema:api/data

## service:resources/topics
메시징 토픽(Topic)을 관리하는 REST API. TopicResource 가 목록, 조회, 일괄 생성, 오래된 항목 삭제, 설명 수정, 버전을 처리하고 TopicMapper 가 요청을 엔티티로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TopicResource.java); 새 이름: TopicSchemaFieldList, getSchemaFieldsByFQN, searchSchemaFieldsByFQN, schemaFieldSortBy
- 이어진 모듈: schema:type, service:jdbi3, service:resources, schema:api/data
