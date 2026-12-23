# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/tabs/governance

프로필 모달의 Governance 탭. 용어집(Glossary) 목록과 폼, 인테이크(Intake) 목록과 폼, 랜딩 화면을 제공한다.

## Governance.types.ts
- 이 파일을 씀 (7): ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.utils.ts, GovernanceGlossaryFormPage.tsx, GovernanceGlossaryList.tsx, GovernanceIntakeFormPage.tsx, GovernanceIntakeList.tsx, GovernanceLanding.tsx, GovernancePanel.tsx
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## Governance.utils.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx; ui:utils/ SettingsModalLinkUtils.ts
- 이 파일이 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts; ui:utils/ SettingsHashUtils.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## GovernanceGlossaryFormPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:pages/GlossaryTermRelationSettings/ RelationshipTypeForm.tsx, RelationshipTypeForm.utils.ts, RelationshipTypeForm.validation.ts; ui:rest/ ontologyAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## GovernanceGlossaryList.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx
- 이 파일이 씀 (16): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:icons/ GlossaryTerm.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx, NoSearchResultsPlaceholder.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts; ui:constants/ constants.ts; ui:hooks/paging/ usePageSizeState.ts; ui:hooks/popover/ useAnchoredConfirm.ts; ui:pages/GlossaryTermRelationSettings/ RelationshipType.utils.ts, RelationshipTypeTable.tsx; ui:rest/ glossaryAPI.ts, ontologyAPI.ts; ui:utils/ PaginationUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## GovernanceIntakeFormPage.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/discovery/personal-space/Profile/components/ UnsavedChangesPrompt.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts; ui:hooks/discovery/personal-space/ useUnsavedChangesPrompt.ts; ui:pages/IntakeForms/ IntakeFormDesignerBody.tsx; ui:rest/ intakeFormsAPI.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## GovernanceIntakeList.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx
- 이 파일이 씀 (14): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ ChevronDown.tsx, IntakeForms.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts; ui:hooks/popover/ useAnchoredConfirm.ts; ui:pages/IntakeForms/ IntakeFormsTable.tsx; ui:rest/ intakeFormsAPI.ts; ui:utils/ IntakeFormUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## GovernanceLanding.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernancePanel.tsx
- 이 파일이 씀 (8): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ IntakeForms.tsx, KnowledgePanels.tsx; ui:components/discovery/personal-space/Profile/components/ LandingIcon.constants.ts; ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts

## GovernancePanel.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx
- 이 파일이 씀 (15): ui-core:components/base/buttons/ button.tsx; ui-core:icons/ IntakeForms.tsx, KnowledgePanels.tsx, Policy.tsx; ui:components/common/DeprecatedFeatureBadge/ DeprecatedFeatureBadge.tsx; ui:components/discovery/personal-space/Profile/ profileNavConfig.tsx; ui:components/discovery/personal-space/Profile/tabs/governance/ Governance.types.ts, Governance.utils.ts, GovernanceGlossaryFormPage.tsx, GovernanceGlossaryList.tsx, GovernanceIntakeFormPage.tsx, GovernanceIntakeList.tsx, GovernanceLanding.tsx; ui:hooks/ useSettingsHash.ts; ui:utils/ SettingsHistory.utils.ts
