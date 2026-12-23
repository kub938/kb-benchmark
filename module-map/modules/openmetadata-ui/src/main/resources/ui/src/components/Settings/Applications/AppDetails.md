# openmetadata-ui/src/main/resources/ui/src/components/Settings/Applications/AppDetails

애플리케이션 상세 화면. AppDetails 컴포넌트가 앱 정보, 스케줄, 실행 이력 탭을 구성하고 ApplicationsClassBase 가 앱별 설정을 제공한다.

## AppDetails.component.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (27): ui:components/Modals/ConfirmationModal/ ConfirmationModal.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.interface.ts, ApplicationsClassBase.ts; ui:components/Settings/Applications/AppLiveIndexing/ AppLiveIndexing.component.tsx; ui:components/Settings/Applications/AppLogo/ AppLogo.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.interface.ts; ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/TabsLabel/ TabsLabel.component.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts, useFqn.ts; ui:rest/ applicationAPI.ts; ui:utils/ ApplicationUtils.tsx, EntityNameUtils.ts, JSONSchemaFormUtils.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/applications/ app.json; schema:type/ include.json

## AppDetails.interface.ts
- 이 파일을 씀 (2): ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:rest/ applicationAPI.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## ApplicationsClassBase.ts
- 이 파일을 씀 (10): ui:components/AppContainer/ AppContainer.tsx; ui:components/Settings/Applications/AppDetails/ AppDetails.component.tsx; ui:components/Settings/Applications/AppLogo/ AppLogo.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/Settings/Applications/AppSchedule/ AppSchedule.component.tsx; ui:components/Settings/Applications/ApplicationConfiguration/ ApplicationConfiguration.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/Settings/Applications/MarketPlaceAppDetails/ MarketPlaceAppDetails.component.tsx; ui:components/Settings/Applications/McpApplicationConfiguration/ McpApplicationConfiguration.tsx; ui:pages/AppInstall/ AppInstall.component.tsx
- 이 파일이 씀 (4): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Settings/Applications/ApplicationConfiguration/ ApplicationConfiguration.tsx; ui:components/Settings/Applications/plugins/ AppPlugin.ts; ui:utils/ CronExpressionUtils.ts
- 쓰는 스키마 (1): schema:entity/applications/ app.json
