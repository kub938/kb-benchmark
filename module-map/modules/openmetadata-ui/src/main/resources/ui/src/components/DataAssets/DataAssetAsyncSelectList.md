# openmetadata-ui/src/main/resources/ui/src/components/DataAssets/DataAssetAsyncSelectList

서버에서 옵션을 비동기로 불러와 데이터 자산을 고르는 선택 목록 DataAssetAsyncSelectList.

## DataAssetAsyncSelectList.interface.ts
- 이 파일을 씀 (14): ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx, CreateMemoryModal.interface.ts, CreateMemoryModal.utils.ts; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.tsx; ui:components/DataAssets/DataAssetSelectList/ DataAssetPicker.interface.ts, DataAssetSelectList.tsx, useAsyncDataAssetOptions.ts; ui:components/Database/TableQueries/QueryUsedByOtherTable/ QueryUsedByOtherTable.component.tsx; ui:components/KnowledgeCenter/RelatedDataAssets/ RelatedDataAssets.tsx, RelatedDataAssetsForm.tsx; ui:components/Lineage/AddLineagePopover/ AddLineagePopover.tsx; ui:pages/ContextCenterPage/ContextCenterMemoriesPage/ ContextCenterMemoriesPage.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (1): ui:enums/ search.enum.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ paging.json

## DataAssetAsyncSelectList.tsx
- 설명: 검색 인덱스에서 옵션을 불러와 고르게 하는 제어형 자동완성 선택 목록. value 와 initialOptions 가 바뀔 때 내부 selected 를 value 로 맞추고, 선택과 해제 때 onChange 를 부른다. QueryUsedByOtherTable 이 SearchIndex.TABLE 로 쓴다.
- 이 파일을 씀 (4): ui:components/Database/TableQueries/QueryUsedByOtherTable/ QueryUsedByOtherTable.component.tsx; ui:components/Lineage/AddLineagePopover/ AddLineagePopover.tsx; ui:pages/PlatformLineage/ PlatformLineage.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (10): ui-core:/ index.ts; ui-core:components/base/select/ select.tsx; ui:components/DataAssets/DataAssetAsyncSelectList/ DataAssetAsyncSelectList.interface.ts; ui:components/DataAssets/DataAssetSelectList/ DataAssetPickerCountBar.tsx, DataAssetPickerFooter.tsx, DataAssetPickerRow.tsx, useAsyncDataAssetOptions.ts; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ entity.enum.ts, search.enum.ts
