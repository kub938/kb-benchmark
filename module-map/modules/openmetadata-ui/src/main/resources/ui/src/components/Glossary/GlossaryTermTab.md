# openmetadata-ui/src/main/resources/ui/src/components/Glossary/GlossaryTermTab

용어집 하위 용어 목록 탭. GlossaryTermTab 이 용어 트리와 이동 확인 모달, 빈 화면(GlossaryTermEmptyPlaceholder)을 그리고 검색 응답 판별 함수를 쓴다.

## GlossaryTermEmptyPlaceholder.component.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ File02.tsx, Plus.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## GlossaryTermTab.component.tsx
- 이 파일을 씀 (4): ui:utils/ GlossaryUtils.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx; ui:utils/Glossary/ GlossaryTermUtils.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (62): ui-core:/ index.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/application/owner/ owner.tsx; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:components/foundations/icon/ icon.tsx; ui-core:icons/ Alert.tsx, ChevronCollapseVertical.tsx, ChevronDown.tsx, ChevronRight.tsx, ChevronSelectorVertical.tsx, Edit01.tsx, Plus.tsx, Reorder.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/ useGlossary.store.ts; ui:components/Glossary/GlossaryTermBadges/ GlossaryTermBadges.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermEmptyPlaceholder.component.tsx, GlossaryTermTab.interface.ts, GlossaryTermTab.utils.ts; ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab/ WorkflowHistory.component.tsx; ui:components/common/EmptyPlaceholder/ NoFilteredResultsPlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts, NextPrevious.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/common/StatusAction/ StatusAction.tsx; ui:components/common/StatusBadge/ StatusBadge.component.tsx; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/governance/glossary/GlossaryReview/ ProposalSourceMark.tsx, ProposalStatusBadge.tsx; ui:constants/ Glossary.contant.ts, constants.ts; ui:enums/ entity.enum.ts, pagination.enum.ts; ui:hooks/ useApplicationStore.ts; ui:hooks/governance/glossary/ useGlossaryProposals.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ glossaryAPI.ts, tasksAPI.ts; ui:utils/ EntityNameUtils.ts, EntityPureUtils.ts, EntityStatusUtils.ts, Fqn.ts, GlossaryPureUtils.ts, PermissionDerivation.ts, RouterUtils.ts, TableColumn.util.tsx, TaskNavigationUtils.ts, ToastUtils.ts; ui:utils/EntityBulkEdit/ EntityBulkEditUtils.tsx; ui:utils/GlossaryReview/ GlossaryReview.utils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (3): schema:api/tasks/ resolveTask.json; schema:entity/data/ glossaryTerm.json; schema:entity/teams/ user.json

## GlossaryTermTab.interface.ts
- 이 파일을 씀 (6): ui:components/Glossary/GlossaryTermTab/ GlossaryTermEmptyPlaceholder.component.tsx, GlossaryTermTab.component.tsx, GlossaryTermTab.utils.ts; ui:components/common/GlossaryTermPicker/ GlossaryTagSuggestionUtils.tsx, useGlossaryTreeData.tsx; ui:utils/ GlossaryPureUtils.ts
- 이 파일이 씀 (1): ui:components/Glossary/ useGlossary.store.ts
- 쓰는 스키마 (2): schema:entity/data/ glossaryTerm.json; schema:type/ tagLabel.json

## GlossaryTermTab.utils.ts
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx
- 이 파일이 씀 (3): ui:components/Glossary/ useGlossary.store.ts; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.interface.ts; ui:rest/ glossaryAPI.ts
