# openmetadata-ui/src/main/resources/ui/src/utils/queryBuilder

쿼리 빌더 유틸리티. 설정(buildQueryBuilderConfig), 트리 로딩, Elasticsearch 와 JSONLogic 변환(toElasticSearchQuery), 건수 조회, 탐색 URL 생성(getQueryBuilderExploreUrl)을 다룬다.

## config.ts
- 이 파일을 씀 (2): ui:components/common/QueryBuilder/ QueryBuilder.tsx, QueryBuilder.types.ts
- 이 파일이 씀 (7): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:utils/ AdvancedSearchClassBase.ts, JSONLogicSearchClassBase.ts; ui:utils/queryBuilder/ tree.ts, types.ts

## count.ts
- 이 파일을 씀 (1): ui:components/common/QueryBuilder/ QueryBuilder.tsx
- 이 파일이 씀 (5): ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/ queryFilter.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ QueryBuilderPureUtils.ts

## formatters.ts
- 이 파일을 씀 (1): ui:components/common/QueryBuilder/ QueryBuilder.tsx
- 이 파일이 씀 (3): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:interface/ queryFilter.interface.ts; ui:utils/queryBuilder/ jsonLogicNegation.ts

## jsonLogicNegation.ts
- 이 파일을 씀 (2): ui:utils/queryBuilder/ formatters.ts, tree.ts
- 이 파일이 씀 (1): ui:utils/ QueryBuilderPureUtils.ts

## tree.ts
- 이 파일을 씀 (3): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.component.tsx; ui:components/common/QueryBuilder/ QueryBuilder.tsx; ui:utils/queryBuilder/ config.ts
- 이 파일이 씀 (7): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:enums/ AdvancedSearch.enum.ts; ui:interface/ queryFilter.interface.ts; ui:utils/ QueryBuilderPureUtils.ts, StringUtils.ts; ui:utils/queryBuilder/ jsonLogicNegation.ts, types.ts

## types.ts
- 이 파일을 씀 (15): ui:components/common/Form/JSONSchema/JsonSchemaWidgets/QueryBuilderWidget/ QueryBuilderWidget.tsx; ui:components/common/QueryBuilder/ QueryBuilder.tsx, QueryBuilder.types.ts; ui:components/common/QueryBuilder/QueryBuilderCanvas/ QueryBuilderCanvas.types.ts, QueryBuilderCanvas.utils.ts, QueryBuilderGroupCard.tsx; ui:utils/ AdvancedSearchClassBase.ts, AdvancedSearchUtils.tsx, JSONLogicSearchClassBase.ts, QueryBuilderPureUtils.ts; ui:utils/queryBuilder/ config.ts, tree.ts; ui:utils/queryBuilderWidgets/ OMFieldSelect.tsx, OMMultiSelectWidget.tsx, OMSelectWidget.tsx

## url.ts
- 이 파일을 씀 (2): ui:components/common/QueryBuilder/ QueryBuilder.tsx; ui:utils/ PersonaAIContextUtils.ts
- 이 파일이 씀 (3): ui:interface/ queryFilter.interface.ts; ui:utils/ QueryBuilderPureUtils.ts, RouterUtils.ts
