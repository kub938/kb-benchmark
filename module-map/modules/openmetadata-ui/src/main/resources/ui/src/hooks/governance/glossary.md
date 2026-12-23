# openmetadata-ui/src/main/resources/ui/src/hooks/governance/glossary

용어집 용어 제안(proposal) 검토용 훅. useGlossaryProposal 과 useDecideProposal 이 제안을 조회하고 결정하며 useTermDerivations 로 파생 관계를 가져온다.

## useGlossaryProposals.ts
- 이 파일을 씀 (3): ui:components/Glossary/ GlossaryV1.component.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx
- 이 파일이 씀 (9): ui:/ queryClient.ts; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:rest/ contextMemoryAPI.ts, glossaryAPI.ts, tasksAPI.ts; ui:utils/ TaskNavigationUtils.ts; ui:utils/GlossaryReview/ GlossaryReview.types.ts, GlossaryReview.utils.ts
- 쓰는 스키마 (2): schema:entity/context/ memoryDerivation.json; schema:entity/data/ glossaryTerm.json
