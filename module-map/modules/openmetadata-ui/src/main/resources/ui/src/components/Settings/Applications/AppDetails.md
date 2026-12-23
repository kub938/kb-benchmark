# openmetadata-ui/src/main/resources/ui/src/components/Settings/Applications/AppDetails

애플리케이션 상세 화면. AppDetails 가 설정, 스케줄, 최근 실행, 라이브 인덱싱 탭을 그리고 ApplicationsClassBase 가 앱 로고와 스키마를 로드한다.

## AppDetails.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (29): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui:components/Modals/ConfirmationModal/ ConfirmationModal.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.interface.ts, ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLiveIndexing/ AppLiveIndexing.component.tsx; ui:components/Settings/Applications/AppLogo/ AppLogo.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.interface.ts; ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts, useFqn.ts; ui:rest/ applicationAPI.ts; ui:utils/ ApplicationUtils.tsx, EntityNameUtils.ts, JSONSchemaFormUtils.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/applications/ app.json; schema:type/ include.json

## AppDetails.interface.ts
- 이 파일을 씀 (1): ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx
- 이 파일이 씀 (1): ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/applications/ app.json

## ApplicationsClassBase.assets.ts
- 이 파일을 씀 (1): ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.ts

## ApplicationsClassBase.ts
- 이 파일을 씀 (11): ui:components/AppContainer/ AppContainer.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx, AppDetails.interface.ts; ui:components/Settings/Applications/AppLogo/ AppLogo.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Applications/ApplicationConfiguration/ ApplicationConfiguration.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.component.tsx; ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx; ui:pages/AppInstall/ AppInstall.component.tsx
- 이 파일이 씀 (8): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Settings/Applications/AppDetails/ ApplicationsClassBase.assets.ts; ui:components/Settings/Applications/ApplicationConfiguration/ ApplicationConfiguration.tsx; ui:components/Settings/Applications/plugins/ AppPlugin.ts; ui:constants/ explore.constants.ts; ui:rest/ searchAPI.ts; ui:utils/ CronExpressionUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/applications/ app.json
