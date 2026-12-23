# openmetadata-ui/src/main/resources/ui/src/pages/StoredProcedure

저장 프로시저(StoredProcedure) 상세 화면 StoredProcedurePage 와 코드를 보여 주는 StoredProcedureTab. 프로시저 정의와 메타데이터를 표시한다.

## StoredProcedurePage.tsx
- 이 파일을 씀 (1): ui:utils/ EntityDetailComponentUtils.tsx
- 이 파일이 씀 (38): ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui:components/AppRouter/ withActivityFeed.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx, DataAssetsHeader.interface.ts; ui:components/Modals/EntityNameModal/ EntityNameModal.interface.ts; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ char.constants.ts, constants.ts, entity.constants.ts; ui:enums/ Axios.enum.ts, common.enum.ts, entity.enum.ts, permissions.enum.ts; ui:hoc/ LimitWrapper.tsx; ui:hooks/ useApplicationStore.ts, useCustomPages.ts, useFqn.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:interface/ feed.interface.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ storedProceduresAPI.ts; ui:rest/queries/ storedProcedureQuery.ts; ui:utils/ EntityNameUtils.ts, FeedUtilsPure.ts, FqnUtils.ts, RecentActivityUtils.ts, RouterUtils.ts, StoredProceduresUtils.tsx, TablePureUtils.ts, TagsPureUtils.ts, ToastUtils.ts, useRequiredParams.ts; ui:utils/CustomizePage/ CustomizePageEntityTabUtils.ts
- 쓰는 스키마 (3): schema:entity/classification/ tag.json; schema:entity/data/ storedProcedure.json; schema:system/ui/ page.json

## StoredProcedureTab.tsx
- 이 파일을 씀 (1): ui:utils/ DatabaseSchemaTabsUtils.tsx
- 이 파일이 씀 (24): ui-core:components/application/empty-placeholder/ empty-placeholder.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Assets.tsx, NoSearch.tsx; ui:components/common/DisplayName/ DisplayName.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:hooks/ useFqn.ts, useTableFilters.ts; ui:hooks/paging/ usePaging.ts; ui:interface/platform/ service.interface.ts; ui:rest/ searchAPI.ts, storedProceduresAPI.ts; ui:utils/ DatabaseSchemaDetailsUtils.tsx, EntitySearchUtils.tsx, EntitySortUtils.ts, EntityUtilClassBase.ts, TableColumn.util.tsx, ToastUtils.ts
- 쓰는 스키마 (2): schema:type/ include.json, paging.json
