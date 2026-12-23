# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/applications

프로필 모달의 Applications 탭. 설치된 앱 목록(ApplicationsList), 마켓플레이스, 앱 설치(AppInstall), 상세와 설정 폼(AppConfigForm), 활성화·삭제 상태 판단을 맡는다.

## AppConfigForm.tsx
- 이 파일을 씀 (3): ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppInstall.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ field-doc-context.tsx, field-doc-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Hint.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/common/FormBuilderV1/ FormBuilderV1.tsx, formBuilderV1LabelUtils.ts; ui:components/common/FormBuilderV1/templates/ CoreFieldTemplate.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppFooter.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ useFormFieldDocs.ts; ui:utils/ JSONSchemaFormUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/applications/ app.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## AppDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (37): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Clock.tsx, GridView.tsx, LinkExternal01.tsx, RefreshCcw01.tsx, SlashCircle01.tsx, Trash01.tsx, User01.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLiveIndexing/ AppLiveIndexing.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx; ui:components/Settings/Applications/plugins/ AppPlugin.ts; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, Applications.types.ts, Applications.utils.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ ConfirmDialog.tsx; ui:constants/ explore.constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ authHooks.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ applicationAPI.ts; ui:utils/ ApplicationUtils.tsx, EntityNameUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/applications/ app.json; schema:entity/policies/accessControl/ resourcePermission.json; schema:type/ include.json

## AppFooter.tsx
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppInstall.tsx, ApplicationsPanel.tsx
- 이 파일이 씀 (1): ui-core:components/base/box/ box.tsx

## AppInstall.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (29): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/progress-steps/ progress-steps.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, Clock.tsx, GridView.tsx, User01.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/Settings/Services/AddIngestion/Steps/ ScheduleInterval.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppConfigForm.tsx, AppFooter.tsx, Applications.types.ts, Applications.utils.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ applicationAPI.ts, applicationMarketPlaceAPI.ts; ui:utils/ CronExpressionUtils.ts, EntityNameUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## ApplicationCard.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsList.tsx, MarketplaceList.tsx
- 이 파일이 씀 (8): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:utils/ BlockEditorPureUtils.ts

## Applications.types.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppInstall.tsx, Applications.utils.ts, ApplicationsList.tsx, ApplicationsPanel.tsx, MarketplaceAppDetail.tsx, MarketplaceList.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx

## Applications.utils.ts
- 이 파일을 씀 (5): ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppInstall.tsx, ApplicationsList.tsx, ApplicationsPanel.tsx, MarketplaceAppDetail.tsx
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/applications/ Applications.types.ts; ui:utils/ ApplicationUtils.tsx
- 쓰는 스키마 (4): schema:entity/ type.json; schema:entity/applications/ app.json, createAppRequest.json; schema:entity/applications/marketplace/ appMarketPlaceDefinition.json

## ApplicationsList.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx, MarketplaceList.tsx
- 이 파일이 씀 (18): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ GridView.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationCard.tsx, Applications.types.ts, Applications.utils.ts; ui:constants/ constants.ts; ui:hoc/ LimitWrapper.tsx; ui:hooks/ authHooks.ts, useCursorPagedList.ts; ui:rest/ applicationAPI.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:type/ include.json

## ApplicationsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (16): ui-core:components/application/breadcrumbs/ breadcrumbs.tsx; ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:icons/ GridView.tsx, Lock01.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ AppDetail.tsx, AppFooter.tsx, AppInstall.tsx, Applications.types.ts, Applications.utils.ts, ApplicationsList.tsx, MarketplaceAppDetail.tsx, MarketplaceList.tsx; ui:hooks/ authHooks.ts, useSettingsHash.ts

## MarketplaceAppDetail.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (23): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckVerified01.tsx, Download01.tsx, GridView.tsx, LinkExternal01.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts; ui:components/common/RichTextEditor/ RichTextEditorPreviewerV1.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ Applications.types.ts, Applications.utils.ts; ui:enums/ entity.enum.ts; ui:rest/ applicationAPI.ts, applicationMarketPlaceAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (2): schema:entity/applications/marketplace/ appMarketPlaceDefinition.json; schema:type/ include.json

## MarketplaceList.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationsPanel.tsx
- 이 파일이 씀 (11): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ GridView.tsx; ui:components/discovery/personal-space/Profile/tabs/applications/ ApplicationCard.tsx, Applications.types.ts, ApplicationsList.tsx; ui:hooks/ useCursorPagedList.ts; ui:rest/ applicationMarketPlaceAPI.ts; ui:utils/ EntityNameUtils.ts
