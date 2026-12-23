# openmetadata-ui/src/main/resources/ui/src/pages/SearchSettingsPage

검색 설정 화면 SearchSettingsPage. 엔티티별 검색 필드와 가중치 설정을 불러와 수정하고 저장하며 상태 타입은 searchSettings.interface 에 있다.

## SearchSettingsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (24): ui:components/Modals/ConfirmationModal/ ConfirmationModal.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/SearchSettings/FieldValueBoostList/ FieldValueBoostList.tsx; ui:components/SearchSettings/FieldValueBoostModal/ FieldValueBoostModal.tsx; ui:components/SearchSettings/GlobalSettingsItem/ GlobalSettingsItem.tsx; ui:components/SearchSettings/TermBoostList/ TermBoostList.tsx; ui:components/Settings/SettingItemCard/ SettingItemCard.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx, TitleBreadcrumb.interface.ts; ui:constants/ GlobalSettings.constants.ts, PageHeaders.constant.ts, SearchSettings.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:pages/SearchSettingsPage/ searchSettings.interface.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, RouterUtils.ts, SearchSettingsClassBase.ts, SearchSettingsUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:configuration/ searchSettings.json; schema:settings/ settings.json

## searchSettings.interface.ts
- 이 파일을 씀 (5): ui:components/SearchSettings/EntitySeachSettings/ EntitySearchSettings.tsx; ui:components/SearchSettings/FieldConfiguration/ fieldConfiguration.interface.ts; ui:constants/ SearchSettings.constant.ts; ui:pages/SearchSettingsPage/ SearchSettingsPage.tsx; ui:utils/ SearchSettingsUtils.ts
- 쓰는 스키마 (1): schema:configuration/ searchSettings.json
