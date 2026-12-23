# openmetadata-ui/src/main/resources/ui/src/components/Metric/MetricVersion

메트릭 버전 이력 화면. MetricVersion 이 변경 전후를 비교하고 getMetricVersionFieldDiff 와 getMetricVersionTags 가 필드별 차이를 만든다.

## MetricVersion.interface.ts
- 이 파일을 씀 (1): ui:components/Metric/MetricVersion/ MetricVersion.tsx
- 이 파일이 씀 (2): ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (3): schema:entity/data/ metric.json; schema:type/ entityHistory.json, tagLabel.json

## MetricVersion.tsx
- 이 파일을 씀 (1): ui:utils/ EntityVersionClassBase.ts
- 이 파일이 씀 (21): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssets/DataAssetsVersionHeader/ DataAssetsVersionHeader.tsx; ui:components/DataProducts/DataProductsContainer/ DataProductsContainer.component.tsx; ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeLine.tsx; ui:components/Metric/MetricDefinitionCard/ MetricDefinitionCard.tsx; ui:components/Metric/MetricVersion/ MetricVersion.interface.ts; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx, TabsLabel.interface.ts; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityVersionUtilsPure.ts, PermissionDerivation.ts, RouterUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ metric.json; schema:type/ tagLabel.json

## MetricVersion.utils.ts
- 이 파일이 씀 (4): ui:utils/ EntityDiffPureUtils.ts, EntityDiffUtils.tsx, EntityNameUtils.ts; ui:utils/MetricEntityUtils/ MetricDisplayUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ metric.json; schema:type/ entityReference.json, tagLabel.json
