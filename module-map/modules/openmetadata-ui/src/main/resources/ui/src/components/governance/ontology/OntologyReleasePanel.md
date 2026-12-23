# openmetadata-ui/src/main/resources/ui/src/components/governance/ontology/OntologyReleasePanel

온톨로지 릴리스 패널. 릴리스 단계(ReleaseStage), 상세, 이력, 이벤트, 검증, 검토자, 내보내기, 버전 편집을 보여 주고 deriveReleasePanelView 로 화면 상태를 정한다.

## OntologyReleaseDetails.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.tsx
- 이 파일이 씀 (11): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseEvents.tsx, OntologyReleaseExport.tsx; ui:components/governance/ontology/OntologyReviewPanel/ OntologyReviewRelease.tsx; ui:hooks/ useAppMode.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontologyRelease.json

## OntologyReleaseEvents.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseDetails.tsx
- 이 파일이 씀 (5): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:rest/ ontologyAPI.ts

## OntologyReleaseExport.tsx
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseDetails.tsx, OntologyReleaseHistory.tsx
- 이 파일이 씀 (7): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ChevronDown.tsx; ui:rest/ ontologyAPI.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/Export/ ExportUtils.ts

## OntologyReleaseHistory.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.tsx
- 이 파일이 씀 (11): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseExport.tsx, OntologyReleasePanel.utils.ts; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useOntologyPublication.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontologyRelease.json

## OntologyReleasePanel.constants.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.tsx; ui:components/governance/ontology/OntologyVersionChip/ OntologyVersionChip.tsx
- 쓰는 스키마 (1): schema:type/ ontologyPublicationStatus.json

## OntologyReleasePanel.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyPublicationModal/ OntologyPublicationModal.tsx
- 이 파일이 씀 (19): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx; ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseDetails.tsx, OntologyReleaseHistory.tsx, OntologyReleasePanel.constants.ts, OntologyReleasePanel.utils.ts, OntologyReleaseReviewers.tsx, OntologyReleaseValidation.tsx, OntologyVersionEditor.tsx; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useOntologyPublication.ts; ui:rest/ ontologyAPI.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (4): schema:api/data/ captureOntologyRelease.json, ontologyWorkingDiff.json; schema:entity/data/ ontology.json; schema:type/ ontologyPublicationStatus.json

## OntologyReleasePanel.types.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.utils.ts, OntologyReleaseReviewers.tsx
- 이 파일이 씀 (1): ui:hooks/governance/ontology/ useOntologyPublication.types.ts
- 쓰는 스키마 (3): schema:api/data/ ontologyReleaseReview.json; schema:entity/data/ ontologyRelease.json; schema:type/ ontologyPublicationStatus.json

## OntologyReleasePanel.utils.ts
- 이 파일을 씀 (4): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseHistory.tsx, OntologyReleasePanel.tsx, OntologyVersionEditor.tsx; ui:components/governance/ontology/OntologyReviewBanner/ OntologyReviewBanner.tsx
- 이 파일이 씀 (5): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.types.ts; ui:hooks/governance/ontology/ useOntologyPublication.types.ts, useOntologyPublication.utils.ts; ui:utils/ EntityNameUtils.ts, TaskUtils.ts
- 쓰는 스키마 (5): schema:entity/data/ ontology.json, ontologyRelease.json; schema:entity/tasks/ task.json; schema:type/ ontologyPublicationStatus.json, ontologyState.json

## OntologyReleaseReviewers.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/tags/ tags.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.types.ts; ui:hooks/governance/ontology/ useOntologyPublication.types.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseReview.json; schema:entity/data/ ontology.json

## OntologyReleaseValidation.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.tsx
- 이 파일이 씀 (10): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui:hooks/ useApplicationStore.ts; ui:hooks/governance/ontology/ useOntologyPublication.ts; ui:rest/ ontologyAPI.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseValidation.json; schema:entity/data/ ontologyRelease.json

## OntologyVersionEditor.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.tsx
- 이 파일이 씀 (7): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.utils.ts; ui:hooks/ useAppMode.ts
- 쓰는 스키마 (1): schema:api/data/ captureOntologyRelease.json
