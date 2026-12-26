## 문제

테이블 상세 화면의 Asset Health 위젯 중 "Pipeline" 행은 서비스의 메타데이터 수집 상태를 보여 줘야 한다. 하지만 서비스에 메타데이터 파이프라인이 둘 이상이면 서버가 돌려준 첫 번째 파이프라인 하나만 보고 상태를 정한다. 그래서 `a` 는 성공, `b` 는 실패여도 "Healthy" 로 나오고, 첫 번째 파이프라인이 한 번도 돌지 않았으면 다른 파이프라인이 돌았어도 "파이프라인 연결" 안내가 나온다.

## 문제 원인

원인은 두 곳이 이어져 있다.

1. **조회 단계**: `useAssetHealth` 가 `getIngestionPipelines` 를 `limit: 1` 로 호출한다 (`useAssetHealth.ts:70-80`). 서비스에 파이프라인이 몇 개든 응답 `data` 에는 최대 1개만 들어 있다. 어떤 것이 오는지는 서버 기본 정렬(이름순, 추정)에 달려 있다. 이슈 본문도 "이름순 첫 번째"라고 적는다.
2. **행 계산 단계**: `rows` 를 만들 때 `pipelineQuery.data?.data?.[0]` 하나만 `getPipelineHealthRow` 에 넘긴다 (`useAssetHealth.ts:84`). `getPipelineHealthRow` 의 인자는 `IngestionPipeline` 하나이고(`AssetHealthWidget.utils.ts:111-113`), 그 파이프라인의 `pipelineStatuses` 중 `startDate` 가 가장 큰 것(`getLatestPipelineStatus`, `AssetHealthWidget.utils.ts:95-109`)의 `pipelineState` 로 톤을 정한다.
   - 상태가 없으면(`isNil(state)`) 파이프라인이 없을 때와 똑같이 `LinkPipeline` 안내 행이 된다 (`AssetHealthWidget.utils.ts:118-124`). "연결된 파이프라인이 없음" 과 "첫 번째 파이프라인이 아직 안 돌았음" 을 구분하지 못한다.
   - 상태가 있으면 `PIPELINE_STATE_PRESENTATION` 에 없는 상태는 모두 `DEFAULT_PIPELINE_PRESENTATION` (Error, "failed") 이 된다 (`AssetHealthWidget.constant.ts:59-88`).

두 단계는 서로 독립이다. 조회를 전부 가져와도 행 계산이 첫 요소만 쓰면 같은 증상이 남고, 행 계산이 배열을 받아도 조회가 `limit: 1` 이면 나머지는 도착하지 않는다. 둘 다 고쳐야 한다.

## 결과

한 서비스의 다른 메타데이터 파이프라인이 실패해도 그 서비스의 모든 테이블의 Asset Health 위젯 헤더("All clear" 등)와 Pipeline 행이 정상으로 보인다. 수집 실패를 놓치게 된다. 반대로 첫 파이프라인이 미실행이면 정상 동작하는 다른 파이프라인이 있어도 "파이프라인 연결" CTA 가 떠서 잘못된 안내가 된다.

## 모듈 관계

- `AssetHealthWidget.component.tsx` → `useAssetHealth.ts`: 테이블(`useGenericContext<Table>`)을 넘겨 `rows`, `isLoading`, `isError` 를 받는다
- `useAssetHealth.ts` [이슈 지점] → `rest/ingestionPipelineAPI.ts` `getIngestionPipelines`: `GET /services/ingestionPipelines` 를 `fields=pipelineStatuses`, `service=<serviceFqn>`, `pipelineType=metadata`, `limit=1` 로 호출
- `useAssetHealth.ts` [이슈 지점] → `AssetHealthWidget.utils.ts` `getPipelineHealthRow`: `data[0]` 하나만 전달
- `AssetHealthWidget.utils.ts` [이슈 지점] → `AssetHealthWidget.utils.ts` `getLatestPipelineStatus`: 파이프라인 하나의 최신 실행 상태 선택
- `AssetHealthWidget.utils.ts` → `AssetHealthWidget.constant.ts`: `PIPELINE_STATE_PRESENTATION`, `DEFAULT_PIPELINE_PRESENTATION` 으로 톤과 배지 결정
- `AssetHealthWidget.utils.ts` `getPipelineHealthRow` → `AssetHealthRow`(`AssetHealthWidget.interface.ts`): 행 객체(톤, 배지, CTA) 생성
- `AssetHealthWidget.component.tsx` → `getAssetHealthHeader`: `rows` 로 헤더 톤 계산. CTA 가 있는 행은 "설정 안 됨"으로 보고 제외
- `AssetHealthWidget.component.tsx` → `AssetHealthRowItem.component.tsx`: 행 렌더링. `LinkPipeline` CTA 는 서비스 Agents 탭으로 이동
- `ingestionPipelineAPI.ts` `getAllIngestionPipelines` → `getIngestionPipelines`: `after` 커서를 따라 서비스의 파이프라인 전부를 100개씩 가져오는 기존 헬퍼. 이 훅은 아직 쓰지 않는다

## 동작 흐름

1. 사용자가 서비스에 메타데이터 파이프라인 `a`(성공), `b`(실패)가 있는 테이블 화면을 연다.
2. `AssetHealthWidget` 이 `useGenericContext` 에서 테이블을 읽어 `useAssetHealth(table)` 를 호출한다.
3. `useAssetHealth` 가 `table.service.fullyQualifiedName` 이 있으면 `pipelineQuery` 를 실행한다. `getIngestionPipelines({ arrQueryFields: ['pipelineStatuses'], limit: 1, pipelineType: [Metadata], serviceFilter })` 이다.
4. 서버가 파이프라인 1개만 돌려준다 (이름순 첫 번째 = `a`). `b` 는 응답에 없다. [증상 발생]
5. `rows` useMemo 가 `getPipelineHealthRow(pipelineQuery.data?.data?.[0])` 로 `a` 만 넘긴다.
6. `getLatestPipelineStatus(a)` 가 `a` 의 최신 `PipelineStatus` 를 고르고, `pipelineState` 가 `success` 라서 Success 톤 "Healthy" 행이 만들어진다. [증상 발생]
7. `getAssetHealthHeader` 가 실패 행이 없다고 보고 헤더를 "All clear" 로 만든다. `b` 의 실패는 어디에도 나타나지 않는다.
8. 변형: `a` 가 한 번도 안 돌았으면 `pipelineStatuses` 가 비어 `state` 가 nil 이고, `LinkPipeline` CTA 행("파이프라인 연결")이 나온다. `b` 가 돌았어도 보이지 않는다. [증상 발생]

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/useAssetHealth.ts

- 종류: React 훅 (React Query 사용)
- 역할: Asset Health 위젯이 보여 줄 네 행(파이프라인, 데이터 품질, 관측성, 계약)의 데이터를 조회하고 행으로 만든다.
- 입력: `table?: Table` (`id`, `testSuite.id`, `service.fullyQualifiedName`, `fullyQualifiedName`)
- 동작: 쿼리 4개를 실행한다 (테스트 요약, 인시던트, 계약, 파이프라인). 파이프라인 쿼리는 queryKey `['asset-health', 'pipeline', serviceFqn]` 이고 `serviceFqn` 이 있을 때만 켜진다. 결과를 `useMemo` 로 `AssetHealthRow[]` 로 바꾼다.
- 출력: `{ rows, isLoading, isError }`
- 이슈 관계: **고칠 곳**. 조회가 `limit: 1` 이고 행 계산이 `data[0]` 만 쓴다.

```ts
70  const pipelineQuery = useQuery({
71    queryKey: [ASSET_HEALTH_QUERY_KEY, 'pipeline', serviceFqn],
72    queryFn: () =>
73      getIngestionPipelines({
74        arrQueryFields: ['pipelineStatuses'],
75        limit: 1,   // 문제: 파이프라인을 1개만 가져옴
76        pipelineType: [PipelineType.Metadata],
77        serviceFilter: serviceFqn,
78      }),
79    enabled: Boolean(serviceFqn),
80  });
...
84      getPipelineHealthRow(pipelineQuery.data?.data?.[0]),   // 문제: 첫 요소만 사용
```

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.utils.ts

- 종류: 순수 함수 유틸
- 역할: 파이프라인, 데이터 품질, 관측성, 계약 상태를 `AssetHealthRow` 로 바꾸고 헤더(`getAssetHealthHeader`)를 계산한다.
- 입력: `getPipelineHealthRow(pipeline?: IngestionPipeline)` — 파이프라인 하나 또는 `undefined`
- 동작: `getLatestPipelineStatus` 가 `pipelineStatuses` 에서 `startDate` 가 가장 큰 것을 고른다. `getPipelineHealthRow` 는 상태가 없으면 `LinkPipeline` CTA 설정 행을, 있으면 `PIPELINE_STATE_PRESENTATION[state]` 또는 기본값(Error)으로 상태 행을 만든다.
- 출력: `AssetHealthRow` 하나
- 이슈 관계: **고칠 곳**. 인자가 파이프라인 하나라서 여러 개 중 가장 나쁜 상태를 고르는 로직이 없다. 또한 "파이프라인 없음"과 "있지만 미실행"이 같은 CTA 행이 된다. 둘을 어떻게 구분할지 정해야 한다.

```ts
111 export const getPipelineHealthRow = (
112   pipeline?: IngestionPipeline
113 ): AssetHealthRow => {
114   const latest = getLatestPipelineStatus(pipeline);
115   const state = latest?.pipelineState;
...
118   if (isNil(state)) {
119     row = buildSetupRow(            // 미실행도 "파이프라인 연결" 안내가 됨
120       AssetHealthCategory.Pipeline,
121       AssetHealthCTAType.LinkPipeline,
```

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.constant.ts

- 종류: 상수
- 역할: 파이프라인 상태(`PipelineState`)를 톤과 배지 문구 키로 대응시킨다. Success → Success, Running/Queued → Info, PartialSuccess/Stopped → Warning, 그 밖의 상태(예: failed)는 `DEFAULT_PIPELINE_PRESENTATION` (Error).
- 이슈 관계: **전제가 되는 곳**. "가장 나쁜 상태"를 정하려면 톤 순서(Error > Warning > Info > Success)를 이 대응표 기준으로 비교해야 한다. 이 파일은 수정하지 않아도 될 가능성이 크다.

### openmetadata-ui/src/main/resources/ui/src/rest/ingestionPipelineAPI.ts

- 종류: REST 클라이언트
- 역할: `GET /services/ingestionPipelines` 호출. `getAllIngestionPipelines` 는 `after` 커서를 따라 100개씩 전부 모은다 (`ingestionPipelineAPI.ts:99-116`).
- 입력: `fields`, `service`, `pipelineType`, `limit`, `paging` 등
- 출력: `{ data: IngestionPipeline[], paging }`
- 이슈 관계: **전제가 되는 곳**. `limit` 을 `...rest` 로 그대로 서버에 넘기므로 `limit: 1` 이 서버 쪽 제한이 된다 (`ingestionPipelineAPI.ts:75-83`). 모든 파이프라인을 가져오려면 기존 `getAllIngestionPipelines` 를 쓰거나 충분히 큰 `limit` 을 줄 수 있다. 어느 쪽이 맞는지는 아래 "추가로 확인할 점" 참고.

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.component.tsx

- 종류: 컴포넌트
- 역할: 훅이 준 `rows` 로 헤더 배지(`getAssetHealthHeader`)와 행 목록을 그린다. `LinkPipeline` CTA 는 서비스의 Agents → Metadata 탭으로 이동한다 (`AssetHealthWidget.component.tsx:46-61`).
- 이슈 관계: **영향을 받는 곳**. 행 계산이 바뀌면 헤더 톤과 CTA 노출이 함께 바뀐다. 컴포넌트 자체는 바꿀 필요가 없을 가능성이 높다.

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/useAssetHealth.test.tsx, AssetHealthWidget.utils.test.ts

- 종류: 단위 테스트
- 이슈 관계: `useAssetHealth.test.tsx` 는 `getIngestionPipelines` 를 목으로 두고 (`:42`) 파이프라인 응답 1개 기준으로 검증한다. 다중 파이프라인 케이스(`a` 성공 + `b` 실패, 첫째 미실행 + 둘째 성공)를 추가해야 한다. 이 테스트 파일의 세부 내용은 전부 읽지는 않았다.

## 추가로 확인할 점

- 서버 `GET /services/ingestionPipelines` 의 기본 정렬이 이름순인지는 서버 코드를 읽지 않아 확인하지 못했다 (이슈 본문 기준, 추정).
- 서비스당 파이프라인 수가 많을 수 있다. 전부 가져올지(`getAllIngestionPipelines`, 100개씩 페이지 순회), 한 번에 큰 `limit` 을 줄지는 결정이 필요하다.
- "한 번도 돌지 않은 파이프라인"을 어떻게 취급할지 확인이 필요하다. 이슈의 기대 결과는 "다른 파이프라인의 결과가 보여야 한다"이다. 모두 미실행이면 지금처럼 `LinkPipeline` CTA 를 유지할지, 파이프라인이 아예 없을 때만 CTA 를 보일지 정해야 한다.
- 가장 나쁜 상태의 순서는 코드에 정의돼 있지 않다. `AssetHealthTone` enum 선언 순서와 우선순위(Error > Warning > Info > Success)가 같은지 확인하지 않았다.
- 같은 메타데이터 파이프라인 목록을 쓰는 다른 화면(`MetadataAgentsWidget`, `AgentsStatusWidget`, `ServiceAgents`)이 같은 방식으로 첫 번째만 쓰는지는 읽지 않았다. 이 이슈 범위 밖으로 본다.

## 참고 파일

- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/useAssetHealth.ts`: 파이프라인 조회(`limit: 1`)와 `rows` 계산(`data[0]`)
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.utils.ts`: `getPipelineHealthRow`, `getLatestPipelineStatus`, `getAssetHealthHeader`
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.constant.ts`: 파이프라인 상태별 톤과 배지 대응표
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.interface.ts`: `AssetHealthRow`, `AssetHealthTone`, `AssetHealthCTAType`
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.component.tsx`: 위젯 렌더링과 CTA 이동
- `openmetadata-ui/src/main/resources/ui/src/rest/ingestionPipelineAPI.ts`: `getIngestionPipelines`, `getAllIngestionPipelines`
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/useAssetHealth.test.tsx`: 훅 테스트
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget/AssetHealthWidget.utils.test.ts`: 유틸 테스트
