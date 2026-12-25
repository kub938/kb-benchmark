# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/platform-settings

플랫폼 설정 페이지. 이메일, 로그인, 테마, 로고, 시간 형식, 프로파일러, 데이터 품질 차원, 리니지, 테이블 스키마, 학습 리소스, 헬스 체크 설정의 조회 화면과 편집 폼을 담는다.

## AppModeSettings.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettingsForm.tsx, PlatformSettingsPanel.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts, PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, useDeploymentManagedFields.ts, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:api/configuration/ appConfiguration.json; schema:settings/ settings.json

## AppModeSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (14): ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui:components/AppModeSwitcher/ ClassicDeprecationNotice.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, PlatformSettings.constants.ts, PlatformSettings.types.ts, SettingsFormLayout.tsx, useDeploymentManagedFields.ts, useSettingsFetch.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/configuration/ appConfiguration.json; schema:settings/ settings.json

## BrandUrlSettings.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ BrandUrlSettingsForm.tsx, PlatformSettingsPanel.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts, PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, useDeploymentManagedFields.ts, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:configuration/ openMetadataBaseUrlConfiguration.json; schema:settings/ settings.json

## BrandUrlSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ BrandUrlSettings.tsx, PlatformSettings.constants.ts, PlatformSettings.types.ts, SettingsFormLayout.tsx, useDeploymentManagedFields.ts, useSettingsFetch.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:hooks/ useFormFieldDocs.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ CustomProperty.utils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## DataAssetRulesSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ FileCheck02.tsx; ui:components/DataAssetRules/ DataAssetRules.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ SettingsFormLayout.tsx
- 쓰는 스키마 (1): schema:settings/ settings.json

## DataQualitySettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (18): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ DataQuality.tsx, Plus.tsx, Search.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ DataQualitySettings.utils.ts, DimensionCells.tsx, PlatformSettings.types.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:constants/ constants.ts; ui:rest/ dataQualityDimensionAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## DataQualitySettings.utils.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ DataQualitySettings.tsx
- 이 파일이 씀 (2): ui:constants/ constants.ts; ui:rest/ dataQualityDimensionAPI.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## DimensionCells.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ DataQualitySettings.tsx
- 이 파일이 씀 (9): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:constants/ DataQualityDimension.constants.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## DimensionSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (12): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:constants/ DataQualityDimension.constants.ts, constants.ts; ui:rest/ dataQualityDimensionAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:tests/ dataQualityDimension.json

## EmailSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (19): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:icons/ Edit01.tsx, Mail01.tsx, Plus.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, TestEmailPopover.tsx, useDeploymentManagedFields.ts, useSettingsFetch.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:constants/ EmailConfig.constants.ts; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:email/ smtpSettings.json; schema:settings/ settings.json

## EmailSettingsForm.tsx
- 이 파일을 씀 (2): ui:components/Settings/Email/EmailConfigForm/ EmailConfigForm.component.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (16): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingsFormLayout.tsx, useDeploymentManagedFields.ts, useSettingsFetch.ts; ui:components/platform/settings/SettingsSourceBanner/ SettingsSourceBanner.tsx; ui:constants/ EmailConfig.constants.ts, Secrets.constants.ts, regex.constants.ts; ui:hooks/ useFormFieldDocs.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/platform/ settingsSource.utils.ts
- 쓰는 스키마 (2): schema:email/ smtpSettings.json; schema:settings/ settings.json

## HealthCheckCard.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ HealthCheckSettings.tsx
- 이 파일이 씀 (11): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle.tsx, ChevronDown.tsx, ChevronUp.tsx, InfoCircle.tsx, XCircle.tsx; ui:components/common/CopyButton/ CopyButton.tsx
- 쓰는 스키마 (1): schema:system/ validationResponse.json

## HealthCheckSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (10): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ RefreshCw01.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ HealthCheckCard.tsx, PlatformSettings.types.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:rest/ miscAPI.ts
- 쓰는 스키마 (1): schema:system/ validationResponse.json

## HexColorField.tsx
- 이 파일을 씀 (2): ui:components/Settings/ArchitectureLayersEditor/ ArchitectureLayersEditor.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ ThemeSettingsForm.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui-core:components/base/input/ input.tsx; ui:constants/ regex.constants.ts

## LearningResourceSettings.utils.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LearningResourceSettingsForm.tsx, LearningResourcesSettings.tsx, useLearningResourceFields.tsx; ui:pages/LearningResourcesPage/ LearningResourceForm.component.tsx
- 이 파일이 씀 (3): ui:constants/ Learning.constants.ts, constants.ts; ui:rest/ learningResourceAPI.ts
- 쓰는 스키마 (1): schema:type/ personaPreferences.json

## LearningResourceSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (9): ui-core:components/application/form-field/ form-field.tsx; ui-core:components/base/box/ box.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LearningResourceSettings.utils.ts, PlatformSettings.types.ts, SettingsFormLayout.tsx, useLearningResourceFields.tsx, useSettingsFetch.ts; ui:rest/ learningResourceAPI.ts; ui:utils/ ToastUtils.ts

## LearningResourcesSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (34): ui-core:/ index.ts; ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Plus.tsx, Search.tsx, Trash01.tsx; ui:components/Learning/ Learning.interface.ts; ui:components/Learning/LearningResourceCard/ LearningResourceCard.component.tsx; ui:components/Learning/ResourceTypeIcon/ ResourceTypeIcon.tsx; ui:components/common/NextPrevious/ NextPrevious.tsx; ui:components/common/ViewToggle/ ViewToggle.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LearningResourceSettings.utils.ts, PlatformSettings.types.ts, SettingsFormLayout.tsx; ui:constants/ Learning.constants.ts, constants.ts; ui:constants/platform/ personaAppLayout.constants.ts; ui:hooks/paging/ usePageForSize.ts, useSavedPageSize.ts; ui:hooks/platform/ usePersonaViewMode.ts; ui:pages/LearningResourcesPage/hooks/ useLearningResourceFilters.tsx, useLearningResources.ts; ui:rest/ learningResourceAPI.ts; ui:utils/ PaginationUtils.ts, ToastUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:type/ personaPreferences.json

## LineageSettings.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LineageSettingsForm.tsx, PlatformSettingsPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:configuration/ lineageSettings.json; schema:settings/ settings.json

## LineageSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (16): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/Settings/ArchitectureLayersEditor/ ArchitectureLayersEditor.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LineageSettings.tsx, PlatformSettings.types.ts, PlatformSettings.utils.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:hooks/ useApplicationStore.ts, useFormFieldDocs.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Lineage/ architectureLayerEditor.utils.ts
- 쓰는 스키마 (2): schema:configuration/ lineageSettings.json; schema:settings/ settings.json

## LoginSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:rest/ settingConfigAPI.ts

## LoginSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (11): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, PlatformSettings.utils.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:hooks/ useFormFieldDocs.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:configuration/ loginConfiguration.json; schema:settings/ settings.json

## LogoPreview.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LogoUrlField.tsx, ThemeSettings.tsx
- 이 파일이 씀 (6): ui-core:icons/ Image01.tsx, Loading01.tsx; ui:components/common/BrandImage/ BrandImage.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ useImageCheck.ts; ui:context/UntitledUIThemeProvider/ theme-provider.interface.ts; ui:utils/BrandData/ BrandClassBase.ts

## LogoUrlField.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ ThemeSettingsForm.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/application/form-field/ field-doc-context.tsx, form-item-label.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Alert.tsx, Browser.tsx, Moon.tsx, Plus.tsx, Sparkle.tsx, XClose.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LogoPreview.tsx, ThemeSettings.utils.ts, useImageCheck.ts

## MetricSettings.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx; ui:pages/Settings/MetricSettingsPage/ MetricSettingsPage.tsx
- 이 파일이 씀 (15): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/textarea/ textarea.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/MetricEntityUtils/ MetricSettingsUtils.ts
- 쓰는 스키마 (2): schema:api/configuration/ appConfiguration.json; schema:entity/data/ metric.json

## PlatformSettings.constants.ts
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, AppModeSettingsForm.tsx, BrandUrlSettings.tsx, BrandUrlSettingsForm.tsx, PlatformSettings.utils.ts, PlatformSettingsPanel.tsx, TimeFormatSettings.tsx, TimeFormatSettingsForm.tsx; ui:pages/Settings/DefaultTimeFormatPage/ DefaultTimeFormatPage.tsx
- 이 파일이 씀 (21): ui-core:icons/ BrandUrl.tsx, DataAssetRules.tsx, DataQuality.tsx, DefaultAppMode.tsx, DefaultTime.tsx, GlossaryTerm.tsx, HealthCheck.tsx, LearningResources.tsx, Lock01.tsx, Mail.tsx, Metric.tsx, PlatformLineage.tsx, ProfilerConfiguration.tsx, SearchSettings.tsx, Table.tsx, Theme.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ SearchSettings.utils.ts; ui:constants/ constants.ts; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationClassBase.ts; ui:utils/ AuthProvider.util.ts
- 쓰는 스키마 (1): schema:api/configuration/ appConfiguration.json

## PlatformSettings.types.ts
- 이 파일을 씀 (34): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, AppModeSettingsForm.tsx, BrandUrlSettings.tsx, BrandUrlSettingsForm.tsx, DataQualitySettings.tsx, DimensionSettingsForm.tsx, EmailSettings.tsx, EmailSettingsForm.tsx, HealthCheckSettings.tsx, LearningResourceSettingsForm.tsx, LearningResourcesSettings.tsx, LineageSettings.tsx, LineageSettingsForm.tsx, LoginSettings.tsx, LoginSettingsForm.tsx, MetricSettings.tsx, PlatformSettings.constants.ts, PlatformSettings.utils.ts, PlatformSettingsLanding.tsx, PlatformSettingsPanel.tsx, ProfilerSettings.tsx, ProfilerSettingsForm.tsx, TableSchemaSettings.tsx, TableSchemaSettingsForm.tsx, ThemeSettings.tsx, ThemeSettingsForm.tsx, TimeFormatSettings.tsx, TimeFormatSettingsForm.tsx, useEditHeaderAction.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostForm.tsx, SearchEntityCards.tsx, SearchSettingsView.tsx; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationClassBase.ts
- 이 파일이 씀 (1): ui:utils/ SettingsHistory.utils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## PlatformSettings.utils.ts
- 이 파일을 씀 (3): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LineageSettingsForm.tsx, LoginSettingsForm.tsx, PlatformSettingsPanel.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts, PlatformSettings.types.ts; ui:utils/ SettingsHashUtils.ts, SettingsHistory.utils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## PlatformSettingsLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (6): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts; ui:constants/ LandingIcon.constants.ts

## PlatformSettingsPanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (45): ui-core:components/base/box/ box.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Hint.tsx, Sliders02.tsx; ui:components/Learning/ResourcePlayer/ ResourcePlayerModal.component.tsx; ui:components/Settings/Applications/ApplicationsProvider/ ApplicationsProvider.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, AppModeSettingsForm.tsx, BrandUrlSettings.tsx, BrandUrlSettingsForm.tsx, DataAssetRulesSettings.tsx, DataQualitySettings.tsx, DimensionSettingsForm.tsx, EmailSettings.tsx, EmailSettingsForm.tsx, HealthCheckSettings.tsx, LearningResourceSettingsForm.tsx, LearningResourcesSettings.tsx, LineageSettings.tsx, LineageSettingsForm.tsx, LoginSettings.tsx, LoginSettingsForm.tsx, MetricSettings.tsx, PlatformSettings.constants.ts, PlatformSettings.types.ts, PlatformSettings.utils.ts, PlatformSettingsLanding.tsx, ProfilerSettings.tsx, ProfilerSettingsForm.tsx, TableSchemaSettings.tsx, TableSchemaSettingsForm.tsx, ThemeSettings.tsx, ThemeSettingsForm.tsx, TimeFormatSettings.tsx, TimeFormatSettingsForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostForm.tsx, SearchSettingsView.tsx; ui:components/governance/glossary/ GlossarySettings.tsx; ui:hooks/ useApplicationStore.ts, useSettingsHash.ts; ui:utils/ SettingsHistory.utils.ts, extensionPoints.ts

## ProfilerSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (12): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, ProfilerSettings.utils.ts, SettingValue.tsx, SettingsFormLayout.tsx, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationClassBase.ts

## ProfilerSettings.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ ProfilerSettings.tsx, ProfilerSettingsForm.tsx
- 이 파일이 씀 (2): ui:constants/ profiler.constant.ts; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (2): schema:configuration/ profilerConfiguration.json; schema:settings/ settings.json

## ProfilerSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (16): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, XClose.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, ProfilerSettings.utils.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:pages/ProfilerConfigurationPage/ ProfilerConfigurationClassBase.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## SettingValue.tsx
- 이 파일을 씀 (10): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, BrandUrlSettings.tsx, EmailSettings.tsx, LineageSettings.tsx, LoginSettings.tsx, MetricSettings.tsx, ProfilerSettings.tsx, TableSchemaSettings.tsx, ThemeSettings.tsx, TimeFormatSettings.tsx
- 이 파일이 씀 (1): ui-core:components/foundations/ typography.tsx

## SettingsFormLayout.tsx
- 이 파일을 씀 (30): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, AppModeSettingsForm.tsx, BrandUrlSettings.tsx, BrandUrlSettingsForm.tsx, DataAssetRulesSettings.tsx, DataQualitySettings.tsx, DimensionSettingsForm.tsx, EmailSettings.tsx, EmailSettingsForm.tsx, HealthCheckSettings.tsx, LearningResourceSettingsForm.tsx, LearningResourcesSettings.tsx, LineageSettings.tsx, LineageSettingsForm.tsx, LoginSettings.tsx, LoginSettingsForm.tsx, MetricSettings.tsx, ProfilerSettings.tsx, ProfilerSettingsForm.tsx, TableSchemaSettings.tsx, TableSchemaSettingsForm.tsx, ThemeSettingsForm.tsx, TimeFormatSettings.tsx, TimeFormatSettingsForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ EntitySearchSettings.tsx, FieldValueBoostForm.tsx, SearchPreviewPanel.tsx, SearchSettingsView.tsx; ui:components/discovery/personal-space/Profile/tabs/sso/ SsoConfigureForm.tsx, SsoPanel.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts

## TableSchemaSettings.constants.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ TableSchemaSettings.tsx, TableSchemaSettingsForm.tsx
- 쓰는 스키마 (1): schema:api/configuration/ appConfiguration.json

## TableSchemaSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (11): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, TableSchemaSettings.constants.ts, TableSchemaSettings.utils.ts, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:rest/ settingConfigAPI.ts

## TableSchemaSettings.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ TableSchemaSettings.tsx, TableSchemaSettingsForm.tsx
- 쓰는 스키마 (1): schema:api/configuration/ appConfiguration.json

## TableSchemaSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (15): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Table.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts, SettingsFormLayout.tsx, TableSchemaSettings.constants.ts, TableSchemaSettings.utils.ts, useSettingsFetch.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:api/configuration/ appConfiguration.json

## TestEmailPopover.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ EmailSettings.tsx
- 이 파일이 씀 (6): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/input/ input.tsx; ui:constants/ regex.constants.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts

## ThemeSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (15): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Moon.tsx, Sparkle.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LogoPreview.tsx, PlatformSettings.types.ts, SettingValue.tsx, ThemeSettings.utils.ts, useEditHeaderAction.tsx; ui:hooks/ useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ThemeUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## ThemeSettings.utils.ts
- 이 파일을 씀 (4): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LogoUrlField.tsx, ThemeSettings.tsx, ThemeSettingsForm.tsx, useImageCheck.ts
- 쓰는 스키마 (2): schema:configuration/ logoConfiguration.json, uiThemePreference.json

## ThemeSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ form-item-label.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/input/ hint-text.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ HexColorField.tsx, LogoUrlField.tsx, PlatformSettings.types.ts, SettingsFormLayout.tsx, ThemeSettings.utils.ts; ui:constants/ regex.constants.ts; ui:hooks/ useApplicationStore.ts, useFormFieldDocs.ts; ui:rest/ settingConfigAPI.ts; ui:styles/ colorPallet.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## TimeFormatSettings.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/components/ SettingsSection.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts, PlatformSettings.types.ts, SettingValue.tsx, SettingsFormLayout.tsx, useEditHeaderAction.tsx, useSettingsFetch.ts; ui:rest/ settingConfigAPI.ts
- 쓰는 스키마 (1): schema:api/configuration/ appConfiguration.json

## TimeFormatSettingsForm.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettingsPanel.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.constants.ts, PlatformSettings.types.ts, SettingsFormLayout.tsx, useSettingsFetch.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:api/configuration/ appConfiguration.json

## useDeploymentManagedFields.ts
- 이 파일을 씀 (6): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, AppModeSettingsForm.tsx, BrandUrlSettings.tsx, BrandUrlSettingsForm.tsx, EmailSettings.tsx, EmailSettingsForm.tsx
- 이 파일이 씀 (2): ui:hooks/platform/ useSettingsSource.ts; ui:utils/platform/ settingsSource.utils.ts
- 쓰는 스키마 (1): schema:settings/ settings.json

## useEditHeaderAction.tsx
- 이 파일을 씀 (9): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, BrandUrlSettings.tsx, LineageSettings.tsx, LoginSettings.tsx, MetricSettings.tsx, ProfilerSettings.tsx, TableSchemaSettings.tsx, ThemeSettings.tsx, TimeFormatSettings.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Edit01.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ PlatformSettings.types.ts

## useImageCheck.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LogoPreview.tsx, LogoUrlField.tsx
- 이 파일이 씀 (1): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ ThemeSettings.utils.ts

## useLearningResourceFields.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LearningResourceSettingsForm.tsx; ui:pages/LearningResourcesPage/ LearningResourceForm.component.tsx
- 이 파일이 씀 (5): ui-core:components/application/form-field/ form-field.types.ts; ui:components/Learning/ResourceTypeIcon/ ResourceTypeIcon.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/ LearningResourceSettings.utils.ts; ui:constants/ Learning.constants.ts; ui:utils/ StringUtils.ts

## useSettingsFetch.ts
- 이 파일을 씀 (22): ui:components/discovery/personal-space/Profile/tabs/platform-settings/ AppModeSettings.tsx, AppModeSettingsForm.tsx, BrandUrlSettings.tsx, BrandUrlSettingsForm.tsx, DataQualitySettings.tsx, DimensionSettingsForm.tsx, EmailSettings.tsx, EmailSettingsForm.tsx, HealthCheckSettings.tsx, LearningResourceSettingsForm.tsx, LineageSettings.tsx, LineageSettingsForm.tsx, LoginSettings.tsx, LoginSettingsForm.tsx, MetricSettings.tsx, ProfilerSettings.tsx, ProfilerSettingsForm.tsx, TableSchemaSettings.tsx, TableSchemaSettingsForm.tsx, TimeFormatSettings.tsx, TimeFormatSettingsForm.tsx; ui:components/discovery/personal-space/Profile/tabs/platform-settings/search/ FieldValueBoostForm.tsx
- 이 파일이 씀 (1): ui:utils/ ToastUtils.ts
