# 영역: dashboards-charts

Dashboards, charts, dashboard data models.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 저장소와 DAO 계층. EntityRepository 를 기반으로 TableRepository, GlossaryRepository, ClassificationRepository 같은 엔티티별 저장소와 CollectionDAO, ListFilter 가 DB 조회·저장을 맡는다.
- 이 영역의 파일 4개 (폴더 전체 187개): ChartRepository.java, DashboardDataModelRepository.java, DashboardRepository.java, DashboardServiceRepository.java
- 이어진 모듈: schema:type, service:util, schema:entity/services, service:

## service:resources/charts
차트 엔티티 REST API. ChartResource 가 차트의 목록·조회·버전·일괄 생성과 갱신·오래된 항목 삭제를 처리하고 ChartMapper 가 생성 요청을 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChartResource.java); 이름은 그대로
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/dashboards
대시보드 엔티티 REST API. DashboardResource 가 대시보드의 목록·조회·버전·일괄 생성과 갱신·오래된 항목 삭제를 처리하고 DashboardMapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DashboardResource.java); 이름은 그대로
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, service:

## service:resources/datamodels
대시보드 데이터 모델 REST API. DashboardDataModelResource 가 데이터 모델과 모델 컬럼의 목록·조회·버전·일괄 생성과 갱신을 처리하고 Mapper 가 변환한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DashboardDataModelResource.java); 이름은 그대로
- 이어진 모듈: schema:type, service:jdbi3, schema:api/data, schema:entity/data
