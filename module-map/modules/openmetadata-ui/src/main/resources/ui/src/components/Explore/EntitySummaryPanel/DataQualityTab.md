# openmetadata-ui/src/main/resources/ui/src/components/Explore/EntitySummaryPanel/DataQualityTab

엔티티 요약 패널의 데이터 품질 탭. 테스트 케이스 상태와 인시던트 개수를 필터링해 카드로 보여주는 DataQualityTab.

## DataQualityTab.interface.ts
- 이 파일을 씀 (1): ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.tsx
- 쓰는 스키마 (2): schema:tests/ testCase.json, testCaseResolutionStatus.json

## DataQualityTab.tsx
- 설명: 엔티티 요약 패널과 컬럼 상세 패널의 Data Quality 탭. fetchTestCases 가 generateEntityLink(entityFQN) 로 링크를 만들어 getListTestCaseBySearch 를 부르고, fetchIncidents 는 isColumnDetailPanel 이면 getTableFQNFromColumnFQN 으로 테이블 FQN 을 따로 만든다. ColumnDetailPanel 과 EntitySummaryPanel 이 렌더한다.
- 이 파일을 씀 (2): ui:components/Database/ColumnDetailPanel/ ColumnDetailPanel.component.tsx; ui:components/Explore/EntitySummaryPanel/ EntitySummaryPanel.component.tsx
- 이 파일이 씀 (26): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataQuality/IncidentManager/Severity/ Severity.component.tsx; ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.interface.ts; ui:components/common/DataQualitySection/ DataQualitySection.tsx; ui:components/common/EmptyPlaceholder/ PanelEmptyPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:components/common/StatusBadge/ StatusBadge.interface.ts, StatusBadgeV2.component.tsx; ui:constants/ profiler.constant.ts; ui:enums/ TestSuite.enum.ts, common.enum.ts; ui:rest/ incidentManagerAPI.ts, testAPI.ts; ui:utils/ EntityPureUtils.ts, FqnUtils.ts, ObservabilityRouterClassBase.ts, TablePureUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:tests/ testCase.json, testCaseResolutionStatus.json; schema:type/ include.json
