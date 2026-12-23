# openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries

테이블에 연결된 쿼리 목록 화면. TableQueries 가 쿼리를 조회·필터링하고 QueryCard 가 각 쿼리와 투표 정보를 보여준다.

## QueryCard.tsx
- 이 파일을 씀 (2): ui:components/Database/TableQueries/ TableQueries.tsx; ui:pages/QueryPage/ QueryPage.component.tsx
- 이 파일이 씀 (25): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Maximize01.tsx, Minimize01.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Database/SchemaEditor/ SchemaEditor.tsx; ui:components/Database/TableQueries/ TableQueries.interface.ts; ui:components/Database/TableQueries/QueryCardExtraOption/ QueryCardExtraOption.component.tsx; ui:components/Database/TableQueries/QueryUsedByOtherTable/ QueryUsedByOtherTable.component.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:constants/ Query.constant.ts, constants.ts; ui:enums/ codemirror.enum.ts, entity.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:utils/ QueryClassBase.ts, RouterUtils.ts; ui:utils/Query/ QueryUtils.ts; ui:utils/common/ layout.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TableQueries.interface.ts
- 이 파일을 씀 (4): ui:components/Database/TableQueries/ QueryCard.tsx, TableQueries.tsx; ui:components/Database/TableQueries/QueryUsedByOtherTable/ QueryUsedByOtherTable.component.tsx; ui:utils/Query/ QueryUtils.ts
- 이 파일이 씀 (4): ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ common.enum.ts; ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (2): schema:entity/data/ query.json; schema:type/ entityReference.json

## TableQueries.tsx
- 이 파일을 씀 (1): ui:utils/ TableTabsUtils.tsx
- 이 파일이 씀 (45): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Database01.tsx, Query.tsx, SortAscending.tsx, SortDescending.tsx; ui:components/Database/TableQueries/ QueryCard.tsx, TableQueries.interface.ts; ui:components/Database/TableQueries/TableQueryRightPanel/ TableQueryRightPanel.component.tsx; ui:components/Explore/ SortingDropDown.tsx; ui:components/PaginationComponent/ PaginationComponent.tsx; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:components/common/DateRangeFilter/ DateRangeFilter.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx, NoDataPlaceholder.tsx; ui:components/common/FilterSelectDropdown/ FilterSelectDropdown.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ResizablePanels/ ResizablePanels.tsx; ui:constants/ HelperTextUtil.ts, Query.constant.ts, char.constants.ts, constants.ts, docs.constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ common.enum.ts, entity.enum.ts, permissions.enum.ts, search.enum.ts; ui:hooks/ useFqn.ts; ui:hooks/paging/ usePaging.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ queryAPI.ts, searchAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/Query/ QueryUtils.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ query.json
