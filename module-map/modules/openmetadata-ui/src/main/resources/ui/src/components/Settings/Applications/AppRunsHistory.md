# openmetadata-ui/src/main/resources/ui/src/components/Settings/Applications/AppRunsHistory

애플리케이션 실행 이력 표. AppRunsHistory 컴포넌트가 AppRunRecordWithId 목록을 조회해 상태와 실행 시간을 보여 준다.

## AppRunsHistory.component.tsx
- 이 파일을 씀 (3): ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx
- 이 파일이 씀 (30): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ClockRewind.tsx, Settings01.tsx; ui:components/Modals/StopScheduleRun/ StopScheduleRunModal.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLogsViewer/ AppLogsViewer.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/FormBuilderV1/ FormBuilderV1.tsx; ui:components/common/LogViewerModal/ LogViewerModal.component.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/common/StatusBadge/ StatusBadge.component.tsx, StatusBadge.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/WebSocketProvider/ WebSocketProvider.tsx; ui:hooks/ useFqn.ts, useLogsModal.tsx; ui:hooks/paging/ usePaging.ts; ui:rest/ applicationAPI.ts; ui:utils/ ApplicationUtils.tsx, EntityNameUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/applications/ app.json, appRunRecord.json; schema:type/ paging.json

## AppRunsHistory.interface.ts
- 이 파일을 씀 (4): ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx, AppScheduleProps.interface.ts; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx
- 이 파일이 씀 (1): ui-core:components/application/table/ table.tsx
- 쓰는 스키마 (2): schema:entity/applications/ app.json, appRunRecord.json
