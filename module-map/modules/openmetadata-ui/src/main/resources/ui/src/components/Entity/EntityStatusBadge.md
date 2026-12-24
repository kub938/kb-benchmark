# openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityStatusBadge

엔티티 상태 배지 EntityStatusBadge. 엔티티의 현재 상태를 표시하고 EntityStatusDecision 이 상태를 누가, 언제, 어떤 워크플로로 정했는지 툴팁으로 보여 준다.

## EntityStageBadge.constants.ts
- 이 파일을 씀 (2): ui:components/Entity/EntityStatusBadge/ PendingRequestMenu.tsx, StatusRequestModal.tsx
- 이 파일이 씀 (3): ui-core:icons/ Archive.tsx, FlipBackward.tsx, SlashCircle01.tsx
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## EntityStageBadge.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ EntityStatusBadge.component.tsx
- 이 파일이 씀 (6): ui-core:components/base/tooltip/ tooltip.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.tsx; ui:components/common/StatusBadge/ StatusBadge.component.tsx; ui:utils/ EntityPureUtils.ts, EntityStatusUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## EntityStatusBadge.component.tsx
- 이 파일을 씀 (7): ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:pages/TagPage/ TagPage.tsx
- 이 파일이 씀 (4): ui-core:components/base/box/ box.tsx; ui-core:components/base/divider/ divider.tsx; ui:components/Entity/EntityStatusBadge/ EntityStageBadge.tsx, PendingRequestMenu.tsx
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## EntityStatusDecision.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ EntityStageBadge.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.utils.ts; ui:utils/date-time/ DateTimeUtils.ts

## EntityStatusDecision.utils.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.tsx
- 이 파일이 씀 (5): ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab/ WorkflowHistory.utils.ts; ui:rest/ entityVersionAPI.ts, workflowAPI.ts; ui:utils/ EntityNameUtils.ts, WorkflowApprovalOutcomeUtils.ts
- 쓰는 스키마 (3): schema:governance/workflows/ approvalOutcome.json, workflowDefinition.json, workflowInstance.json

## PendingRequestMenu.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ EntityStatusBadge.component.tsx
- 이 파일이 씀 (9): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ Clock.tsx; ui:components/Entity/EntityStatusBadge/ EntityStageBadge.constants.ts, StagePill.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityStatusUtils.ts, TaskNavigationUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## StagePill.tsx
- 이 파일을 씀 (2): ui:components/Entity/EntityStatusBadge/ PendingRequestMenu.tsx, StatusRequestModal.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui-core:icons/ ChevronDown.tsx; ui:components/common/StatusBadge/ StatusBadge.interface.ts; ui:constants/ StatusBadge.constant.ts

## StatusRequestModal.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ useLifecycleManageMenu.tsx
- 이 파일이 씀 (15): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ArrowRight.tsx; ui:components/Entity/EntityStatusBadge/ EntityStageBadge.constants.ts, StagePill.tsx; ui:components/common/StatusBadge/ StatusBadge.component.tsx; ui:utils/ EntityStatusUtils.ts; ui:utils/governance/lifecycle/ LifecycleRequest.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## WithdrawRequestModal.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ useLifecycleManageMenu.tsx
- 이 파일이 씀 (1): ui:components/Modals/ConfirmationModal/ ConfirmationModal.tsx
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## useLifecycleManageMenu.tsx
- 이 파일을 씀 (4): ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx
- 이 파일이 씀 (7): ui-core:icons/ RefreshCcw01.tsx, XCircle.tsx; ui:components/Entity/EntityStatusBadge/ StatusRequestModal.tsx, WithdrawRequestModal.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:hooks/ useLifecycleRequests.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json
