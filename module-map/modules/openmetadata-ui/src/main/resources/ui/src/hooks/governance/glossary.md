# openmetadata-ui/src/main/resources/ui/src/hooks/governance/glossary

용어집 제안·승인 훅(useGlossaryProposal, useDecideProposal, useTermApprovalTasks)과 용어 속성을 패치하는 useGlossaryTermPropertyPatch.

## useGlossaryProposals.ts
- 이 파일을 씀 (4): ui:components/Glossary/ GlossaryV1.component.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:components/discovery/personal-space/InboxPage/components/ TaskAgentEvidence.tsx; ui:components/governance/glossary/GlossaryReview/ GlossaryTermAiDraftNotice.tsx
- 이 파일이 씀 (9): ui:/ queryClient.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:rest/ contextMemoryAPI.ts, glossaryAPI.ts, tasksAPI.ts; ui:utils/ TaskNavigationUtils.ts; ui:utils/GlossaryReview/ GlossaryReview.types.ts, GlossaryReview.utils.ts
- 쓰는 스키마 (2): schema:entity/context/ memoryDerivation.json; schema:entity/data/ glossaryTerm.json

## useGlossaryTermPropertyPatch.ts
- 이 파일을 씀 (2): ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyDeleteModal.tsx, GlossaryTermPropertyModal.tsx
- 이 파일이 씀 (7): ui:enums/ Axios.enum.ts, entity.enum.ts; ui:rest/ glossaryAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/governance/glossary/ GlossaryTermProperties.constants.ts, GlossaryTermProperties.types.ts, GlossaryTermProperties.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossary.json
