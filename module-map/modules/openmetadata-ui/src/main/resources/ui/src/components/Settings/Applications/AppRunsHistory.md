# openmetadata-ui/src/main/resources/ui/src/components/Settings/Applications/AppRunsHistory

애플리케이션 실행 이력 표. AppRunsHistory 컴포넌트가 AppRunRecordWithId 목록을 조회해 상태와 실행 시간을 보여 준다.

## AppRunsHistory.component.tsx
- 이 파일을 씀 (2): ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx
- 이 파일이 씀 (24): ui:components/Modals/StopScheduleRun/ StopScheduleRunModal.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLogsViewer/ AppLogsViewer.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.interface.ts; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/FormBuilder/ FormBuilder.tsx; ui:components/common/LogViewerModal/ LogViewerModal.component.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/StatusBadge/ StatusBadge.component.tsx, StatusBadge.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:enums/ service.enum.ts; ui:hooks/ useFqn.ts, useLogsModal.tsx; ui:hooks/paging/ usePaging.ts; ui:rest/ applicationAPI.ts; ui:utils/ ApplicationUtils.tsx, EntityNameUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/applications/ app.json, appRunRecord.json; schema:type/ paging.json

## AppRunsHistory.interface.ts
- 이 파일을 씀 (2): ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appRunRecord.json
