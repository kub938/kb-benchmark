# 영역: metrics

메트릭 엔티티의 생성 폼, 자산 탭, 커스텀 속성 값 등 메트릭 상세 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Metric/MetricDetails
Metric 엔티티 상세 페이지를 구성하는 MetricDetails 컴포넌트와 MetricDetailsProps 타입을 둔다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, ui:hooks, schema:entity/data

## ui:components/Metric/MetricDimensions
Metric 상세에서 차원(dimensions) 정보를 보여 주고 편집하는 MetricDimensions 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/Customization/GenericProvider, ui:components/Metric/MetricSemanticList, ui:utils/MetricEntityUtils

## ui:components/Metric/MetricExpression
Metric 상세에서 계산식(expression)을 표시하고 편집하는 MetricExpression 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:utils/MetricEntityUtils, schema:api/data, schema:entity/data

## ui:components/Metric/MetricHeaderInfo
Metric 상세 헤더의 정보 영역. MetricHeaderInfo 와 측정 단위를 보여 주는 UnitOfMeasurementInfoItem 으로 구성된다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:constants, ui:utils, ui:utils/MetricEntityUtils

## ui:components/Metric/MetricMeasures
Metric 의 측정값(measures) 정보를 보여 주는 MetricMeasures 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:components/Customization/GenericProvider, ui:components/Metric/MetricSemanticList, ui:utils/MetricEntityUtils

## ui:components/Metric/MetricSemanticList
Metric 의 시맨틱 항목 목록을 렌더링하는 MetricSemanticList 컴포넌트와 MetricSemanticItem, MetricSemanticListProps 타입.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui-core:components/base/badges, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Metric/MetricVersion
Metric 의 버전 변경 이력을 비교해 보여 주는 MetricVersion 컴포넌트와 MetricVersionProp 타입.
- 파일 2개
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:constants

## ui:components/Metric/RelatedMetrics
Metric 의 연관 지표 목록을 보여 주는 RelatedMetrics 와 연관 지표를 선택하는 RelatedMetricsForm 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/DataAssets/DataAssetAsyncSelectList, schema:entity/data, schema:type

## ui:pages/MetricsPage/AddMetricPage
메트릭 추가 페이지. AddMetricPage.tsx 가 새 메트릭을 만드는 폼을 보여주고 저장한다.
- 파일 1개
- 이어진 모듈: ui:constants, ui:utils, ui:components/AppRouter, ui:enums

## ui:pages/MetricsPage/MetricDetailsPage
메트릭 상세 페이지. MetricDetailsPage.tsx 가 메트릭의 정보와 탭을 불러와 보여준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:enums, ui:context/PermissionProvider, ui:hooks

## ui:pages/MetricsPage/MetricListPage
메트릭 목록 페이지. MetricListPage.tsx 가 메트릭을 목록으로 보여주고 필터링한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:components/common/HeaderBreadcrumb
