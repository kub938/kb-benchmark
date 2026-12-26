# openmetadata-ui/src/main/resources/ui/src/components/DataQuality/ChartWidgets/TestCaseStatusAreaChartWidget

테스트 케이스 상태 변화를 시간별 영역 차트로 보여주는 TestCaseStatusAreaChartWidget. 데이터 품질 대시보드에서 쓰인다.

## TestCaseStatusAreaChartWidget.component.tsx
- 설명: 한 테스트 상태의 일별 건수를 영역 차트와 최신 값으로 보여 준다. useQuery 로 fetchTestCaseStatusMetricsByDays 를 불러 응답을 timestamp 와 count 로 바꾸고 정렬한다. 결과가 비면 최신 값이 0이다. DqDashboardSectionContent 가 상태별로 렌더한다.
- 이 파일을 씀 (1): ui:components/DataQuality/DataQualityDashboard/ DqDashboardSectionContent.component.tsx
- 이 파일이 씀 (9): ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx, Check.tsx; ui:components/DataQuality/ DataQuality.interface.ts; ui:components/DataQuality/ChartWidgets/ ChartWidgets.constants.ts; ui:components/Visualisations/Chart/ CustomAreaChart.component.tsx; ui:rest/ dataQualityDashboardAPI.ts
- 쓰는 스키마 (1): schema:entity/feed/ testCaseResult.json
