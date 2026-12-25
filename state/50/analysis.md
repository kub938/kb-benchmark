## 문제

테이블 상세 Queries 탭의 쿼리 카드에서 "Query used in"을 바꾼 뒤 취소해도 바꾼 선택이 버려지지 않는다. 다시 편집 모드로 들어가면 저장된 테이블 목록이 아니라 취소했던 선택이 보인다. 그 상태에서 SQL만 고쳐 저장하면 취소했던 선택이 함께 저장되어 테이블 연결이 사라진다.

## 문제 원인

취소 때 지워지지 않는 상태가 두 곳에 따로 있고, 두 상태가 서로 이어져 증상을 만든다.

1. `QueryCard` 의 `selectedTables` (`QueryCard.tsx:83`). 자식이 `onChange` 를 부를 때만 값이 들어간다(`QueryCard.tsx:298`). 취소 버튼은 `setIsEditMode(false)` 만 부르므로(`QueryCard.tsx:199`) `selectedTables` 는 남는다. 저장 때 `updateSqlQuery` 가 `selectedTables ?? query.queryUsedIn` 을 쓰고(`QueryCard.tsx:114`), `!isUndefined(selectedTables)` 면 저장 요청을 보낸다(`QueryCard.tsx:116`). 그래서 취소했던 선택이 5번 단계에서 저장된다.
2. `QueryUsedByOtherTable` 의 `selectedOptions` (`QueryUsedByOtherTable.component.tsx:135`). 이 컴포넌트는 편집 모드와 상관없이 항상 마운트되어 있고 `isEditMode` 로 표시만 바꾼다(`:171`). 그래서 취소해도 state 가 사라지지 않는다. `selectedOptions` 는 `initialOptions` 가 바뀔 때만 초기화되는데(`:137-139`), `initialOptions` 는 `query.queryUsedIn` 에만 의존한다(`:124-132`). 취소해도 `query` 는 그대로이므로 초기화가 일어나지 않는다. 다시 편집하면 취소했던 선택이 picker 에 보인다(4번 단계).

두 상태 모두 "편집 시작 또는 취소 때 저장값으로 되돌리는" 동작이 없다. 1번은 저장 내용에, 2번은 화면에 영향을 준다.

## 결과

사용자는 SQL만 고쳤는데 쿼리와 테이블의 연결(`queryUsedIn`)이 서버에 PATCH 로 저장되어 바뀐다. 취소가 효과가 없는 것처럼 보이고, 의도하지 않은 데이터 변경이 생긴다.

## 모듈 관계

- QueryCardExtraOption.component.tsx → QueryCard.tsx: `onEditClick(true)` 로 편집 모드를 켠다 (`setIsEditMode` 를 prop 으로 받음)
- TableQueries.tsx → QueryCard.tsx: `query`, `onQueryUpdate={handleQueryUpdate}` 를 내려준다
- QueryCard.tsx [이슈 지점] → QueryUsedByOtherTable.component.tsx: `isEditMode`, `query`, `onChange` 를 내려주고 `onChange` 로 `selectedTables` 를 받는다
- QueryUsedByOtherTable.component.tsx [이슈 지점] → DataAssetAsyncSelectList.tsx: `value={selectedOptions}`, `initialOptions`, `onChange` 로 제어형 picker 를 쓴다
- DataAssetAsyncSelectList.tsx → QueryUsedByOtherTable.component.tsx: 선택/해제 시 `onChange(next)` 호출. 내부 `selected` 는 `value` 가 바뀔 때 `value` 로 동기화된다
- QueryCard.tsx → TableQueries.tsx: `onQueryUpdate(updatedData, 'query')` 호출
- TableQueries.tsx → queryAPI.ts: `patchQueries(id, compare(selectedQuery, updatedQuery))` 로 JSON patch 를 보낸다
- queryAPI.ts → QueryResource.java: 쿼리 PATCH API (Java 쪽은 이번에 읽지 않음 (추정))

## 동작 흐름

1. 사용자가 카드 메뉴에서 편집을 누른다. `QueryCardExtraOption` 이 `onEditClick(true)` 를 불러 `isEditMode` 가 true 가 된다.
2. `QueryUsedByOtherTable` 이 `selectList` 를 보여주고, 값은 `selectedOptions` (처음엔 저장된 테이블 2개)이다.
3. 사용자가 테이블 하나를 뺀다. `DataAssetAsyncSelectList.handleItemCleared` → `onChange(next)` → `setSelectedOptions(next)` 와 `onChange(next.map(reference))` → 부모 `setSelectedTables([1개])`.
4. 사용자가 취소를 누른다. `setIsEditMode(false)` 만 실행된다. `selectedTables` 와 `selectedOptions` 는 그대로다. [증상 발생]
5. 사용자가 다시 편집한다. `query` 와 `initialOptions` 는 바뀌지 않았으므로 `useEffect` 가 돌지 않고, picker 에 1개짜리 `selectedOptions` 가 보인다. [증상 발생]
6. 사용자가 SQL만 고치고 저장한다. `updateSqlQuery` 가 `queryUsedIn: selectedTables ?? query.queryUsedIn` 으로 `selectedTables`(1개)를 쓴다. [증상 발생]
7. `onQueryUpdate` → `handleQueryUpdate` 가 `compare(selectedQuery, updatedQuery)` 로 patch 를 만들어 `patchQueries` 로 보낸다. `queryUsedIn` 의 변경도 patch 에 들어가 서버에서 연결이 하나 사라진다. [증상 발생]

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryCard.tsx

- 종류: 컴포넌트
- 역할: 쿼리 하나를 카드로 보여 주고 SQL 과 "Query used in" 을 편집, 저장한다.
- 입력: props `query`, `onQueryUpdate`, `permission`, `isExpanded` 등
- 동작: `isEditMode`, `sqlQuery`, `selectedTables` 를 state 로 가진다. 편집 시작은 `QueryCardExtraOption` 이 `setIsEditMode(true)` 로 하고, 취소는 `setIsEditMode(false)` 만 한다. 저장은 `updateSqlQuery`.
- 출력: `onQueryUpdate(updatedData, 'query')` 호출
- 이슈 관계: 고칠 곳. `selectedTables` 를 취소 때 지우는 곳이 없다. `sqlQuery.query` 도 취소 때 `query.query` 로 되돌리지 않는다(동일한 패턴. 이슈 범위 밖이며, 확인은 `QueryCard.tsx:79-82`, `:199` 로 가능).

```tsx
83  const [selectedTables, setSelectedTables] = useState<EntityReference[]>();
...
108  const updateSqlQuery = async () => {
109    setSqlQuery((pre) => ({ ...pre, isLoading: true }));
110
111    const updatedData = {
112      ...query,
113      query: query.query !== sqlQuery.query ? sqlQuery.query : query.query,
114      queryUsedIn: selectedTables ?? query.queryUsedIn,   // 취소한 선택이 여기로 들어감
115    };
116    if (query.query !== sqlQuery.query || !isUndefined(selectedTables)) {
117      await onQueryUpdate(updatedData, 'query');
118    }
...
199          onClick={() => setIsEditMode(false)}>   // 취소: selectedTables 를 지우지 않음
...
295                <QueryUsedByOtherTable
296                  isEditMode={isEditMode}
297                  query={query}
298                  onChange={(value) => setSelectedTables(value)}
299                />
```

### openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryUsedByOtherTable/QueryUsedByOtherTable.component.tsx

- 종류: 컴포넌트
- 역할: 읽기 모드에서는 연결된 테이블 링크를, 편집 모드에서는 테이블 선택 picker 를 보여 준다.
- 입력: `query`, `isEditMode`, `onChange`
- 동작: `initialOptions` 는 `query.queryUsedIn` 으로 만든 옵션이다. `selectedOptions` state 는 `initialOptions` 가 바뀔 때만 다시 맞춰진다. 컴포넌트는 항상 마운트되어 있어 `isEditMode` 가 false 가 돼도 state 가 유지된다.
- 출력: picker 변경마다 `onChange(references)`
- 이슈 관계: 고칠 곳. 편집 모드로 들어갈 때(또는 취소 때) `selectedOptions` 를 `initialOptions` 로 되돌리는 동작이 없다.

```tsx
124  const initialOptions = useMemo<DataAssetOption[]>(
125    () => (query.queryUsedIn ?? []).map((table) => ({ ... })),
131    [query.queryUsedIn]
132  );
135  const [selectedOptions, setSelectedOptions] = useState(initialOptions);
137  useEffect(() => {
138    setSelectedOptions(initialOptions);       // initialOptions 가 바뀔 때만 실행
139  }, [initialOptions]);
...
155        value={selectedOptions}
156        onChange={(options) => {
157          const next = Array.isArray(options) ? options : [];
158          setSelectedOptions(next);
159          onChange(next.map((option) => option.reference));
160        }}
171        {isEditMode ? selectList : tableNames}   // 항상 마운트, 표시만 전환
```

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList.tsx

- 종류: 컴포넌트(공용 비동기 선택 목록)
- 역할: 검색 인덱스에서 옵션을 불러와 고르게 한다.
- 입력: `value`, `initialOptions`, `onChange`, `multiple`
- 동작: 내부 `selected` 를 `value` 와 `initialOptions` 가 바뀔 때 `value` 로 맞춘다(`:84-95`). 선택, 해제 시 `onChange` 를 부른다(`:115-135`).
- 이슈 관계: 전제가 되는 곳. 제어형이라 `value` 만 올바르게 주면 되고 이 파일 자체는 고칠 필요가 없을 가능성이 높다. 다른 화면도 쓰므로 바꾸면 영향 범위가 넓다.

### openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/TableQueries.tsx

- 종류: 컴포넌트(목록 화면)
- 역할: 쿼리 목록을 조회하고 `QueryCard` 를 그린다. 저장 시 patch 를 서버로 보낸다.
- 동작: `handleQueryUpdate` 가 `compare(selectedQuery, updatedQuery)` 로 JSON patch 를 만들어 `patchQueries` 를 부르고, 응답으로 `selectedQuery` 와 `tableQueries` 를 갱신한다(`TableQueries.tsx:183-201`).
- 이슈 관계: 쓰는 쪽. 잘못된 `queryUsedIn` 이 그대로 patch 가 된다. 고칠 필요는 없다고 본다(추정). `selectedQuery` 가 `QueryCard` 의 `query` 와 다를 수 있는지는 확인하지 않았다.

### openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryCardExtraOption/QueryCardExtraOption.component.tsx

- 종류: 컴포넌트
- 역할: 카드 메뉴(편집, 삭제, 투표). 편집 항목이 `onAction: () => onEditClick(true)` 로 편집 모드를 켠다(`:107`).
- 이슈 관계: 편집 시작 시점의 진입점. 편집 시작 때 초기화하는 방식으로 고치면 이 흐름이 호출 지점이 된다. 자체 수정은 필요 없을 가능성이 높다.

### openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/TableQueries.interface.ts

- 종류: 타입
- 역할: `QueryCardProp`, `QueryUsedByOtherTableProps(query, isEditMode, onChange)` 를 정의한다(`:43-63`).
- 이슈 관계: `QueryUsedByOtherTable` 에 새 prop(예: 초기화 신호)을 추가하는 방식으로 고친다면 함께 바꿔야 한다.

## 추가로 확인할 점

- 코드를 실행해 재현하지는 않았다. 위 흐름은 코드 읽기로 따라간 결과다.
- `QueryUsedByOtherTable` 이 편집 모드가 아닐 때 정말 언마운트되지 않는지는 코드(`:171`, `QueryCard.tsx:295-299`)상 항상 렌더되는 것으로 확인했다.
- `QueryUsedByOtherTable.test.tsx`, `QueryCard.test.tsx` 에 취소 동작 테스트가 있는지는 읽지 않았다.
- 서버(`QueryResource`, `QueryRepository`)의 patch 처리는 읽지 않았다. 서버 쪽 문제는 아닌 것으로 보인다(추정).
- `AddQueryPage.component.tsx` 도 "Query used in" 라벨을 쓰지만 별도 폼이라 이 이슈와 직접 관련은 없는 것으로 보인다(추정).

## 참고 파일

- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryCard.tsx: `selectedTables` state, 취소 버튼, 저장 로직(`updateSqlQuery`)
- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryUsedByOtherTable/QueryUsedByOtherTable.component.tsx: `selectedOptions` state 와 picker
- openmetadata-ui/src/main/resources/ui/src/components/DataAssets/DataAssetAsyncSelectList/DataAssetAsyncSelectList.tsx: 제어형 비동기 선택 목록
- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/TableQueries.tsx: `handleQueryUpdate` 가 patch 를 서버로 보냄
- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/TableQueries.interface.ts: props 타입
- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryCardExtraOption/QueryCardExtraOption.component.tsx: 편집 모드 진입
- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryUsedByOtherTable/QueryUsedByOtherTable.test.tsx: 관련 테스트
- openmetadata-ui/src/main/resources/ui/src/components/Database/TableQueries/QueryCard.test.tsx: 관련 테스트
