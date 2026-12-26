## 문제

테이블 화면을 연 뒤 다른 사용자나 봇이 태그를 바꾸면, 그 오래된 화면에서 태그나 용어를 저장할 때 200으로 성공하지만 다른 사람이 추가한 태그(`A.Public`)가 사라지거나, 스타일이 있는 용어가 섞여 있으면 `Non-existing name/value pair in the object for key style` 400 오류가 난다. 그 사이 아무도 바꾸지 않았으면 정상 저장된다.

## 문제 원인

원인은 세 단계로 이어진다. 앞의 두 단계가 합쳐져 증상을 만들고, 세 번째는 이를 막을 수 있는 장치가 쓰이지 않는 것이다.

1. **화면 쪽: 오래된 스냅샷과 비교해 위치 기반 패치를 만든다.** `TableDetailsPageV1.tsx:500-510` 의 `saveUpdatedTableData` 는 화면이 처음 불러와 들고 있는 `tableDetails` 와 사용자가 편집한 `updatedData` 를 `compare()`(fast-json-patch)로 비교해 JSON Patch 를 만든다. 배열(`/tags`)은 값이 아니라 **인덱스**로 가리키는 연산(`remove /tags/0`, `add /tags/3`, `replace /tags/1/...`)이 된다. 이 패치가 `patchTableDetails(tableId, jsonPatch)`(`tableAPI.ts:89-96`)로 그대로 전송된다.
2. **서버 쪽: 패치를 서버의 최신 엔티티에 그대로 적용한다.** `EntityRepository.applyPatch`(`EntityRepository.java:5872-5910`)가 `preparePatched` → `JsonUtils.applyPatch(original, patch, entityClass)`(`EntityRepository.java:6050`)로 **지금 DB 에 있는** `original` 에 연산을 순서대로 적용한다(`JsonUtils.java:395-398`). 그 사이 `A.Public` 이 추가되어 서버의 `tags` 배열 인덱스가 화면이 본 것과 어긋나 있으면:
   - 인덱스가 가리키는 요소가 다른 태그가 되어 엉뚱한 태그가 지워지거나(`A.Internal` 대신 `A.Public` 삭제), 값이 덮어써진다 → 오류 없이 200.
   - `replace /tags/N/style/...` 처럼 하위 경로가 있는데 그 인덱스의 요소에 `style` 이 없으면 `JsonUtils.applyOperation`(`JsonUtils.java:422-433`)이 `JsonException` 을 던지고, `JsonPatchFailureReason`(`JsonUtils.java:448`)이 만든 `Non-existing name/value pair ... key style` 메시지가 400 으로 나간다.
   이후 `updateTags`(`EntityRepository.java:13255-13347`)는 PATCH 에서 "패치된 결과 목록 = 정답"으로 보고 원본에 없는 태그를 `deletedTags` 로 계산하므로, 어긋난 패치 결과가 그대로 영구 삭제가 된다.
3. **충돌 감지가 켜지지 않는다.** 서버는 이미 `If-Match` 를 지원한다. `EntityResource.java:1695-1698` 이 헤더를 읽어 `PatchRequest.ifMatch` 로 넘기고, `conditional()`(`EntityRepository.java:5828-5830`)이 참이면 `applyPatch` 첫 줄(`:5873-5875`)의 `EntityETag.validateETag` 가 버전이 다르면 `PreconditionFailedException` 으로 거절한다(`EntityETag.java:111-157`, 약한 ETag `W/"<version>"`). 그러나 테이블 화면의 `patchTableDetails` 는 `If-Match` 를 보내지 않아 `ifMatch == null` → 검증이 건너뛰어진다. 반면 `aiRegistryAPI.ts:125-148` 의 `patchRegistryAsset` 은 `If-Match: W/"<version>"` 을 보낸다.

화면이 오래되었다는 사실을 알 방법도 없다. 화면의 `tableDetails` 는 저장 성공 시에만 갱신되고(`TableDetailsPageV1.tsx:517-527`, `mergeEntityStateUpdate`), 다른 사용자의 변경을 받는 경로는 없다(추정: 폴링, 웹소켓 등 없음. `handleTableSync` 는 화면 내부 동기화용).

## 결과

오래 열어 둔 테이블 화면에서 태그·용어를 저장하면 다른 사용자나 봇이 추가한 태그가 경고 없이 삭제되거나(데이터 손실, 변경 이력에도 사용자의 삭제로 기록), `style` 400 오류 토스트가 사용자에게 그대로 노출된다. 같은 `onUpdate` 경로를 쓰는 소유자, 보존 기간, 표시 이름, 인증, 티어 저장도 같은 구조적 위험이 있다(`TableDetailsPageV1.tsx:536-584`, `675-703`).

## 모듈 관계

- `TagsContainerV2.tsx → CommonWidgets.hooks.tsx`: `onSelectionChange` 콜백으로 선택된 태그(`[...updatedTags, ...untouchedTags]`)를 `useTagsUpdateHandler.onTagsChange` 에 넘긴다
- `TagsWidget.tsx / GlossaryWidget.tsx → CommonWidgets.hooks.tsx`: `useTagsUpdateHandler(data, tier, updatedData)` 호출
- `CommonWidgets.hooks.tsx → GenericProvider(onUpdate)`: `onUpdate({...data, tags})` 호출. 여기서 `data` 는 화면이 들고 있는 오래된 엔티티 [이슈 지점]
- `GenericProvider(onUpdate) → TableDetailsPageV1.tsx(onTableUpdate)`: `onUpdate={onTableUpdate}` 로 연결(`TableDetailsPageV1.tsx:1035-1046`)
- `TableDetailsPageV1.tsx(saveUpdatedTableData) → tableAPI.ts(patchTableDetails)`: `compare(tableDetails, updatedData)` 로 만든 위치 기반 패치 전달 [이슈 지점]
- `tableAPI.ts(patchTableDetails) → TableResource(PATCH /tables/{id})`: `If-Match` 헤더 없이 전송 [이슈 지점]
- `TableResource → EntityResource.patchInternal`: 헤더의 `If-Match` 를 `ifMatchHeader` 로 읽어 전달(`EntityResource.java:1695-1714`)
- `EntityResource → EntityRepository.applyPatch`: `PatchRequest.ifMatch` 가 비어 있어 `validateETag` 생략
- `EntityRepository.applyPatch → JsonUtils.applyPatch`: 서버 최신 엔티티에 인덱스 기반 패치 적용 [이슈 지점]
- `EntityRepository.EntityUpdater.updateTags → tag_usage(ClassificationTagDAOs)`: 패치 결과와 원본의 차이를 삭제/추가로 반영 [이슈 지점]
- `EntityRepository.updateTags → TagLabelUtil.checkMutuallyExclusiveForUserAppliedTags`: 결과 태그의 상호 배타 검사
- `EntityRepository.applyPatch → EntityETag.validateETag`: `If-Match` 가 있을 때만 버전 비교(현재 미사용)
- `aiRegistryAPI.ts(patchRegistryAsset) → EntityResource`: 같은 서버 기능을 이미 `If-Match` 로 쓰는 참고 사례

## 동작 흐름

1. 사용자 U 가 테이블 화면을 연다. `tableDetails.tags = [A.Internal, A.PII, B.Country, B.Email]` 가 상태에 저장된다.
2. 다른 사용자/봇이 API 로 `A.Public` 을 추가한다. 서버의 태그 목록은 `A.Public` 이 포함되어 인덱스가 달라진다. 화면은 이를 알지 못한다. (여기까지 화면 상태는 그대로)
3. U 가 태그 패널에서 `A.Internal` 을 빼고 `B.Name` 을 선택해 저장한다. `TagsContainerV2.handleClassificationTagsChange` 가 `onSelectionChange([...updatedTags, ...untouchedTags])` 를 호출한다(`TagsContainerV2.tsx:193-211`).
4. `useTagsUpdateHandler.onTagsChange` 가 `createTagObject` 로 태그를 만들고 `onUpdate({...data, tags: [tier, ...updatedTags]})` 를 호출한다(`CommonWidgets.hooks.tsx:126-156`). 여기서 `data` 는 2번 이전의 오래된 엔티티다.
5. `onTableUpdate` → `saveUpdatedTableData` 가 `compare(tableDetails(오래됨), updatedData)` 로 인덱스 기반 JSON Patch 를 만든다(`TableDetailsPageV1.tsx:505`).
6. `patchTableDetails` 가 `PATCH /tables/{id}` 를 `If-Match` 없이 보낸다.
7. 서버 `EntityRepository.applyPatch` 가 `conditional() == false` 라 버전 검증을 건너뛴다(`EntityRepository.java:5873`).
8. `JsonUtils.applyPatch` 가 서버의 최신 엔티티(`A.Public` 포함)에 패치를 적용한다. 인덱스가 어긋나 엉뚱한 요소가 삭제/수정되거나 존재하지 않는 `style` 경로에서 예외가 난다. [증상 발생]
9. 예외가 아니면 `updateTags` 가 패치 결과 기준으로 `deletedTags` 를 계산해 `A.Public` 을 삭제하고 200 을 반환한다. 예외면 400 이 되어 `showErrorToast` 로 노출된다(`TableDetailsPageV1.tsx:529-531`). [증상 발생]
10. 200 이면 화면이 응답으로 `tableDetails` 를 갱신해, 사용자는 `A.Public` 이 사라진 사실을 모른 채 지나간다.

(정확한 어긋남 양상은 연산 순서와 배열 정렬에 따라 다르다. `updateTags` 는 `updatedTags.sort(compareTagLabel)` 로 저장 후 정렬하나, 읽기 시 순서와 패치 연산의 인덱스가 일치한다는 보장은 코드에서 확인하지 못했다. (추정))

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/pages/TableDetailsPageV1/TableDetailsPageV1.tsx
- 종류: 페이지 컴포넌트
- 역할: 테이블 상세 화면의 상태(`tableDetails`)를 소유하고 모든 필드 저장(`onTableUpdate`)을 처리해 `GenericProvider` 로 내려준다.
- 입력: 위젯이 넘기는 수정된 `Table` 전체와 변경 키.
- 동작: `compare(tableDetails, updatedData)` 로 패치를 만들고 `patchTableDetails` 로 전송. 성공하면 `mergeEntityStateUpdate` 로 상태 갱신.
- 출력: 갱신된 `tableDetails`, 실패 시 오류 토스트.
- 이슈 관계: **고칠 곳.** 오래된 스냅샷 기준 패치와 `If-Match` 부재가 여기서 결정된다.
```
500  const saveUpdatedTableData = useCallback(
501    (updatedData: Table) => {
502      if (!tableDetails) {
503        return updatedData;
504      }
505      const jsonPatch = compare(tableDetails, updatedData);   // 오래된 tableDetails 와 비교
506
507      return patchTableDetails(tableId, jsonPatch);           // If-Match 없음
508    },
509    [tableDetails, tableId]
510  );
```

### openmetadata-ui/src/main/resources/ui/src/rest/tableAPI.ts
- 종류: REST 클라이언트
- 역할: 테이블 API 호출.
- 입력: `id`, JSON Patch `Operation[]`.
- 동작: `APIClient.patch` 로 본문만 보낸다. 헤더 없음.
- 출력: 서버가 돌려준 `Table`.
- 이슈 관계: **고칠 곳.** `If-Match` 를 실을 수 있는 인자가 없다.
```
89  export const patchTableDetails = async (id: string, data: Operation[]) => {
90    const response = await APIClient.patch<Operation[], AxiosResponse<Table>>(
91      `${BASE_URL}/${id}`,
92      data
93    );
```

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets/CommonWidgets.hooks.tsx
- 종류: 훅
- 역할: 태그/용어 위젯의 "태그 변경" 흐름. 용어집 용어 전파 확인 모달 포함.
- 입력: `data`(화면의 엔티티), `tier`, 선택된 태그.
- 동작: `onUpdate({...data, tags: [tier, ...updatedTags]})` 호출. `data` 는 컨텍스트가 가진 오래된 값.
- 출력: `onTagsChange`, `confirmationModal`.
- 이슈 관계: 전제가 되는 곳. 태그 전체 목록을 오래된 `data` 기반으로 구성해 넘긴다.
```
151      if (updatedTags && data) {
152        await onUpdate({
153          ...data,
154          tags: [...(tier ? [tier] : []), ...updatedTags],
155        });
156      }
```

### openmetadata-ui/src/main/resources/ui/src/components/Tag/TagsContainerV2/TagsContainerV2.tsx
- 종류: 컴포넌트
- 역할: 태그/용어를 보여주고 편집. 선택 결과에 `untouchedTags` 를 합쳐 `onSelectionChange` 로 올린다.
- 이슈 관계: 쓰는 쪽. 화면 상태의 태그를 기준으로 선택 결과를 만든다(`TagsContainerV2.tsx:193-211`).

### openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets/widgets/TagsWidget.tsx, GlossaryWidget.tsx
- 종류: 위젯 컴포넌트
- 역할: `useGenericContext` 의 `data` 로 `useTagsUpdateHandler` 를 호출하고 `TagsContainerV2` 에 연결.
- 이슈 관계: 쓰는 쪽(고칠 모듈 호출자).

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java
- 종류: 저장소 기반 클래스
- 역할: PATCH 적용, 태그 갱신, 충돌 검증.
- 입력: `PatchRequest(patch, ifMatch, ...)`.
- 동작: `conditional()` 이면 `validateETag`, 그다음 `preparePatched` 에서 패치를 최신 엔티티에 적용, `updateTags` 에서 삭제/추가 계산.
- 출력: 갱신된 엔티티 또는 예외.
- 이슈 관계: 고칠 곳 후보(서버 측 방어: 필요 시). 현재도 `If-Match` 를 보내면 충돌을 막을 수 있다.
```
5872  private PatchResponse<T> applyPatch(T original, PatchRequest request) {
5873    if (request.conditional()) {
5874      EntityETag.validateETag(request.ifMatch(), original, true);
5875    }
...
6050      updated = JsonUtils.applyPatch(original, patch, entityClass);
```

### openmetadata-spec/src/main/java/org/openmetadata/schema/utils/JsonUtils.java
- 종류: 유틸
- 역할: JSON Patch 적용. 연산을 하나씩 적용하며 실패 시 라이브러리 메시지 대신 연산명과 사유만 담은 `JsonException`.
- 이슈 관계: 400 `Non-existing name/value pair ... key style` 이 만들어지는 곳(`JsonUtils.java:422-449`).

### openmetadata-service/src/main/java/org/openmetadata/service/util/EntityETag.java
- 종류: 유틸
- 역할: `W/"<version>"` 약한 ETag 생성과 `If-Match` 검증(`EntityETag.java:103-157`).
- 이슈 관계: 전제가 되는 곳. 클라이언트가 `W/"<tableDetails.version>"` 을 보내면 버전 불일치 시 거절된다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/EntityResource.java
- 종류: REST 리소스 기반 클래스
- 역할: PATCH 요청에서 `If-Match` 를 읽어 저장소로 전달(`EntityResource.java:1695-1714`).
- 이슈 관계: 이미 지원. 변경 필요성은 낮음.

### openmetadata-ui/src/main/resources/ui/src/rest/aiRegistryAPI.ts
- 종류: REST 클라이언트(참고)
- 역할: 레지스트리 자산 PATCH 에 `If-Match: W/"<version>"` 을 붙이는 기존 사례(`aiRegistryAPI.ts:125-148`).

## 추가로 확인할 점

- 412(`PreconditionFailed`) 응답을 화면이 어떻게 보여줄지(새로고침 안내 토스트 등), 기존 오류 처리(`showErrorToast`)와 `i18n` 키가 있는지.
- `If-Match` 의 버전 문자열 형식: 서버 `generateWeakETag` 는 `W/"<version>"` 이고, 화면의 `table.version` 이 `0.1` 같은 소수라 `aiRegistryAPI.ts` 의 `toFixed(1)` 변환과 같은 처리가 필요한지.
- 같은 `compare()` 패턴을 쓰는 다른 엔티티 페이지(토픽, 대시보드 등)에도 동일한 문제가 있는지 이번에는 확인하지 않음. (추정: 있음)
- 서버가 `Non-existing name/value pair` 400 을 사용자 친화 메시지로 바꿔야 하는지, 아니면 `If-Match` 로 대체하면 충분한지.
- 어긋난 패치가 어떤 정확한 연산 순서로 `A.Public` 을 지우는지는 실제 요청을 재현해 보지 않았다.

## 참고 파일

- `openmetadata-ui/src/main/resources/ui/src/pages/TableDetailsPageV1/TableDetailsPageV1.tsx`: 테이블 화면 상태와 `onTableUpdate`, `compare()` 패치 생성
- `openmetadata-ui/src/main/resources/ui/src/rest/tableAPI.ts`: `patchTableDetails`
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets/CommonWidgets.hooks.tsx`: `useTagsUpdateHandler`
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets/widgets/TagsWidget.tsx`: 태그 위젯
- `openmetadata-ui/src/main/resources/ui/src/components/DataAssets/CommonWidgets/widgets/GlossaryWidget.tsx`: 용어 위젯
- `openmetadata-ui/src/main/resources/ui/src/components/Tag/TagsContainerV2/TagsContainerV2.tsx`: 태그 편집 컴포넌트
- `openmetadata-ui/src/main/resources/ui/src/utils/EntityUpdateUtils.ts`: `mergeEntityStateUpdate`
- `openmetadata-ui/src/main/resources/ui/src/rest/aiRegistryAPI.ts`: `If-Match` 사용 사례
- `openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/EntityRepository.java`: `applyPatch`, `preparePatched`, `updateTags`
- `openmetadata-service/src/main/java/org/openmetadata/service/resources/EntityResource.java`: `If-Match` 전달
- `openmetadata-service/src/main/java/org/openmetadata/service/util/EntityETag.java`: ETag 검증
- `openmetadata-spec/src/main/java/org/openmetadata/schema/utils/JsonUtils.java`: 패치 적용과 실패 메시지
