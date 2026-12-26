## 문제

테이블의 컬럼 상세 패널을 열거나 그 안의 Data Quality 탭으로 옮기면, 테스트 케이스 조회 요청의 `entityLink` 가 `<#E::table::svc.db.schema.table.column>` 형태로 나간다. 기대 형식은 `<#E::table::svc.db.schema.table::columns::column>` 이다. 관리자가 아닌 사용자는 서버에서 `table instance for ... not found` 404 를 받아 오류 토스트가 여러 번 뜨고, 관리자는 오류 없이 빈 목록을 본다.

## 문제 원인

원인은 UI 에서 컬럼 FQN 을 그대로 테이블 링크 생성 함수에 넘기는 것이다. 서로 독립인 호출 두 곳이 같은 실수를 한다.

1. `generateEntityLink(fqn, includeColumn = false)` 는 `includeColumn` 이 `false` 이면 `EntityLink.getTableEntityLink(fqn)` 만 호출해 `<#E::table::{fqn}>` 을 만든다 (`openmetadata-ui/src/main/resources/ui/src/utils/TablePureUtils.ts:139-148`). 컬럼 FQN 을 넣어도 `::columns::` 로 나누지 않는다. `includeColumn = true` 일 때만 `getTableFQNFromColumnFQN` 으로 테이블 FQN 을, `getPartialNameFromTableFQN(fqn, [FqnPart.NestedColumn])` 으로 컬럼 이름을 떼어 `::columns::` 형식으로 만든다.
2. `ColumnDetailPanel.component.tsx:270` 의 `fetchTestCases` 가 `generateEntityLink(column.fullyQualifiedName)` 를 `includeColumn` 없이 호출한다. 이 링크로 `listTestCases` 를 보낸다 (`ColumnDetailPanel.component.tsx:272-277`). Overview 탭의 테스트 상태 개수용 요청이다.
3. 패널 안의 Data Quality 탭은 `Explore/EntitySummaryPanel/DataQualityTab/DataQualityTab.tsx` 를 `isColumnDetailPanel` 과 컬럼 FQN(`entityFQN`)으로 렌더한다 (`ColumnDetailPanel.component.tsx:992-996`). 이 컴포넌트의 `fetchTestCases` 도 `generateEntityLink(entityFQN)` 를 `includeColumn` 없이 부른다 (`DataQualityTab.tsx:337`). 같은 컴포넌트가 `fetchIncidents` 에서는 `isColumnDetailPanel` 이면 `getTableFQNFromColumnFQN` 으로 테이블 FQN 을 따로 만든다 (`DataQualityTab.tsx:416-418`). 컬럼 여부를 알면서 `fetchTestCases` 에만 반영하지 않았다.
4. 서버는 `entityLink` 를 파싱해 `getFullyQualifiedFieldValue()` 를 필터로 쓰고, 같은 링크로 `TABLE` 의 `VIEW_TESTS` 권한을 확인하는 `TestCaseResourceContext` 를 만든다 (`TestCaseResource.java:326-331`, `1833-1844`). 컬럼 FQN 이 테이블 이름 자리에 들어가면 그 테이블을 찾지 못한다. 관리자와 비관리자의 결과가 다른 이유는 서버의 권한 확인 경로 차이로 보이지만 `table instance ... not found` 를 던지는 정확한 위치는 읽지 않았다 (추정).

`generateEntityLink` 가 컬럼 케이스를 지원하는 코드는 이미 있다. 테스트 케이스 생성 폼 `transformTestCaseFormData.ts:159-162` 가 `isColumnLevel` 을 두 번째 인자로 넘기고 있다. 문제 두 곳만 그 인자를 빠뜨렸다.

## 결과

컬럼 상세 패널을 열 때마다(테이블 엔티티일 때) 컬럼용 테스트 케이스 조회가 404 로 실패하고 `showErrorToast` 로 오류 알림이 뜬다. Data Quality 탭 조회도 같은 이유로 실패해 알림이 더해져 여러 개가 보인다. 실패하면 상태 개수는 0 으로 채워지므로 컬럼에 걸린 테스트 결과가 화면에 표시되지 않는다. 관리자에게는 오류 없이 빈 목록으로 보인다.

## 모듈 관계

- TableDetailsPageV1 → ColumnDetailPanel: 컬럼을 선택하면 컬럼 상세 패널을 렌더 (추정, 이 파일은 읽지 않음)
- ColumnDetailPanel → TablePureUtils.generateEntityLink: 컬럼 FQN 으로 `entityLink` 를 만듦 [이슈 지점]
- ColumnDetailPanel → testAPI.listTestCases: `GET /dataQuality/testCases` (`testCaseUrl`) 로 요청, 파라미터에 `entityLink` 포함
- ColumnDetailPanel → Explore/EntitySummaryPanel/DataQualityTab: `isColumnDetailPanel` 과 컬럼 `entityFQN` 을 넘겨 렌더
- Explore/EntitySummaryPanel/DataQualityTab → TablePureUtils.generateEntityLink: 컬럼 FQN 으로 `entityLink` 를 만듦 [이슈 지점]
- Explore/EntitySummaryPanel/DataQualityTab → testAPI.getListTestCaseBySearch: `GET {testCaseUrl}/search/list` 요청
- TablePureUtils.generateEntityLink → EntityLink.getTableEntityLink: 링크 문자열 조립 (`::columns::` 포함 여부는 `columnName` 인자 유무로 결정)
- TablePureUtils.generateEntityLink → FqnUtils.getTableFQNFromColumnFQN / getPartialNameFromTableFQN: `includeColumn` 일 때 테이블 FQN 과 컬럼 이름을 분리
- testAPI → TestCaseResource (서버): `entityLink` 쿼리 파라미터로 `GET /v1/dataQuality/testCases`, `/search/list` 를 연결 (경로 상수 `testCaseUrl` 는 이 분석에서 값을 확인하지 않음)
- transformTestCaseFormData → TablePureUtils.generateEntityLink: 컬럼 레벨은 `includeColumn=true` 로 호출 (올바른 사용 예)
- 그 외 table 링크만 필요한 호출: TableProfilerProvider, TableDetailsPageV1, DataAssetSummaryPanelV1, ContractQualityFormTab, DataQualityPureUtils (모두 테이블 FQN 을 넘김)

## 동작 흐름

1. 비관리자가 테이블 상세에서 컬럼 하나를 눌러 `ColumnDetailPanel` 을 연다 (`isOpen = true`, `entityType = TABLE`).
2. `canViewTests` 가 참이면 effect 가 `fetchTestCases` 를 호출한다 (`ColumnDetailPanel.component.tsx:612-616`).
3. `fetchTestCases` 가 `generateEntityLink(column.fullyQualifiedName)` 로 `<#E::table::svc.db.schema.table.column>` 을 만든다 (`:270`). [증상 발생: 잘못된 링크]
4. `listTestCases({ entityLink, includeAllTests, limit: 100, fields })` 가 서버로 나간다. 서버가 이 링크로 table 을 찾지 못해 404 를 돌려준다. [증상 발생: 404]
5. `catch` 에서 `showErrorToast` 가 오류 알림을 띄우고 상태 개수를 0 으로 채운다 (`:281-283`).
6. 사용자가 Data Quality 탭으로 옮기면 `DataQualityTab` 이 `isColumnDetailPanel` 과 컬럼 FQN 으로 마운트된다.
7. effect 가 `fetchTestCases(searchText)` 를 호출한다 (`DataQualityTab.tsx:504-511`). `generateEntityLink(entityFQN)` 가 같은 잘못된 링크를 만든다 (`:337`). [증상 발생: 잘못된 링크]
8. `getListTestCaseBySearch` 가 `/search/list` 로 요청하고 다시 404 가 난다. `catch` 에서 `showErrorToast` 가 또 뜬다 (`:383-385`). [증상 발생: 404 알림 추가]
9. Overview 와 Data Quality 를 오갈 때마다 두 요청이 반복돼 오류 알림이 여러 개 쌓인다.

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/utils/TablePureUtils.ts
- 종류: 유틸 함수
- 역할: FQN 으로 테이블 또는 테이블 컬럼용 `entityLink` 문자열을 만든다.
- 입력: `fqn`, `includeColumn = false`
- 동작: `includeColumn` 이 참이면 FQN 을 테이블 FQN 과 컬럼 이름으로 나눠 `EntityLink.getTableEntityLink(tableFqn, columnName)` 호출. 거짓이면 FQN 전체를 테이블 FQN 으로 취급.
- 출력: `<#E::table::{tableFqn}>` 또는 `<#E::table::{tableFqn}::columns::{column}>`
- 이슈 관계: 함수 자체는 컬럼을 지원한다. 호출하는 쪽이 `includeColumn` 을 안 넘기는 것이 원인이라서 이 함수는 고치지 않아도 된다. 다만 컬럼 이름 부분이 따옴표를 유지하는지는 확인이 필요하다 (아래 "추가로 확인할 점").

```ts
139 export const generateEntityLink = (fqn: string, includeColumn = false) => {
140   if (includeColumn) {
141     const tableFqn = getTableFQNFromColumnFQN(fqn);
142     const columnName = getPartialNameFromTableFQN(fqn, [FqnPart.NestedColumn]);
143
144     return EntityLink.getTableEntityLink(tableFqn, columnName);
145   }
146
147   return EntityLink.getTableEntityLink(fqn);
148 };
```

### openmetadata-ui/src/main/resources/ui/src/components/Database/ColumnDetailPanel/ColumnDetailPanel.component.tsx
- 종류: 컴포넌트
- 역할: 테이블, 데이터 모델 등의 컬럼 상세를 우측 패널로 보여준다. 설명, 태그, 커스텀 속성, 테스트 상태 개수, Data Quality 탭 등을 담당한다.
- 입력: `column`, `tableFqn`, `entityType`, `isOpen`, `allColumns`, `permissions`
- 동작: `fetchTestCases` 가 컬럼 FQN 으로 링크를 만들어 `listTestCases` 를 호출하고 `calculateTestCaseStatusCounts` 로 개수를 세어 상태에 저장한다. `entityType === TABLE` 이고 `canViewTests` 일 때만 호출한다.
- 출력: 테스트 상태 개수(Overview), Data Quality 탭 렌더
- 이슈 관계: **고칠 곳 1.** 호출을 `generateEntityLink(column.fullyQualifiedName, true)` 로 바꿔야 한다.

```tsx
268     try {
269       setIsTestCaseLoading(true);
270       const entityLink = generateEntityLink(column.fullyQualifiedName);   // includeColumn 누락
271
272       const response = await listTestCases({
273         entityLink,
274         includeAllTests: true,
```

### openmetadata-ui/src/main/resources/ui/src/components/Explore/EntitySummaryPanel/DataQualityTab/DataQualityTab.tsx
- 종류: 컴포넌트
- 역할: 엔티티 요약 패널과 컬럼 상세 패널에서 테스트 케이스 목록, 상태 필터, 인시던트 목록을 보여준다.
- 입력: `entityFQN`, `isColumnDetailPanel`, `hasViewTests`
- 동작: 테이블이면 테이블 FQN, 컬럼 패널이면 컬럼 FQN 이 `entityFQN` 으로 들어온다. `fetchTestCases` 가 링크를 만들어 `getListTestCaseBySearch` 로 조회한다. `fetchIncidents` 는 `isColumnDetailPanel` 일 때 `getTableFQNFromColumnFQN` 으로 테이블 FQN 을 따로 만들고 테스트 케이스 FQN 으로 거른다.
- 출력: 상태 개수, 테스트 케이스 카드 목록, 인시던트 목록
- 이슈 관계: **고칠 곳 2.** `generateEntityLink(entityFQN, isColumnDetailPanel)` 로 바꿔야 한다. 일반 테이블 요약 패널에서는 `isColumnDetailPanel` 이 `false` 라서 기존 동작이 유지된다.

```tsx
335     try {
336       setIsLoading(true);
337       const entityLink = generateEntityLink(entityFQN);   // includeColumn 누락
338
339       const response = await getListTestCaseBySearch({
340         entityLink,
341         q: searchQuery || undefined,
```

### openmetadata-ui/src/main/resources/ui/src/utils/EntityLink.ts
- 종류: 유틸 클래스
- 역할: `<#E::type::fqn::field::name>` 형식의 entityLink 를 만들고 분해한다.
- 동작: `getTableEntityLink(tableFqn, columnName?)` 는 `columnName` 이 있으면 `::columns::{columnName}` 을 붙이고 없으면 테이블 링크만 만든다 (`EntityLink.ts:148-154`).
- 이슈 관계: 전제가 되는 곳. 수정 필요 없음.

### openmetadata-ui/src/main/resources/ui/src/utils/FqnUtils.ts
- 종류: 유틸 함수
- 역할: FQN 을 부분으로 나눠 테이블 FQN, 컬럼 이름 등을 추출한다.
- 동작: `getPartialNameFromTableFQN` 에 `FqnPart.NestedColumn` 을 주면 앞 4개(service, database, schema, table)를 빼고 나머지를 `.` 로 이어 반환한다 (`FqnUtils.ts:56-61`). `getTableFQNFromColumnFQN` 은 앞 4개를 `.` 로 잇는다 (`FqnUtils.ts:129-135`).
- 이슈 관계: `includeColumn = true` 일 때 `generateEntityLink` 가 쓰는 의존 모듈. 수정 필요 없음 (추정, 따옴표 처리는 아래 참조).

### openmetadata-ui/src/main/resources/ui/src/rest/testAPI.ts
- 종류: REST 클라이언트
- 역할: 테스트 케이스 목록 API 호출.
- 동작: `listTestCases` 는 `testCaseUrl` 에 `GET`, `getListTestCaseBySearch` 는 `${testCaseUrl}/search/list` 에 `GET` 하고 `params` 를 그대로 넘긴다 (`testAPI.ts:182-204`, `570-579`).
- 이슈 관계: 잘못된 `entityLink` 를 그대로 전달하는 통로. 수정 필요 없음.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestCaseResource.java
- 종류: 서버 REST 리소스
- 역할: 테스트 케이스 목록 API 와 권한 확인.
- 동작: `entityLink` 가 있으면 `getResourceContext` 가 링크를 파싱해 `entityFQN` 필터를 걸고 `TestCaseResourceContext` 를 만들며, 이를 `TABLE`/`VIEW_TESTS` 권한 확인에 쓴다 (`TestCaseResource.java:326-331`, `1833-1844`).
- 이슈 관계: 잘못된 링크가 404 로 바뀌는 위치. 서버는 올바른 형식 `<#E::table::fqn::columns::col>` 을 이미 받아 처리하므로 고칠 필요는 없다고 본다 (추정).

## 추가로 확인할 점

- 서버에서 `table instance for ... not found` 를 던지는 정확한 코드 위치(`TestCaseResourceContext` 의 엔티티 조회 경로)와, 관리자가 오류 없이 빈 목록을 받는 이유는 읽지 않았다.
- 점이 들어간 컬럼 이름이나 중첩 컬럼은 `getPartialNameFromTableFQN(fqn, [FqnPart.NestedColumn])` 이 따옴표 처리를 하는지, 결과 링크가 서버 파싱과 맞는지 확인하지 않았다. `EntityLink.getTableColumnNameFromColumnFqn` 은 점이 든 이름에 따옴표를 씌우는 별도 로직을 가진다 (`EntityLink.ts:119-131`).
- 기존 테스트가 `generateEntityLink` 를 `(fqn) => fqn` 으로 mock 해서 (`ColumnDetailPanel.test.tsx:367`) 두 번째 인자를 검증하지 않는다. 수정 시 호출 인자를 확인하는 테스트가 필요하다.
- `ColumnDetailPanel` 이 `EntityType.TABLE` 외 엔티티(예: 대시보드 데이터 모델)에서 `DataQualityTab` 을 쓸 때의 동작은 확인하지 않았다 (Data Quality 탭 노출 조건은 `EntityRightPanelVerticalNav` 쪽).
- `TableDetailsPageV1` 이 `ColumnDetailPanel` 을 렌더하는 부분은 읽지 않았다.

## 참고 파일

- openmetadata-ui/src/main/resources/ui/src/utils/TablePureUtils.ts: `generateEntityLink` 정의
- openmetadata-ui/src/main/resources/ui/src/components/Database/ColumnDetailPanel/ColumnDetailPanel.component.tsx: 컬럼 상세 패널, `fetchTestCases` 호출 지점
- openmetadata-ui/src/main/resources/ui/src/components/Explore/EntitySummaryPanel/DataQualityTab/DataQualityTab.tsx: 패널 안 Data Quality 탭, `fetchTestCases` 호출 지점
- openmetadata-ui/src/main/resources/ui/src/utils/EntityLink.ts: entityLink 조립과 분해
- openmetadata-ui/src/main/resources/ui/src/utils/FqnUtils.ts: 컬럼 FQN 에서 테이블 FQN 과 컬럼 이름을 분리
- openmetadata-ui/src/main/resources/ui/src/rest/testAPI.ts: 테스트 케이스 조회 API
- openmetadata-ui/src/main/resources/ui/src/components/DataQuality/AddDataQualityTest/components/transformTestCaseFormData.ts: `includeColumn=true` 로 호출하는 기존 사례
- openmetadata-ui/src/main/resources/ui/src/components/Database/ColumnDetailPanel/ColumnDetailPanel.test.tsx: `generateEntityLink` mock 위치
- openmetadata-ui/src/main/resources/ui/src/components/Explore/EntitySummaryPanel/DataQualityTab/DataQualityTab.test.tsx: Data Quality 탭 테스트
- openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestCaseResource.java: 서버 쪽 `entityLink` 처리와 권한 확인
