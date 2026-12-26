## 문제

자산 화면의 제안 패널에서 "모두 수락"/"모두 거절"을 누르면, 한 사용자의 열린 제안이 100개를 넘을 때 최대 100개만 서버에서 처리된다. 화면은 그 사용자의 제안을 전부 목록에서 지우므로 전부 처리된 것처럼 보이고, 새로고침하면 처리되지 않은 제안이 다시 나타난다. 오류 표시는 없다.

## 문제 원인

원인은 두 단계로 이어진다. 서버 처리 범위가 잘못된 것이 먼저이고, 화면이 그 결과를 확인하지 않고 지우는 것이 그다음이다.

1. **한 페이지만 조회함** — `approveRejectAllSuggestions` 는 `GET /tasks` 를 `limit: 100` 으로 딱 한 번 호출하고 `after` 커서로 다음 페이지를 따라가지 않는다 (`openmetadata-ui/src/main/resources/ui/src/rest/suggestionsAPI.ts:239-248`). 열린 제안이 100개를 넘으면 나머지는 조회조차 되지 않는다.
2. **종류 필터를 클라이언트에서 건 뒤에 적용함** — 요청에 `suggestionType` 을 보내지 않고, 받아온 100개를 `mapSuggestionTypeFromPayload(...) === suggestionType` 으로 거른다 (`suggestionsAPI.ts:255-260`). 서버는 `suggestionType` 쿼리 파라미터를 지원한다 (`TaskResource.java:288-293`, `389-392`). 그래서 다른 종류의 제안이 100개 안에 섞여 있으면, 고른 종류의 제안이 100개 미만이어도 일부가 조회 창 밖으로 밀려난다. 반대로 지금도 다른 종류 제안은 처리되지 않으니, 서버 필터로 바꿀 때 "고른 종류가 아닌 제안은 처리하지 않는다"는 조건이 유지되어야 한다.
3. **결과를 확인하지 않고 화면에서 지움** — `acceptRejectAllSuggestions` 는 `Promise.allSettled` 로 설명/태그 두 호출을 기다리기만 하고 성공 여부를 보지 않는다 (`SuggestionsProvider.tsx:213-225`). 그 뒤 `selectedUserSuggestions.combinedData`(현재 화면에 로드된 그 사용자의 제안 전부)를 무조건 `suggestions` 에서 제거한다 (`SuggestionsProvider.tsx:227-241`). 처리 안 된 제안도 같이 사라지고 `setActiveUser(undefined)` 로 패널이 닫힌다 (`:249`). 개별 `resolveTask` 실패는 `.catch(() => undefined)` 로 삼켜지므로 (`suggestionsAPI.ts:274-276`) 오류도 올라오지 않는다.

## 결과

사용자는 모두 처리됐다고 믿지만 서버에는 열린 제안이 남는다. 설명·태그 변경이 일부만 반영되고, 새로고침해야 남은 제안이 다시 보인다. 이를 알려 주는 오류나 안내가 없다.

## 모듈 관계

- SuggestionsAlert → SuggestionsProvider: `useSuggestionsContext()` 로 `acceptRejectAllSuggestions`, `loadingAccept`, `loadingReject` 등을 받아 "모두 수락/거절" 버튼에서 호출 (추정: `SuggestionsSlider.tsx` 에서도 같은 컨텍스트를 사용. grep 으로 `acceptAll`/`SuggestionAction` 사용 파일로 확인)
- SuggestionsSlider → SuggestionsProvider: 사용자별 제안 목록과 수락/거절 액션을 컨텍스트로 받음
- SuggestionsProvider.acceptRejectAllSuggestions → suggestionsAPI.approveRejectAllSuggestions: 설명/태그 종류별로 한 번씩 호출 [이슈 지점]
- suggestionsAPI.approveRejectAllSuggestions → GET /tasks (TaskResource): `aboutEntity`, `type=Suggestion`, `status=Open`, `createdById`, `limit=100` [이슈 지점]
- suggestionsAPI.approveRejectAllSuggestions → resolveTask (tasksAPI): 각 태스크를 순차로 Approved/Rejected 처리
- SuggestionsProvider.acceptRejectAllSuggestions → suggestions 상태: 로드된 사용자 제안을 무조건 제거 [이슈 지점]
- SuggestionsProvider.fetchSuggestions → suggestionsAPI.getSuggestionsList: `suggestionType: 'Description,Tag'` 로 서버 필터를 이미 사용 (`suggestionsAPI.ts:67`, `175`)
- TaskResource.listTasks → ListFilter: `createdById`, `suggestionType` 쿼리 파라미터를 `filter.addQueryParam` 으로 전달 (`TaskResource.java:359-360`, `389-392`)

## 동작 흐름

1. 한 사용자가 같은 자산에 열린 제안(설명/태그)을 100개 넘게 만들어 둔다.
2. 자산 화면이 열리면 `SuggestionsProvider` 의 `useEffect` 가 `fetchSuggestions(PAGE_SIZE)` 를 호출해 `GET /tasks`(`suggestionType=Description,Tag`)로 한 페이지를 불러온다 (`SuggestionsProvider.tsx:269-273`).
3. 사용자가 패널에서 그 사용자를 고르고 "모두 수락"을 누르면 `acceptRejectAllSuggestions(Accept)` 가 실행된다.
4. 설명, 태그 두 종류에 대해 `approveRejectAllSuggestions` 가 각각 `GET /tasks?limit=100` 을 한 번 호출한다.
5. [증상 발생] 서버는 열린 제안 중 첫 100건만 돌려주고, 클라이언트는 그중에서 해당 종류만 골라 순차로 `resolveTask` 한다. 101번째 이후와 100건 창 밖의 제안은 처리되지 않는다.
6. [증상 발생] `Promise.allSettled` 가 끝나면 화면 상태의 해당 사용자 제안 전부를 `suggestions` 에서 제거하고 패널을 닫는다. 오류는 나지 않는다.
7. 화면을 새로고침하면 `fetchSuggestions` 가 서버에 남은 열린 제안을 다시 가져와 목록에 나타난다.

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/rest/suggestionsAPI.ts
- 종류: REST 클라이언트
- 역할: 제안(Suggestion)을 태스크 API(`/tasks`)로 조회하고 해결한다. 제안 UI 타입으로의 변환도 맡는다.
- 입력: `userId`, `entityFQN`, `suggestionType`, `action`
- 동작: `GET /tasks` 를 한 번 호출해 열린 제안을 가져오고, 클라이언트에서 종류를 걸러 순차로 `resolveTask` 한다.
- 출력: 항상 `{ data: {} }`. 몇 건을 처리했는지, 실패했는지 알리지 않는다.
- 이슈 관계: **고칠 곳.** 한 페이지 조회와 클라이언트 필터가 원인.

```ts
239  const response = await APIClient.get<PagingResponse<Task[]>>(TASKS_BASE_URL, {
240    params: {
241      aboutEntity: entityFQN,
242      type: TaskEntityType.Suggestion,
243      status: TaskEntityStatus.Open,
244      createdById: userId,
245      limit: 100,            // 한 페이지만, after 커서 없음
246      fields: SUGGESTION_FIELDS,
247    },
248  });
...
255  const filteredTasks = response.data.data.filter(   // 종류 필터가 서버가 아닌 클라이언트
256    (task) =>
257      mapSuggestionTypeFromPayload(
258        task.payload as Record<string, unknown> | undefined
259      ) === suggestionType
260  );
```

참고: 같은 파일의 `getSuggestionsList` 는 이미 `suggestionType: SHOWABLE_SUGGESTION_TYPES` 를 서버에 보낸다 (`:175`). 단, 서버 enum 값은 `Description`/`Tag` 이고 UI 의 `SuggestionType.SuggestDescription`/`SuggestTagLabel` 과 다르므로 변환이 필요하다 (`mapSuggestionTypeFromPayload` 의 역방향, 추정: 서버 enum 정의는 `SuggestionPayload.SuggestionType` 이며 파일은 읽지 않음).

### openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsProvider/SuggestionsProvider.tsx
- 종류: React Context Provider
- 역할: 제안 목록과 수락/거절 동작을 하위 컴포넌트에 공급한다.
- 입력: `entityType`, URL 의 FQN, `activeUser`, `suggestions` 상태
- 동작: 일괄 처리 후 서버 결과를 확인하지 않고 로컬 상태에서 해당 사용자의 제안을 제거한다.
- 출력: 갱신된 `suggestions`, `suggestionLimit`, 패널 닫힘(`activeUser` 초기화)
- 이슈 관계: **고칠 곳.** 결과 확인 없이 목록을 지워 불일치가 사용자에게 가려진다.

```tsx
225        await Promise.allSettled(promises);
226
227        const userSuggestionsToRemove = selectedUserSuggestions.combinedData;
228
229        const updatedSuggestions = suggestions.filter(
230          (s) =>
231            !userSuggestionsToRemove.some(
232              (userSuggestion) => userSuggestion.id === s.id
233            )
234        );
...
239          setSuggestions(updatedSuggestions);
240          setSuggestionLimit(suggestionLimit - userSuggestionsToRemove.length);
```

### openmetadata-service/src/main/java/org/openmetadata/service/resources/tasks/TaskResource.java
- 종류: REST 리소스 (Java)
- 역할: `/tasks` 목록 조회와 해결.
- 입력: `createdById`, `suggestionType`(쉼표 구분, 검증됨), `limit`(최대 1000000), `after`
- 동작: 쿼리 파라미터를 `ListFilter` 에 담아 페이지 단위로 반환한다.
- 출력: `data` 와 `paging`(`after` 커서 포함)
- 이슈 관계: 전제. 서버는 이미 종류 필터와 페이징을 지원하므로 서버 변경은 필요 없을 가능성이 높다 (추정: 페이징 내부 구현은 읽지 않음).

## 추가로 확인할 점

- 서버 `SuggestionPayload.SuggestionType` enum 값(`Description`, `Tag`)과 `after` 커서 동작은 파일을 직접 읽어 확인하지 않았다.
- `SuggestionsAlert.tsx`, `SuggestionsSlider.tsx` 가 `acceptRejectAllSuggestions` 를 어떻게 호출하는지는 Grep 결과로만 확인했고 코드를 읽지 않았다.
- 오류를 사용자에게 어떻게 보일지(토스트 문구, 일부 실패 시 목록 유지 방식)는 코드로 정할 수 없다.

## 참고 파일

- openmetadata-ui/src/main/resources/ui/src/rest/suggestionsAPI.ts: 제안 REST 클라이언트, `approveRejectAllSuggestions` 위치
- openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsProvider/SuggestionsProvider.tsx: 일괄 수락/거절 후 상태 갱신
- openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsProvider/SuggestionsProvider.interface.ts: 컨텍스트 타입
- openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsAlert/SuggestionsAlert.tsx: 일괄 버튼이 있는 UI (호출 쪽, 추정)
- openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsSlider/SuggestionsSlider.tsx: 제안 슬라이더 UI (호출 쪽, 추정)
- openmetadata-ui/src/main/resources/ui/src/rest/suggestionsAPI.test.ts: 기존 테스트, 수정 필요
- openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsProvider/SuggestionsProvider.test.tsx: 기존 테스트
- openmetadata-service/src/main/java/org/openmetadata/service/resources/tasks/TaskResource.java: `/tasks` 목록 API
