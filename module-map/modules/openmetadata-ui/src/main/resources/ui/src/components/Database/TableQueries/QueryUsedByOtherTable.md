# openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryUsedByOtherTable

쿼리가 함께 사용하는 다른 테이블 목록을 보여주는 컴포넌트. QueryUsedByOtherTable 이 연관 테이블을 표시한다.

## QueryUsedByOtherTable.component.tsx
- 설명: 읽기 모드에서는 연결된 테이블 링크를, 편집 모드에서는 DataAssetAsyncSelectList picker 를 보여 준다. 항상 마운트되고 isEditMode 로 표시만 바꾸며, selectedOptions state 는 query.queryUsedIn 에서 만든 initialOptions 가 바뀔 때만 초기화된다. picker 변경마다 onChange 로 QueryCard 에 EntityReference 목록을 올린다.
- 이 파일을 씀 (1): ui:components/Database/TableQueries/ QueryCard.tsx
- 이 파일이 씀 (12): ui-core:components/application/popover/ popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.interface.ts, DataAssetAsyncSelectList.tsx; ui:components/Database/TableQueries/ TableQueries.interface.ts; ui:constants/ Query.constant.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts
