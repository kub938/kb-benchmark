# 영역: metrics

메트릭 엔티티의 생성 폼, 자산 탭, 커스텀 속성 값 등 메트릭 상세 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Metric/AddMetric
메트릭 추가 폼과 생성 서랍(AddMetricForm, useMetricCreateDrawer). transformMetricFormData 가 폼 값을 CreateMetric payload 로 바꾸고 접수 폼을 불러온다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AddMetricForm.tsx, useMetricCreateDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:entity, ui-core:components/application/form-field

## ui:components/Metric/MetricAssetsTab
메트릭 상세의 자산 탭. MetricAssetsTab 이 메트릭과 연결된 데이터 자산 목록을 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricAssetsTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils/MetricEntityUtils, schema:entity/data, ui:components/Explore, ui:components/Explore/EntitySummaryPanel

## ui:components/Metric/MetricCustomPropertyValue
메트릭 상세에서 커스텀 속성 값을 보여주는 컴포넌트 MetricCustomPropertyValue.
- 파일 1개
- 이어진 모듈: ui-core:components/foundations

## ui:components/Metric/MetricDefinitionCard
메트릭 정의(표현식, 단위 등)를 카드로 보여주는 MetricDefinitionCard 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricDefinitionCard.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:utils/MetricEntityUtils, schema:entity/data

## ui:components/Metric/MetricDetails
Metric 엔티티 상세 페이지를 구성하는 MetricDetails 컴포넌트와 MetricDetailsProps 타입을 둔다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MetricDetails.interface.ts, MetricDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:hooks, schema:entity/data, ui-core:components/base/buttons

## ui:components/Metric/MetricExpression
Metric 상세에서 계산식(expression)을 표시하고 편집하는 MetricExpression 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricExpression.tsx); 새 이름: MetricExpressionProps
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:, ui-core:components/base/badges

## ui:components/Metric/MetricHierarchyCard
메트릭 계층 구조 카드. MetricHierarchyCard 가 계층을 그리고 useMetricHierarchyCard 훅이 계층 데이터를 조회하며 metricHierarchyQueryKey 를 쓴다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MetricHierarchyCard.tsx, useMetricHierarchyCard.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/data, ui:utils, ui:constants

## ui:components/Metric/MetricListHealth
메트릭 목록에서 각 메트릭의 건강 상태를 보여주는 MetricListHealth 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricListHealth.tsx); 이름은 그대로
- 이어진 모듈: schema:api/data, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:icons

## ui:components/Metric/MetricObservability
메트릭의 관측 가능성 상태를 알약 모양으로 표시하는 MetricHealthPill 컴포넌트.
- 파일 1개
- 이어진 모듈: schema:api/data, ui-core:components/base/badges, ui-core:components/base/skeleton, ui:components/Metric/MetricListHealth

## ui:components/Metric/MetricSemanticList
Metric 의 시맨틱 항목 목록을 렌더링하는 MetricSemanticList 컴포넌트와 MetricSemanticItem, MetricSemanticListProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MetricSemanticList.interface.ts, MetricSemanticList.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:components/base/buttons, ui:utils/MetricEntityUtils, ui-core:components/base/badges

## ui:components/Metric/MetricStatusPill
메트릭의 승인 상태(과도기와 이력 상태 포함)를 알약 모양으로 표시하는 MetricStatusPill 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricStatusPill.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/badges, schema:entity/data, ui:pages/MetricsPage/MetricListPage

## ui:components/Metric/MetricVersion
메트릭 버전 이력 화면. MetricVersion 이 변경 전후를 비교하고 getMetricVersionFieldDiff 와 getMetricVersionTags 가 필드별 차이를 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(MetricVersion.tsx, MetricVersion.utils.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:type, schema:entity/data, ui:components/common/TabsLabel

## ui:components/Metric/RelatedMetrics
Metric 의 연관 지표 목록을 보여 주는 RelatedMetrics 와 연관 지표를 선택하는 RelatedMetricsForm 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(RelatedMetrics.tsx, RelatedMetricsForm.tsx); 새 이름: RelatedMetricOption
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/buttons, schema:entity/data

## ui:pages/MetricsPage/MetricDetailsPage
메트릭 상세 페이지. MetricDetailsPage.tsx 가 메트릭의 정보와 탭을 불러와 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricDetailsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, ui:components/common/EmptyPlaceholder, ui:hooks

## ui:pages/MetricsPage/MetricListPage
메트릭 목록 페이지. MetricListPage.tsx 가 메트릭을 목록으로 보여주고 필터링한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MetricListPage.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:components/common/EmptyPlaceholder, ui:enums
