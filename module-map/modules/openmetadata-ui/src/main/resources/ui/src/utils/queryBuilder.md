# openmetadata-ui/src/main/resources/ui/src/utils/queryBuilder

쿼리 빌더 유틸. 설정 생성, ElasticSearch·JsonLogic 변환, 태그·티어 변수 재작성, 트리 정리와 로드, 탐색 화면 URL 파라미터, 조건 결과 건수 조회를 맡는다.

## config.ts
- 이 파일을 씀 (2): ui:components/common/QueryBuilder/ QueryBuilder.tsx, QueryBuilder.types.ts
- 이 파일이 씀 (7): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:utils/ AdvancedSearchClassBase.ts, JSONLogicSearchClassBase.ts; ui:utils/queryBuilder/ tree.ts, types.ts

## count.ts
- 이 파일을 씀 (1): ui:components/common/QueryBuilder/ QueryBuilder.tsx
- 이 파일이 씀 (5): ui:enums/ entity.enum.ts, search.enum.ts; ui:interface/ queryFilter.interface.ts; ui:rest/ searchAPI.ts; ui:utils/ QueryBuilderPureUtils.ts

## formatters.ts
- 이 파일을 씀 (1): ui:components/common/QueryBuilder/ QueryBuilder.tsx
- 이 파일이 씀 (5): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:interface/ queryFilter.interface.ts; ui:utils/queryBuilder/ jsonLogicColumnTags.ts, jsonLogicNegation.ts, jsonLogicTierVar.ts

## hasParent.ts
- 이 파일을 씀 (2): ui:utils/ JSONLogicSearchClassBase.ts; ui:utils/DataContract/ DataContractSemanticRuleUtils.ts

## jsonLogicColumnTags.ts
- 이 파일을 씀 (2): ui:utils/queryBuilder/ formatters.ts, tree.ts
- 이 파일이 씀 (2): ui:utils/queryBuilder/ jsonLogicNegation.ts, jsonLogicTierVar.ts

## jsonLogicNegation.ts
- 이 파일을 씀 (3): ui:utils/queryBuilder/ formatters.ts, jsonLogicColumnTags.ts, tree.ts
- 이 파일이 씀 (1): ui:utils/ QueryBuilderPureUtils.ts

## jsonLogicTierVar.ts
- 이 파일을 씀 (3): ui:utils/queryBuilder/ formatters.ts, jsonLogicColumnTags.ts, tree.ts

## tree.ts
- 이 파일을 씀 (4): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.component.tsx; ui:components/MyData/Widgets/CuratedAssetsWidget/AdvancedAssetsFilterField/ AdvancedAssetsFilterField.component.tsx; ui:components/common/QueryBuilder/ QueryBuilder.tsx; ui:utils/queryBuilder/ config.ts
- 이 파일이 씀 (9): ui:components/Explore/AdvanceSearchProvider/ AdvanceSearchProvider.interface.ts; ui:enums/ AdvancedSearch.enum.ts; ui:interface/ queryFilter.interface.ts; ui:utils/ QueryBuilderPureUtils.ts, StringUtils.ts; ui:utils/queryBuilder/ jsonLogicColumnTags.ts, jsonLogicNegation.ts, jsonLogicTierVar.ts, types.ts

## types.ts
- 이 파일을 씀 (17): ui:components/common/Form/JSONSchema/JsonSchemaWidgets/QueryBuilderWidget/ QueryBuilderWidget.tsx; ui:components/common/QueryBuilder/ QueryBuilder.tsx, QueryBuilder.types.ts; ui:components/common/QueryBuilder/QueryBuilderCanvas/ QueryBuilderCanvas.types.ts, QueryBuilderCanvas.utils.ts, QueryBuilderGroupCard.tsx, QueryBuilderRuleRow.tsx; ui:components/discovery/explore/CustomPropertyQuickFilter/ CustomPropertyQuickFilter.tsx; ui:utils/ AdvancedSearchClassBase.ts, AdvancedSearchUtils.tsx, JSONLogicSearchClassBase.ts, QueryBuilderPureUtils.ts; ui:utils/queryBuilder/ config.ts, tree.ts; ui:utils/queryBuilderWidgets/ OMFieldSelect.tsx, OMMultiSelectWidget.tsx, OMSelectWidget.tsx

## url.ts
- 이 파일을 씀 (3): ui:components/common/QueryBuilder/ QueryBuilder.tsx; ui:utils/ CuratedAssetsPureUtils.ts, PersonaAIContextUtils.ts
- 이 파일이 씀 (2): ui:interface/ queryFilter.interface.ts; ui:utils/ RouterUtils.ts
