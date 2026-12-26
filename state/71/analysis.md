## 문제

프로필 > 멤버 화면의 CSV 가져오기(`MembersImportForm`)는 서버가 보내는 웹소켓 완료 메시지로 진행 표시를 끝낸다. 같은 사용자의 다른 CSV 작업이 `csvImportChannel` 로 메시지를 계속 보내는 상태에서, 이 가져오기의 완료 메시지가 요청 응답(`jobId`)보다 먼저 도착하고 그 뒤에 다른 작업의 메시지가 또 도착하면 화면이 끝나지 않는다. 서버에서는 가져오기가 끝났지만 화면은 스피너(`ProcessingBanner`)에 머물고 footer 버튼도 숨겨진다. 기대 동작은 다른 작업의 메시지가 섞여도 이 작업의 결과(미리보기, 성공, 실패)가 나오는 것이고, 다른 작업의 결과를 이 작업의 결과로 보여 주면 안 된다.

## 문제 원인

1. 서버는 웹소켓 메시지를 작업 id 가 아니라 **사용자 단위 채널**로 보낸다. `CsvImportExportJobHandler.sendMessage` 가 `sendToOne(userId, "csvImportChannel", ...)` 를 호출한다(`CsvImportExportJobHandler.java:495-508`). 그래서 같은 사용자의 모든 CSV 가져오기 메시지가 한 채널에 섞여 온다.
2. `MembersImportForm` 은 `jobId` 를 PUT 응답(`runImport` → `registerJob`)으로 받아서 `activeJobRef` 에 넣는다. 응답보다 웹소켓 메시지가 먼저 오면 `activeJobRef.current` 가 비어 있다.
3. 이 경우를 위한 버퍼 `pendingResponseRef` 는 **한 칸짜리**다. 핸들러가 jobId 를 비교하지 않고 `pendingResponseRef.current = response` 로 덮어쓴다(`MembersImportForm.tsx:664-670`). 처음에 버퍼에 이 작업의 COMPLETED 가 들어가도, 그 뒤에 도착한 다른 작업의 메시지가 그것을 덮어쓴다.
4. `registerJob` 은 버퍼에 있는 값이 지금 작업의 jobId 와 같을 때만 처리한다(`:595-599`). 덮어써진 뒤에는 다른 작업의 메시지가 버퍼에 남아 있어 조건이 거짓이다. 그러면 `processImportResponse` 가 호출되지 않는다. 이 작업의 COMPLETED 는 다시 오지 않는다. 그래서 `processingType` 이 해제되지 않아 `[증상 발생]` 으로 이어진다. 버퍼에 남은 다른 작업의 메시지도 지워지지 않는다.

1→3→4 는 이어진 단계다. 1(사용자 채널)은 서버 구조이고, 3(한 칸 버퍼)이 실제로 고칠 곳이다. 고칠 때 jobId 비교를 없애서 "아무 메시지나 현재 작업의 것으로" 처리하면 기대 결과의 두 번째 항목(다른 작업의 결과를 보여 주면 안 됨)을 어기게 된다. 버퍼는 jobId 별로 두어야 한다(추정: 예를 들어 `Map<jobId, response>` 로 보관하고 `registerJob` 이 자기 jobId 항목만 꺼내는 방식).

## 결과

사용자가 유효한 CSV 를 가져와도 화면이 결과를 보여 주지 못한다. 진행 표시가 계속 돌고 취소·확인 버튼이 사라져(`!isProcessing` 일 때만 footer 렌더, `:818`) 새로고침하거나 폼을 닫기 전에는 벗어날 수 없다. 서버에서는 가져오기(dry run 이 아닌 경우 데이터 변경)가 끝났는데도 사용자는 결과를 모른다.

## 모듈 관계

- `MembersPanel/MembersUsersTab/MembersTeamDetail` 등 멤버 화면 → `MembersImportForm`: 사용자·팀 가져오기 폼으로 렌더(추정, 호출 지점은 이번에 읽지 않음)
- `MembersImportForm` → `rest/teamsAPI.ts` (`importTeam`, `importUserInTeam`): `PUT /teams/name/{fqn}/importAsync`, `PUT /users/importAsync` 로 `{ jobId, message }` 를 받는다. 응답은 웹소켓 메시지보다 늦을 수 있다
- `MembersImportForm` → `context/WebSocketProvider` (`useWebSocketConnector`): `socket` 을 받아 `csvImportChannel` 에 핸들러를 등록한다
- `MembersImportForm` [이슈 지점]: 핸들러(`:659-676`)의 한 칸 버퍼 `pendingResponseRef` 와 `registerJob`(`:591-602`)
- `MembersImportForm` → `rest/csvAPI.ts` (`resolveCsvImportResult`): COMPLETED 때 `GET /csvAsyncJobs/{jobId}/import-result` 로 결과를 가져온다
- `CsvImportExportJobHandler` (서버) → `WebSocketManager.sendToOne`: 사용자 id 로 `csvImportChannel` 에 `CSVImportMessage` 를 보낸다
- `CsvJobsTray` → 같은 `csvImportChannel`: 앱 전체에서 구독해 목록을 갱신한다(다른 가져오기 메시지 발생원이 아니라 같은 채널의 다른 구독자)
- `BulkEntityImportPage`, `EntityImport.component.tsx`: 같은 채널을 쓰는 다른 가져오기 화면. 같은 사용자가 여기서 가져오기를 돌리면 "다른 작업의 메시지" 가 된다

## 동작 흐름

1. 사용자가 다른 화면(`BulkEntityImportPage` 등)에서 CSV 가져오기를 시작해 `csvImportChannel` 로 진행 메시지가 계속 온다.
2. 멤버 화면에서 CSV 를 선택하고 Next(미리보기)를 누르면 `handleStartPreview` 가 `setProcessingType('preview')`, `setActiveJob({})` 를 호출하고 `runImport` 를 `await` 한다. 이때 `activeJobRef.current` 는 비어 있다.
3. 작은 CSV 라서 서버가 먼저 끝내고 이 작업의 `COMPLETED` 메시지를 보낸다. 핸들러가 `job` 이 없어 `pendingResponseRef.current` 에 저장한다.
4. 응답이 오기 전에 다른 작업의 메시지(예: `IN_PROGRESS`)가 도착한다. 핸들러가 다시 `job` 이 없다고 보고 `pendingResponseRef.current` 를 **덮어쓴다**. 이 작업의 COMPLETED 가 사라진다.
5. 요청 응답이 도착해 `registerJob` 이 `activeJobRef.current` 를 설정하고 `setActiveJob({ jobId })` 를 호출한다.
6. `registerJob` 이 버퍼를 보니 `buffered.jobId`(다른 작업) !== `job.jobId` 라서 아무것도 처리하지 않는다. 버퍼도 비우지 않는다.
7. 이 작업의 메시지는 더 오지 않는다. 이후 도착하는 메시지는 jobId 가 달라 `:672` 에서 무시된다. `processingType` 이 `'preview'` 로 남는다 → `ProcessingBanner` 계속 표시, footer 숨김. **[증상 발생]**

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members/MembersImportForm.tsx

- 종류: React 컴포넌트(`MembersImportForm`, props `fqn`, `importType`, `onClose`)
- 역할: 멤버 화면의 사용자·팀 CSV 가져오기 3단계 마법사(업로드 → 미리보기 → 가져오기)와 진행 표시를 그린다.
- 입력: 사용자가 고른 CSV(`selectedFile`), `importAsync` 응답 `{ jobId }`, `csvImportChannel` 웹소켓 메시지(`CSVImportAsyncWebsocketResponse`)
- 동작: 시작 시 `processingType` 을 설정하고 요청을 보낸다. 응답이 오면 `registerJob` 이 `activeJobRef` 에 jobId 를 기록한다. 웹소켓 핸들러는 `activeJobRef` 의 jobId 와 같은 메시지만 `processImportResponse` 로 보낸다. COMPLETED 면 `resolveCsvImportResult` 로 결과를 얻어 `setCsvImportResult`, `setProcessingType(undefined)`, 단계 이동까지 한다.
- 출력: `ProcessingBanner`(처리 중), `PreviewContent`, `SuccessContent`, `AbortCard`, `ImportFooter`
- 이슈 관계: **고칠 곳.** 응답보다 빨리 온 메시지를 보관하는 한 칸 버퍼가 다른 작업의 메시지로 덮어써진다.

```
477  // A fast CSV can emit COMPLETED on the socket before `runImport` resolves and
478  // registers activeJobRef. Buffer that early response (single slot — only one
479  // import runs at a time) so the start handler can drain it once the id is known.
480  const pendingResponseRef = useRef<CSVImportAsyncWebsocketResponse>();
...
591  const registerJob = useCallback(
592    (job: CSVImportJobType) => {
593      activeJobRef.current = job;
594      setActiveJob({ jobId: job.jobId });
595      const buffered = pendingResponseRef.current;
596      if (buffered && buffered.jobId === job.jobId) {   // 덮어써졌다면 거짓
597        pendingResponseRef.current = undefined;
598        void processImportResponse(buffered, job);
599      }
...
664      const job = activeJobRef.current;
665      if (!job) {
668        pendingResponseRef.current = response;           // 다른 작업 메시지도 덮어씀
669
670        return;
671      }
672      if (response.jobId !== job.jobId) {
673        return;
```

(위 코드는 `:477-480`, `:591-599`, `:664-673` 을 줄여 이은 것이다. 주석과 줄 번호는 원본 그대로.) 코드 주석의 "only one import runs at a time" 가정이 같은 사용자의 다른 화면 가져오기 때문에 깨진다.

### openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members/MembersImportForm.test.tsx

- 종류: Jest 테스트
- 역할: `mockSocket.on/off` 로 핸들러를 잡아 `emitCsvImportChannel` 로 메시지를 흘려 넣고 FAILED, 완료, 다른 jobId 무시(`:269`) 등을 검증한다.
- 이슈 관계: 응답 전 COMPLETED 후 다른 jobId 메시지가 오는 경우 테스트를 여기에 추가해야 한다. 단 `importUserInTeam` mock 이 즉시 resolve 되므로(`:42-43`) 지연되는 promise 로 바꾸어야 순서를 만들 수 있다.

### openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members/Members.types.ts

- 종류: 타입 정의
- 역할: `ActiveJob { jobId?, status? }`(`:141-144`), `MembersImportFormProps` 등. 버퍼 타입을 바꾸더라도 이 파일은 보통 건드리지 않는다(`pendingResponseRef` 는 컴포넌트 안 ref).

### openmetadata-ui/src/main/resources/ui/src/interface/entity/csv.interface.ts

- 종류: 타입 정의
- 역할: 웹소켓 메시지 `CSVImportAsyncWebsocketResponse { jobId, status: 'COMPLETED'|'FAILED'|'STARTED'|'IN_PROGRESS', result?, error? ... }`(`:26-34`)와 작업 `CSVImportJobType`(`:39-44`). 메시지에는 `jobId` 가 항상 있으므로 jobId 별 버퍼가 가능하다.
- 이슈 관계: 전제가 되는 계약.

### openmetadata-ui/src/main/resources/ui/src/rest/csvAPI.ts

- 종류: REST 클라이언트
- 역할: `resolveCsvImportResult(jobId, inlineResult)`(`:154-163`)는 COMPLETED 프레임에 결과가 없으면 `/csvAsyncJobs/{jobId}/import-result` 를 조회한다.
- 이슈 관계: 버퍼에서 꺼낸 메시지를 처리할 때 호출된다. 이번 증상의 원인은 아니다.

### openmetadata-ui/src/main/resources/ui/src/rest/teamsAPI.ts

- 종류: REST 클라이언트
- 역할: `importTeam`(`:129-146`), `importUserInTeam`(`:148-166`)가 `{ jobId, message }` 를 돌려준다. 이 응답이 웹소켓 메시지보다 늦게 도착할 수 있다는 점이 경쟁 조건의 전제다.

### openmetadata-service/src/main/java/org/openmetadata/service/csv/CsvImportExportJobHandler.java

- 종류: 서버 백그라운드 작업 핸들러
- 역할: CSV 가져오기·내보내기를 실행하고 상태를 `WebSocketManager.sendToOne(userId, "csvImportChannel", ...)` 로 보낸다(`:495-508`, 실패 `:472-482`).
- 이슈 관계: 전제. 채널이 사용자 단위라 다른 작업의 메시지가 섞인다. 서버 변경은 필요하지 않다고 본다(추정).

### openmetadata-ui/src/main/resources/ui/src/components/common/EntityImport/CsvJobsTray/CsvJobsTray.component.tsx

- 종류: 컴포넌트
- 역할: `csvImportChannel` 을 구독해 `fetchJobs` 로 작업 목록을 갱신한다(`:289-293`). `MembersImportForm` 이 `socket.off(channel)` 를 인자 없이 부르지 않고 같은 핸들러만 해제하는 이유가 이것이다.
- 이슈 관계: 직접 고칠 곳 아님.

## 추가로 확인할 점

- `BulkEntityImportPage.tsx:1368-1380`, `EntityImport.component.tsx:218-230` 은 `socket.off(CSV_IMPORT_CHANNEL)` 를 인자 없이 호출한다. 이 화면들이 같은 문제를 갖는지, 이번 이슈 범위인지는 확인하지 않았다.
- 같은 사용자 안에서 이 폼이 연속으로 쓰일 때 `activeJobRef` 가 `undefined` 가 되면(`:543`, `:570`, `:584`) 이전 작업의 늦은 메시지가 다시 버퍼에 남는다. 버퍼를 jobId 별로 두면 영향이 없지만 정리(상한, 비우기)는 필요할 수 있다.
- `WebSocketProvider` 와 `MembersImportForm` 의 호출 지점(`MembersUsersTab`/`MembersTeamDetail` 등)은 직접 읽지 않았다.
- 실제 앱에서 이 경쟁을 재현해 보지는 않았고 코드 흐름과 테스트 구조로만 확인했다.

## 참고 파일

- openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members/MembersImportForm.tsx: 가져오기 폼과 웹소켓 버퍼(이슈 지점)
- openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members/MembersImportForm.test.tsx: 폼 단위 테스트
- openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/members/Members.types.ts: `ActiveJob`, 폼 props 타입
- openmetadata-ui/src/main/resources/ui/src/interface/entity/csv.interface.ts: 웹소켓 메시지와 작업 타입
- openmetadata-ui/src/main/resources/ui/src/rest/csvAPI.ts: `resolveCsvImportResult`
- openmetadata-ui/src/main/resources/ui/src/rest/teamsAPI.ts: `importTeam`, `importUserInTeam`
- openmetadata-service/src/main/java/org/openmetadata/service/csv/CsvImportExportJobHandler.java: 서버가 `csvImportChannel` 로 메시지를 보내는 곳
- openmetadata-ui/src/main/resources/ui/src/components/common/EntityImport/CsvJobsTray/CsvJobsTray.component.tsx: 같은 채널의 다른 구독자
- openmetadata-ui/src/main/resources/ui/src/pages/EntityImport/BulkEntityImportPage/BulkEntityImportPage.tsx: 같은 채널을 쓰는 다른 가져오기 화면
