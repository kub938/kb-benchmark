# openmetadata-ui/src/main/resources/ui/src/components/AuditLog

감사 로그(Audit Log) 화면. AuditLogList 가 로그 항목 목록을, AuditLogFilters 가 사용자, 엔티티, 기간 등의 필터를 보여 준다.

## AuditLogFilters.component.tsx
- 이 파일을 씀 (2): ui:components/AuditLog/ index.ts; ui:pages/AuditLogsPage/ AuditLogsPage.tsx
- 이 파일이 씀 (18): ui-core:components/base/box/ box.tsx; ui:components/AuditLog/ AuditLogFilters.interface.ts; ui:components/SearchDropdown/ SearchDropdown.interface.ts; ui:components/common/DatePickerMenu/ DatePickerMenu.component.tsx; ui:components/common/FilterSelectDropdown/ FilterSelectDropdown.tsx; ui:constants/ auditLog.constant.ts; ui:enums/ search.enum.ts; ui:rest/ searchAPI.ts; ui:types/ auditLogs.interface.ts; ui:utils/ APIUtils.ts, AuditLogUtils.ts, DatePickerMenuUtils.tsx, EntityIconUtils.tsx, EntityNameUtils.ts, ExplorePureUtils.ts, SearchClassBase.ts, SearchPureUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## AuditLogFilters.interface.ts
- 이 파일을 씀 (2): ui:components/AuditLog/ AuditLogFilters.component.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogFilters.tsx
- 이 파일이 씀 (1): ui:types/ auditLogs.interface.ts

## AuditLogList.component.tsx
- 이 파일을 씀 (3): ui:components/AuditLog/ index.ts; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogsPanel.tsx; ui:pages/AuditLogsPage/ AuditLogsPage.tsx
- 이 파일이 씀 (19): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ NoSearch.tsx; ui:components/AuditLog/ AuditLogList.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:enums/ entity.enum.ts; ui:utils/ BlockEditorPureUtils.ts, EntityLinkUtils.ts, EntityNameUtils.ts, Fqn.ts, RouterUtils.ts, SettingsModalLinkUtils.ts, StringUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:type/ changeEvent.json

## AuditLogList.interface.ts
- 이 파일을 씀 (1): ui:components/AuditLog/ AuditLogList.component.tsx
- 이 파일이 씀 (1): ui:types/ auditLogs.interface.ts

## index.ts
- 이 파일이 씀 (2): ui:components/AuditLog/ AuditLogFilters.component.tsx, AuditLogList.component.tsx
