# openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets

데이터 자산 상세 페이지 공통 우측 위젯. CommonWidgets 디스패처, 위젯 레지스트리, resolveWidgetKey, 태그·설명 갱신 훅(useTagsUpdateHandler)이 있다.

## CommonWidgets.hooks.tsx
- 설명: 공통 위젯 훅. useTagsUpdateHandler 의 onTagsChange 가 선택 태그를 createTagObject 로 바꿔 onUpdate({...data, tags: [tier, ...tags]}) 로 저장하고, 용어집 용어이며 전파 설정이 켜져 있으면 확인 모달을 거친다. useTierSplit 은 티어와 일반 태그를 나눈다. TagsWidget, GlossaryWidget 이 쓰고 GenericContext 의 onUpdate 를 부른다.
- 이 파일을 씀 (3): ui:components/DataAssets/CommonWidgets/widgets/ DescriptionWidget.tsx, GlossaryWidget.tsx, TagsWidget.tsx
- 이 파일이 씀 (12): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts; ui:components/Glossary/GlossaryUpdateConfirmationModal/ GlossaryUpdateConfirmationModal.tsx; ui:constants/ Feeds.constants.ts; ui:enums/ entity.enum.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ EntityVersionUtils.interface.ts, EntityVersionUtilsPure.ts, TablePureUtils.ts, TagsPureUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:settings/ settings.json; schema:type/ tagLabel.json

## CommonWidgets.registry.ts
- 이 파일을 씀 (1): ui:components/DataAssets/CommonWidgets/ CommonWidgets.tsx
- 이 파일이 씀 (15): ui:components/DataAssets/CommonWidgets/ CommonWidgets.types.ts, CommonWidgets.utils.ts; ui:components/DataAssets/CommonWidgets/widgets/ CertificationWidget.tsx, CustomPropertiesWidget.tsx, DataProductsWidget.tsx, DescriptionWidget.tsx, DomainWidget.tsx, ExpertsWidget.tsx, GlossaryWidget.tsx, LeftPanelWidget.tsx, OwnerWidget.tsx, ReviewerWidget.tsx, TagsWidget.tsx, TierWidget.tsx; ui:enums/ CustomizeDetailPage.enum.ts

## CommonWidgets.tsx
- 이 파일을 씀 (25): ui:components/integration/ConnectionServiceDetailsPage/ DataAssetsTab.tsx; ui:utils/ ChartDetailsUtils.tsx, ContainerDetailUtils.tsx, DashboardDataModelUtils.tsx, DashboardDetailsUtils.tsx, DataProductUtils.tsx, DatabaseSchemaTabsUtils.tsx, DirectoryDetailsUtils.tsx, DomainUtils.tsx, FileDetailsUtils.tsx, GlossaryUtils.tsx, LazyTagComponents.tsx, MlModelDetailsUtils.tsx, PipelineDetailsUtils.tsx, SearchIndexUtils.tsx, SpreadsheetDetailsUtils.tsx, StoredProceduresUtils.tsx, TableTabsUtils.tsx, TopicDetailsUtils.tsx, WorksheetDetailsUtils.tsx; ui:utils/APICollection/ APICollectionUtils.tsx; ui:utils/APIEndpoints/ APIEndpointUtils.tsx; ui:utils/Database/ DatabaseTabsUtils.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx; ui:utils/MetricEntityUtils/ MetricUtils.tsx
- 이 파일이 씀 (5): ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts, CommonWidgets.utils.ts; ui:enums/ entity.enum.ts; ui:interface/ customization.interface.ts; ui:utils/CommonWidget/ CommonWidgetClassBase.ts

## CommonWidgets.types.ts
- 이 파일을 씀 (14): ui:components/DataAssets/CommonWidgets/ CommonWidgets.hooks.tsx, CommonWidgets.registry.ts; ui:components/DataAssets/CommonWidgets/widgets/ CertificationWidget.tsx, CustomPropertiesWidget.tsx, DataProductsWidget.tsx, DescriptionWidget.tsx, DomainWidget.tsx, ExpertsWidget.tsx, GlossaryWidget.tsx, LeftPanelWidget.tsx, OwnerWidget.tsx, ReviewerWidget.tsx, TagsWidget.tsx, TierWidget.tsx
- 이 파일이 씀 (2): ui:enums/ entity.enum.ts; ui:interface/ customization.interface.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/data/ table.json

## CommonWidgets.utils.ts
- 이 파일을 씀 (5): ui:components/Customization/CustomizeTabWidget/ CustomizeTabWidget.tsx; ui:components/Customization/GenericWidget/ GenericWidget.tsx; ui:components/DataAssets/CommonWidgets/ CommonWidgets.registry.ts, CommonWidgets.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx
- 이 파일이 씀 (1): ui:enums/ CustomizeDetailPage.enum.ts
