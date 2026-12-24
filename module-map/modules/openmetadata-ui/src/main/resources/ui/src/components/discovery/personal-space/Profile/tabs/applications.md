# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/applications

프로필 설정의 애플리케이션 탭. ApplicationsPanel 목록, 마켓플레이스, AppInstall 설치, AppDetail 상세, 스케줄 편집, AppConfigForm 과 McpConfigForm 설정 폼을 다룬다.

## AppConfigForm.tsx
- 이 파일을 씀 (4): ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppInstall.tsx, McpConfigForm.tsx
- 이 파일이 씀 (17): ui-core:components/application/form-field/ field-doc-context.tsx, field-doc-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Hint.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/common/FormBuilderV1/ FormBuilderV1.tsx, formBuilderV1LabelUtils.ts; ui:components/common/FormBuilderV1/templates/ CoreFieldTemplate.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppFooter.tsx; ui:hooks/ useFormFieldDocs.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:utils/ JSONSchemaFormUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## AppDetail.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx

## AppDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (45): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Clock.tsx, GridView.tsx, LinkExternal01.tsx, RefreshCcw01.tsx, SlashCircle01.tsx, Trash01.tsx, User01.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLiveIndexing/ AppLiveIndexing.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx, AppRunsHistory.interface.ts; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/plugins/ AppPlugin.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppDetail.constants.ts, AppScheduleEdit.tsx, Applications.types.ts, Applications.utils.ts, McpConfigForm.tsx; ui:components/platform/settings/mcp/McpClientsTable/ McpClientsTable.tsx; ui:components/platform/settings/mcp/McpConnectionsTable/ McpConnectionsTable.tsx; ui:constants/ constants.ts, explore.constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ applicationAPI.ts; ui:utils/ ApplicationUtils.tsx, EntityNameUtils.ts, StringUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/applications/ app.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ include.json

## AppFooter.tsx
- 이 파일을 씀 (5): ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppInstall.tsx, AppScheduleEdit.tsx, ApplicationsList.tsx, ApplicationsPanel.tsx
- 이 파일이 씀 (1): ui-core:components/base/box/ box.tsx

## AppInstall.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (30): ui-core:components/application/progress-steps/ progress-steps.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, Clock.tsx, GridView.tsx, User01.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppFooter.tsx, Applications.types.ts, Applications.utils.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ applicationAPI.ts, applicationMarketPlaceAPI.ts; ui:utils/ CronExpressionUtils.ts, EntityNameUtils.ts, StringUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## AppScheduleEdit.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/Settings/Applications/AppSchedule/ useAppScheduleOptions.ts; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppFooter.tsx, Applications.types.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:utils/ ApplicationUtils.tsx

## ApplicationCard.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsList.tsx, MarketplaceList.tsx
- 이 파일이 씀 (8): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:utils/ BlockEditorPureUtils.ts

## Applications.types.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppInstall.tsx, AppScheduleEdit.tsx, Applications.utils.ts, ApplicationsList.tsx, ApplicationsPanel.tsx, MarketplaceAppDetail.tsx, MarketplaceList.tsx, McpConfigForm.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:utils/ SettingsHistory.utils.ts
- 쓰는 스키마 (1): schema:entity/applications/ app.json

## Applications.utils.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppInstall.tsx, ApplicationsList.tsx, ApplicationsPanel.tsx, MarketplaceAppDetail.tsx; ui:utils/ SettingsModalLinkUtils.ts
- 이 파일이 씀 (4): ui:components/discovery/personal-space/Profile/tabs/applications/ Applications.types.ts; ui:utils/ ApplicationUtils.tsx, SettingsHashUtils.ts, StringUtils.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/applications/ app.json, createAppRequest.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## ApplicationsList.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx, MarketplaceList.tsx
- 이 파일이 씀 (19): ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ GridView.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppFooter.tsx, ApplicationCard.tsx, Applications.types.ts, Applications.utils.ts; ui:constants/ constants.ts; ui:hoc/ LimitWrapper.tsx; ui:hooks/ authHooks.ts, useCursorPagedList.ts; ui:rest/ applicationAPI.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:type/ include.json

## ApplicationsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (17): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ GridView.tsx, Lock01.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppFooter.tsx, AppInstall.tsx, Applications.types.ts, Applications.utils.ts, ApplicationsList.tsx, MarketplaceAppDetail.tsx, MarketplaceList.tsx; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:utils/ SettingsHistory.utils.ts

## MarketplaceAppDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (23): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckVerified01.tsx, Download01.tsx, GridView.tsx, LinkExternal01.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ Applications.types.ts, Applications.utils.ts; ui:enums/ entity.enum.ts; ui:rest/ applicationAPI.ts, applicationMarketPlaceAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:type/ include.json

## MarketplaceList.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ GridView.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationCard.tsx, Applications.types.ts, ApplicationsList.tsx; ui:constants/ constants.ts; ui:hooks/ useCursorPagedList.ts; ui:rest/ applicationMarketPlaceAPI.ts; ui:utils/ EntityNameUtils.ts

## McpConfigForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui:components/Settings/Applications/McpApplicationConfiguration/ useMcpConfiguration.ts; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, Applications.types.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx
