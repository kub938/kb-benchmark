# openmetadata-ui/src/main/resources/ui/src/components/common/AsyncSelectList

API 로 선택지를 불러오는 AsyncSelectList 와 트리 구조를 쓰는 TreeAsyncSelectList 선택 컴포넌트.

## AsyncSelectList.interface.ts
- 이 파일을 씀 (11): ui:components/Alerts/DestinationFormItem/TeamAndUserSelectItem/ TeamAndUserSelectItem.interface.ts, TeamAndUserSelectItem.tsx; ui:components/Alerts/DestinationFormItemV2/TeamAndUserSelectItemV2/ TeamAndUserSelectItemV2.interface.ts, TeamAndUserSelectItemV2.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/Tag/TagsSelectForm/ TagsSelectForm.interface.ts; ui:components/common/AsyncSelectList/ AsyncSelectList.tsx, TreeAsyncSelectList.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/ ColumnGrid.component.tsx; ui:pages/TasksPage/shared/ TagSuggestion.tsx; ui:utils/ formUtils.tsx
- 쓰는 스키마 (3): schema:entity/classification/ tag.json; schema:entity/data/ glossaryTerm.json; schema:type/ tagLabel.json

## AsyncSelectList.tsx
- 이 파일을 씀 (4): ui:components/Tag/TagsSelectForm/ TagsSelectForm.component.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/ ColumnGrid.component.tsx; ui:pages/TasksPage/shared/ TagSuggestion.tsx; ui:utils/ formUtils.tsx
- 이 파일이 씀 (9): ui:components/Tag/TagsV1/ TagsV1.component.tsx; ui:components/common/AsyncSelectList/ AsyncSelectList.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:constants/ Tag.constants.ts, char.constants.ts; ui:utils/ Fqn.ts, TagsPureUtils.ts, TagsUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (4): schema:entity/classification/ tag.json; schema:entity/data/ table.json; schema:type/ paging.json, tagLabel.json

## TreeAsyncSelectList.tsx
- 이 파일을 씀 (6): ui:components/Modals/ChangeParentHierarchy/ ChangeParentHierarchy.component.tsx; ui:components/Tag/TagsSelectForm/ TagsSelectForm.component.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/ ColumnGrid.component.tsx; ui:pages/TasksPage/shared/ TagSuggestion.tsx; ui:utils/ formUtils.tsx; ui:utils/CSV/ CSVUtilsClassBase.tsx
- 이 파일이 씀 (15): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.interface.ts; ui:components/Tag/TagsV1/ TagsV1.component.tsx; ui:components/common/AsyncSelectList/ AsyncSelectList.interface.ts; ui:components/common/KeyDownStopPropagationWrapper/ KeyDownStopPropagationWrapper.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ Tag.constants.ts, constants.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts, GlossaryPureUtils.ts, GlossaryUtils.tsx, StringUtils.ts, TagsPureUtils.ts, TagsUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (4): schema:entity/classification/ tag.json; schema:entity/data/ glossary.json, table.json; schema:type/ tagLabel.json
