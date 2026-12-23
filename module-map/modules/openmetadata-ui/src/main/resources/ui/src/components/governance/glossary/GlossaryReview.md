# openmetadata-ui/src/main/resources/ui/src/components/governance/glossary/GlossaryReview

용어집 AI 제안 검토 UI. ProposalCard, ProposalEvidence, ProposalStatusBadge, GlossaryTermAiDraftNotice 가 에이전트의 제안 용어와 근거를 보여준다.

## GlossaryTermAiDraftNotice.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui:components/governance/glossary/GlossaryReview/ ProposalCard.tsx; ui:hooks/ useApplicationStore.ts; ui:hooks/governance/glossary/ useGlossaryProposals.ts; ui:utils/ GlossaryPureUtils.ts, ToastUtils.ts; ui:utils/GlossaryReview/ GlossaryReview.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## ProposalCard.tsx
- 이 파일을 씀 (1): ui:components/governance/glossary/GlossaryReview/ GlossaryTermAiDraftNotice.tsx
- 이 파일이 씀 (16): ui-core:components/application/user/ user-badge.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, ChevronDown.tsx, ChevronUp.tsx; ui:components/governance/glossary/GlossaryReview/ ProposalEvidence.tsx; ui:utils/ EntityNameUtils.ts, ToastUtils.ts; ui:utils/GlossaryReview/ GlossaryReview.types.ts, GlossaryReview.utils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## ProposalEvidence.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/InboxPage/components/ TaskAgentEvidence.tsx; ui:components/governance/glossary/GlossaryReview/ ProposalCard.tsx
- 이 파일이 씀 (10): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/progress-indicators/ progress-indicators.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui:utils/ ContextCenterClassBase.ts, EntityNameUtils.ts; ui:utils/GlossaryReview/ GlossaryReview.utils.ts
- 쓰는 스키마 (1): schema:entity/context/ memoryDerivation.json

## ProposalSourceMark.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx
- 이 파일이 씀 (2): ui-core:icons/ AskCollateSparkle.tsx; ui:utils/GlossaryReview/ GlossaryReview.types.ts

## ProposalStatusBadge.tsx
- 이 파일을 씀 (1): ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx
- 이 파일이 씀 (8): ui-core:components/application/user/ user-badge.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:utils/GlossaryReview/ GlossaryReview.types.ts, GlossaryReview.utils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (1): schema:entity/context/ memoryDerivation.json
