# 영역: ui-core-charts

코어 패키지의 차트 컴포넌트와 차트 설정 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui-core:charts
ECharts 기반 차트 컴포넌트. LineChart, AreaChart, BarChart, PieChart, ComposedChart, GeoMapChart와 테마, 팔레트, 툴팁, 포인트 탐색 훅을 제공한다.
- 파일 21개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(cartesian-chart-base.tsx, echart.tsx, theme.ts, types.ts); 이름은 그대로
- 이어진 모듈: ui-core:charts/options, ui:components/Visualisations/Chart, ui:components/DataInsight, ui:components/DataContract/ContractExecutionChart

## ui-core:charts/options
차트 ECharts 옵션 빌더. buildCartesianOption(라인·영역·막대·복합), buildPieOption, buildGeoMapOption과 축·범례·줌 공통 설정 및 옵션 병합 mergeOption을 둔다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(cartesian.ts, common.ts); 이름은 그대로
- 이어진 모듈: ui-core:charts, ui:components/DataInsight, ui:components/Database/Profiler/TestSummary
