## 문제

소프트 삭제된 테스트 스위트의 상세 화면(기본 `TestSuiteDetailsPage`, observability `TestSuiteDetail`)에는 관리 메뉴에 "복원"이 보이지만, 관리자가 눌러도 복원 요청이 나가지 않고 "권한 없음" 툴팁만 보인다. 기대 동작은 권한이 있으면 `PUT /api/v1/dataQuality/testSuites/restore` 가 호출되고 화면이 삭제 전 상태로 바뀌는 것이다.

## 문제 원인

원인은 서로 독립인 두 가지가 같은 호출부에서 겹친다. 둘 다 `ManageButton` 에 필요한 props 를 넘기지 않아서 생긴다.

1. **`canRestore` 를 넘기지 않음.** `ManageButton` 은 `deleted` 가 true 면 "복원" 항목을 만든다. 이때 `canRestore` 가 `undefined` 면 툴팁이 `NO_PERMISSION_FOR_ACTION` 을 보여 주고, `onClick` 은 `if (canRestore)` 에서 막혀 모달조차 열리지 않는다. 두 화면 모두 `canRestore` 를 전달하지 않는다 (`TestSuiteDetailsPage.component.tsx:462-475`, `TestSuiteDetail.tsx:448-461`). 관리자여도 메뉴가 항상 "권한 없음"으로 동작하는 이유다.
2. **`onRestoreEntity` 를 넘기지 않음, 호출할 훅 핸들러와 REST 함수도 없음.** `ManageButton.handleRestore` 는 `await onRestoreEntity?.()` 를 부르는데 값이 없으면 `undefined` 가 되어 성공으로 치지 않는다 (`ManageButton.tsx:132-142`). 훅 `useTestSuiteDetailsPage` 의 반환값에도 `handleRestore` 가 없다 (`useTestSuiteDetailsPage.tsx:779-814`). `rest/testAPI.ts` 에는 `restoreTestCase`(236-243) 만 있고 테스트 스위트용 복원 함수가 없다.

서버에는 이미 `PUT /dataQuality/testSuites/restore` 가 있다 (`TestSuiteResource.java:1068-1088`, `restoreEntity(...)` 호출). 그래서 문제는 UI 쪽에 한정된다.

선례는 테스트 케이스 상세다. `useTestCaseDetailPage` 가 `canRestorePermission = canEditAll`(권한을 `deleted` 로 가리지 않음) 과 `handleRestore`(REST 호출 → 상태 갱신 → 성공 토스트 `server.restore-entity-success` → `true`, 실패 시 `showErrorToast` → `false`)를 만들고, `TestCaseDetail` 이 `ManageButton` 에 넘긴다.

## 결과

삭제된 테스트 스위트를 화면에서 되살릴 방법이 없다. 관리자도 복원 메뉴를 쓸 수 없고 API 를 직접 불러야만 한다. 오류 알림도 나오지 않는다.

## 모듈 관계

- `pages/TestSuiteDetailsPage/TestSuiteDetailsPage.component.tsx → useTestSuiteDetailsPage`: 훅이 돌려준 값으로 화면을 그림. `ManageButton` 에 복원 props 를 넘기지 않음 [이슈 지점]
- `components/observability/TestSuiteDetail/TestSuiteDetail.tsx → useTestSuiteDetailsPage`: 같은 훅을 공유하는 observability 화면. 같은 누락 [이슈 지점]
- `pages/TestSuiteDetailsPage/hooks/useTestSuiteDetailsPage.tsx → useEntityPermissions`: `ResourceEntity.TEST_SUITE` 와 FQN 으로 권한을 가져와 `permissions`, `testSuitePermissions` 를 만듦. 복원 핸들러와 복원 권한이 없음 [이슈 지점]
- `useTestSuiteDetailsPage → rest/queries/testSuiteQuery.ts`: `testSuiteDetailsQueryKey`/`testSuiteDetailsQueryFn` 으로 스위트를 `include: Include.All` 로 조회해 삭제된 스위트도 화면에 나옴
- `useTestSuiteDetailsPage → rest/testAPI.ts`: `getTestSuiteByName`, `updateTestSuiteById` 등. `restoreTestSuite` 가 없음 [이슈 지점]
- `TestSuiteDetailsPage`, `TestSuiteDetail → components/common/EntityPageInfos/ManageButton/ManageButton.tsx`: `canRestore`, `onRestoreEntity`, `deleted` 로 복원 메뉴와 확인 모달을 제어
- `ManageButton → ManageMenu`, `ManageButtonItemLabel`: 메뉴 항목을 그림
- `rest/testAPI.ts → PUT /dataQuality/testSuites/restore`: 서버의 `TestSuiteResource.restoreTestSuite` 로 이어짐 (경로 문자열로 확인)
- `pages/IncidentManager/IncidentManagerDetailPage/useTestCaseDetailPage.tsx → restoreTestCase`: 같은 복원 패턴의 선례

## 동작 흐름

1. 테스트 스위트를 API 로 소프트 삭제한다.
2. 관리자가 상세 화면을 열면 `useTestSuiteDetailsPage` 가 `useEntityPermissions` 로 권한을, `testSuiteDetailsQueryFn` 으로 스위트를 `Include.All` 로 불러온다. `testSuite.deleted === true` 로 내려온다.
3. 화면이 `ManageButton` 에 `deleted={testSuite?.deleted}` 를 넘기고 `canRestore`, `onRestoreEntity` 는 넘기지 않는다.
4. `ManageButton` 이 `deleted` 이므로 "복원" 항목을 만든다. `canRestore` 가 `undefined` 라 툴팁이 활성화된다. [증상 발생]
5. 관리자가 "복원"을 누른다. `onClick` 의 `if (canRestore)` 가 거짓이라 `setShowReactiveModal(true)` 가 실행되지 않고, 확인 모달도 `PUT .../restore` 요청도 없다. [증상 발생]
6. 마우스를 올리면 `NO_PERMISSION_FOR_ACTION` 안내가 보인다. 관리자에게도 같다. [증상 발생]
7. (가정, 해결 뒤) `canRestore` 가 참이면 모달이 열리고, 확인 시 `handleRestore` 가 `PUT /dataQuality/testSuites/restore` 를 호출한다. 성공하면 `testSuiteDetailsQueryKey` 캐시가 복원된 스위트로 바뀌어 `deleted` 가 사라져야 한다.

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/components/common/EntityPageInfos/ManageButton/ManageButton.tsx

- 종류: 컴포넌트(공용)
- 역할: 엔티티 페이지의 관리 메뉴(복원, 이름 변경, 삭제 등)와 복원 확인 모달을 그린다.
- 입력: `deleted`, `canRestore`, `onRestoreEntity`, `canDelete`, `entityType`, `entityName` 등 (`ManageButton.interface.ts:18-50`).
- 동작: `deleted` 이면 복원 항목을 만들고 `canRestore` 로 툴팁과 클릭을 막는다. 모달에서 확인하면 `onRestoreEntity` 를 부르고 `true` 를 돌려받으면 모달을 닫는다.
- 출력: 메뉴 항목, 복원 모달.
- 이슈 관계: 컴포넌트 자체는 정상이다. 호출부가 props 를 안 넘겨 막힌다. 다른 엔티티도 같은 컴포넌트를 쓰므로 여기를 고치면 영향이 크다.

```tsx
175: {
176:   label: (
177:     <Tooltip
178:       excludeTriggerFromTabOrder
179:       isDisabled={canRestore}
180:       title={t(NO_PERMISSION_FOR_ACTION)}>
...
193:   onClick: () => {
194:     if (canRestore) {          // 문제 지점: canRestore 가 undefined 면 항상 거짓
195:       setShowReactiveModal(true);
196:     }
197:   },
```

```tsx
132: const handleRestore = async () => {
133:   try {
134:     setIsEntityRestoring(true);
135:     const isRestoreSuccessful = await onRestoreEntity?.();
136:     if (isRestoreSuccessful === true) {
137:       setShowReactiveModal(false);
```

### openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/TestSuiteDetailsPage.component.tsx

- 종류: 페이지 컴포넌트(기본 화면)
- 역할: 테스트 스위트 상세 화면. 헤더, 관리 버튼, 탭을 그린다.
- 입력: `useTestSuiteDetailsPage()` 반환값. `flags = getDerivedPermissionFlags(testSuitePermissions)` 로 이름 붙은 권한 플래그를 만든다 (241-244, `deleted` 인자 없음).
- 동작: `ManageButton` 에 `canDelete`, `deleted`, `editDisplayNamePermission` 등을 넘기고 복원 관련 props 는 넘기지 않는다.
- 이슈 관계: 고칠 곳 (462-475).

```tsx
462: <ManageButton
463:   isRecursiveDelete
464:   afterDeleteAction={afterDeleteAction}
465:   allowSoftDelete={false}
466:   canDelete={permissions.hasDeletePermission}
467:   deleted={testSuite?.deleted}
...
474:   onEditDisplayName={handleDisplayNameChange}
475: />                                  // canRestore, onRestoreEntity 없음
```

### openmetadata-ui/src/main/resources/ui/src/components/observability/TestSuiteDetail/TestSuiteDetail.tsx

- 종류: 페이지 컴포넌트(observability 화면)
- 역할: 번들 테스트 스위트 상세. 같은 훅과 같은 `ManageButton` 구성을 쓴다.
- 이슈 관계: 고칠 곳 (448-461). 위와 같은 누락.

```tsx
448: <ManageButton
449:   isRecursiveDelete
450:   afterDeleteAction={afterDeleteAction}
451:   allowSoftDelete={false}
452:   canDelete={permissions.hasDeletePermission}
453:   deleted={testSuite?.deleted}
...
460:   onEditDisplayName={handleDisplayNameChange}
461: />                                  // canRestore, onRestoreEntity 없음
```

### openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/hooks/useTestSuiteDetailsPage.tsx

- 종류: 훅(두 화면이 공유)
- 역할: 스위트 조회, 권한, 테스트 케이스 목록, 편집 핸들러를 한곳에서 제공한다.
- 입력: URL 의 스위트 FQN.
- 동작: `useEntityPermissions(ResourceEntity.TEST_SUITE, testSuiteFQN)` 로 `canEditAll` 등을 받아 `permissions` 를 만든다 (140-167). 스위트는 `useQuery` 로 조회하며 키가 `testSuiteQueryKey` 이다 (173-181). 수정 핸들러는 `queryClient.setQueryData(testSuiteQueryKey, response)` 로 캐시를 갱신한다 (예: 603-613).
- 출력: 반환 객체 (779-814). `handleRestore`, 복원 권한이 없다.
- 이슈 관계: 고칠 곳. 복원 핸들러와 복원 권한을 여기에 추가하면 두 화면이 함께 고쳐진다.

```tsx
153: const permissions = useMemo(() => {
154:   return {
155:     hasViewPermission: hasViewAccess,
156:     hasEditPermission: canEditAll,
...
159:     hasDeletePermission: testSuitePermissions?.Delete,
160:   };
```

`canEditAll`(`useEntityPermissions` 가 줌)은 이 훅에서 `deleted` 로 가리지 않으므로(145행, `deleted` 옵션 없음) 삭제된 스위트에서도 복원 권한 판단에 쓸 수 있다. 다만 `useEntityPermissions` 내부 구현은 읽지 않았다 (추정).

### openmetadata-ui/src/main/resources/ui/src/rest/testAPI.ts

- 종류: REST 클라이언트
- 역할: 테스트 케이스와 테스트 스위트 API 호출.
- 동작: `testSuiteUrl = '/dataQuality/testSuites'` (178). 복원은 테스트 케이스용만 있다.
- 이슈 관계: 고칠 곳. 테스트 스위트용 복원 함수를 추가해야 한다.

```ts
236: export const restoreTestCase = async (id: string) => {
237:   const response = await APIClient.put<
238:     RestoreRequestType,
239:     AxiosResponse<TestCase>
240:   >(`${testCaseUrl}/restore`, { id });
241:
242:   return response.data;
243: };
```

### openmetadata-ui/src/main/resources/ui/src/pages/IncidentManager/IncidentManagerDetailPage/useTestCaseDetailPage.tsx

- 종류: 훅(선례)
- 역할: 테스트 케이스 상세. 복원 권한과 복원 핸들러의 모범 구현.
- 이슈 관계: 수정 대상은 아니다. 같은 패턴(`canRestorePermission = canEditAll`, `handleRestore`)을 따르면 된다.

```tsx
180: const canRestorePermission = canEditAll;
...
343: const handleRestore = useCallback(async () => {
349:   const restoredTestCase = await restoreTestCase(testCase.id);
350:   setEntityDetails((prev) => keepFetchedOnlyFields(prev, restoredTestCase));
351:   showSuccessToast(t('server.restore-entity-success', { entity: ... }));
357:   return true;
358: } catch (error) { showErrorToast(error as AxiosError); return false; }
```

### openmetadata-ui/src/main/resources/ui/src/rest/queries/testSuiteQuery.ts

- 종류: React Query 키와 fetcher
- 역할: `testSuiteDetailsQueryKey(fqn)` 와 `testSuiteDetailsQueryFn(fqn)`. 스위트를 `fields: owners, domains, tests`, `include: Include.All` 로 조회한다 (38-51).
- 이슈 관계: 전제. 삭제된 스위트도 조회되기 때문에 화면이 `deleted` 상태로 열린다. 복원 후에는 이 키의 캐시를 갱신하거나 무효화해야 화면이 바뀐다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestSuiteResource.java

- 종류: REST 리소스
- 역할: `PUT /v1/dataQuality/testSuites/restore` 가 `restoreEntity(uriInfo, securityContext, restore.getId())` 를 호출해 복원된 `TestSuite` 를 돌려준다 (1068-1088).
- 이슈 관계: 전제. 서버 변경은 필요 없어 보인다. 복원 권한을 서버가 어떻게 검사하는지(`restoreEntity` 안)는 읽지 않았다 (추정).

## 추가로 확인할 점

- 복원 권한을 `canEditAll` 로 볼지(`useTestCaseDetailPage` 선례) 서버 `restoreEntity` 가 요구하는 권한과 맞는지는 서버 구현을 읽지 않아 확인하지 못했다.
- `useEntityPermissions` 내부가 `deleted` 와 상관없이 `canEditAll` 을 주는지는 직접 읽지 않았다. 호출부(`useTestSuiteDetailsPage.tsx:140-148`)에는 `deleted` 옵션이 없다.
- 복원 뒤 테스트 케이스 목록은 검색 인덱스를 거치므로, 목록 갱신이 필요한지(`refreshTestCasesUntilIndexed` 와 같은 처리) 확인이 필요하다 (추정).
- 번들 스위트(`basic === false`)가 아닌 기본(실행형) 스위트의 상세 화면이 따로 있는지는 확인하지 않았다.

## 참고 파일

- `openmetadata-ui/src/main/resources/ui/src/components/common/EntityPageInfos/ManageButton/ManageButton.tsx`: 복원 메뉴, `canRestore` 검사, 복원 확인 모달
- `openmetadata-ui/src/main/resources/ui/src/components/common/EntityPageInfos/ManageButton/ManageButton.interface.ts`: `canRestore`, `onRestoreEntity` props 정의
- `openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/TestSuiteDetailsPage.component.tsx`: 기본 상세 화면, `ManageButton` 호출부
- `openmetadata-ui/src/main/resources/ui/src/components/observability/TestSuiteDetail/TestSuiteDetail.tsx`: observability 상세 화면, `ManageButton` 호출부
- `openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/hooks/useTestSuiteDetailsPage.tsx`: 두 화면의 공용 훅
- `openmetadata-ui/src/main/resources/ui/src/rest/testAPI.ts`: `restoreTestCase`, `testSuiteUrl`, 스위트 API
- `openmetadata-ui/src/main/resources/ui/src/rest/queries/testSuiteQuery.ts`: 스위트 조회 키와 fetcher
- `openmetadata-ui/src/main/resources/ui/src/pages/IncidentManager/IncidentManagerDetailPage/useTestCaseDetailPage.tsx`: 복원 처리 선례
- `openmetadata-ui/src/main/resources/ui/src/utils/PermissionDerivation.ts`: `getDerivedPermissionFlags` (`canEditAll`)
- `openmetadata-service/src/main/java/org/openmetadata/service/resources/dqtests/TestSuiteResource.java`: 서버 복원 엔드포인트
- `openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/useTestSuiteDetailsPage.test.tsx`: 훅 테스트
- `openmetadata-ui/src/main/resources/ui/src/pages/TestSuiteDetailsPage/TestSuiteDetailsPage.test.tsx`: 기본 화면 테스트
- `openmetadata-ui/src/main/resources/ui/src/components/observability/TestSuiteDetail/TestSuiteDetail.test.tsx`: observability 화면 테스트
- `openmetadata-ui/src/main/resources/ui/src/rest/testAPI.test.ts`: REST 함수 테스트
