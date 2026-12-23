# openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityStatusBadge

엔티티 상태 배지 EntityStatusBadge. 엔티티의 현재 상태를 표시하고 EntityStatusDecision 이 상태를 누가, 언제, 어떤 워크플로로 정했는지 툴팁으로 보여 준다.

## EntityStatusBadge.component.tsx
- 이 파일을 씀 (7): ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataProducts/DataProductsDetailsPage/ DataProductsDetailsPage.component.tsx; ui:components/Domain/DomainDetails/ DomainDetails.component.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:pages/TagPage/ TagPage.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.tsx; ui:components/common/StatusBadge/ StatusBadge.component.tsx; ui:utils/ EntityPureUtils.ts, EntityStatusUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## EntityStatusDecision.tsx
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ EntityStatusBadge.component.tsx
- 이 파일이 씀 (3): ui-core:components/base/box/ box.tsx; ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.utils.ts; ui:utils/date-time/ DateTimeUtils.ts

## EntityStatusDecision.utils.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.tsx
- 이 파일이 씀 (5): ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab/ WorkflowHistory.utils.ts; ui:rest/ entityVersionAPI.ts, workflowAPI.ts; ui:utils/ EntityNameUtils.ts, WorkflowApprovalOutcomeUtils.ts
- 쓰는 스키마 (3): schema:governance/workflows/ approvalOutcome.json, workflowDefinition.json, workflowInstance.json
