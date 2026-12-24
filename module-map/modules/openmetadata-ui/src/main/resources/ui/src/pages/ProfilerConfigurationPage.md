# openmetadata-ui/src/main/resources/ui/src/pages/ProfilerConfigurationPage

프로파일러 설정 페이지. ProfilerConfigurationPage 가 데이터 타입별 메트릭 설정을 편집하고, utils 의 getProfilerConfigurationValues, getProfilerConfigurationPayload 가 폼 값과 요청 본문을 변환한다.

## ProfilerConfigurationClassBase.ts
- 이 파일을 씀 (6): ui:components/Settings/Services/Ingestion/IngestionWorkflowForm/ IngestionWorkflowForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts, ProfilerSettings.tsx, ProfilerSettingsForm.tsx; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationPage.tsx; ui:utils/ IngestionWorkflowUtils.ts
- 이 파일이 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts
- 쓰는 스키마 (1): schema:entity/services/ databaseService.json

## ProfilerConfigurationPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (26): ui-core:components/application/accordion/ accordion.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, XClose.tsx; ui:components/Database/Profiler/TableProfiler/ProfilerSettingsModal/ ProfilerColumnSelect.tsx, ProfilerMetricSelect.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts, Learning.constants.ts; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationClassBase.ts, ProfilerConfigurationPage.utils.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (2): schema:configuration/ profilerConfiguration.json; schema:settings/ settings.json

## ProfilerConfigurationPage.utils.ts
- 이 파일을 씀 (1): ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationPage.tsx
- 이 파일이 씀 (2): ui-core:components/application/form-field/ form-field.types.ts; ui:constants/ profiler.constant.ts
- 쓰는 스키마 (2): schema:configuration/ profilerConfiguration.json; schema:settings/ settings.json
