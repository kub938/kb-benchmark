# openmetadata-ui/src/main/resources/ui/src/components/Glossary/GlossaryTerms/tabs/WorkFlowTab

용어집 용어의 워크플로 탭. WorkflowHistory 가 용어 단계를 바꾸는 최근 워크플로 실행(getLatestWorkflowRun)을 보여 준다.

## WorkflowHistory.component.tsx
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (14): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ CheckCircle02.tsx, ClockRewind.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab/ WorkflowHistory.utils.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:utils/ EntityNameUtils.ts, ToastUtils.ts, WorkflowApprovalOutcomeUtils.ts; ui:utils/GlossaryTerm/ GlossaryTermReferenceUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/data/ glossaryTerm.json; schema:governance/workflows/ approvalOutcome.json, workflowInstanceState.json

## WorkflowHistory.utils.ts
- 이 파일을 씀 (2): ui:components/Entity/EntityStatusBadge/ EntityStatusDecision.utils.ts; ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab/ WorkflowHistory.component.tsx
- 이 파일이 씀 (4): ui:rest/ workflowAPI.interface.ts, workflowAPI.ts, workflowDefinitionsAPI.ts; ui:utils/ WorkflowApprovalOutcomeUtils.ts
- 쓰는 스키마 (4): schema:governance/workflows/ approvalOutcome.json, workflowDefinition.json, workflowInstance.json, workflowInstanceState.json
