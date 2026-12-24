# openmetadata-ui/src/main/resources/ui/src/components/governance/ai-registry

(설명 없음)

## RegistryAssetActions.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (19): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:icons/ ClockRewind.tsx, Edit01.tsx, ShieldTick.tsx, Trash01.tsx; ui:components/common/DeleteWidget/ DeleteEntityModal.tsx; ui:components/discovery/personal-space/InboxPage/ useCurrentUserIds.ts; ui:components/governance/ai-registry/ RegistryAssetForm.utils.ts; ui:constants/ aiRegistry.constants.ts, aiRegistryPermissions.constants.ts, constants.ts; ui:hooks/governance/ useRegistryReviewTasks.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityUtilClassBase.ts, RouterUtils.ts, ToastUtils.ts

## RegistryAssetField.tsx
- 이 파일을 씀 (3): ui:components/governance/ai-registry/ RegistryAssetForm.tsx, RegistrySkillSource.tsx; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx
- 이 파일이 씀 (7): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui:components/governance/ai-registry/ RegistryAssetForm.types.ts, RegistryAssetForm.utils.ts, useRegistryReferences.ts; ui:constants/ regex.constants.ts; ui:rest/ aiRegistryAPI.ts

## RegistryAssetForm.constants.ts
- 이 파일을 씀 (5): ui:components/governance/ai-registry/ RegistryAssetForm.tsx, RegistryAssetForm.utils.ts, RegistryIntakeSummary.tsx, RegistrySkillSource.tsx; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx
- 이 파일이 씀 (3): ui:components/governance/ai-registry/ RegistryAssetForm.types.ts; ui:enums/ search.enum.ts; ui:rest/ aiRegistryAPI.ts
- 쓰는 스키마 (4): schema:api/ai/ createAIApplication.json, createLLMModel.json, createMcpServer.json, createPromptTemplate.json

## RegistryAssetForm.tsx
- 이 파일을 씀 (3): ui:components/AIRegistry/ AIRegistryAssetForm.tsx; ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx, AIRegistryPage.tsx
- 이 파일이 씀 (25): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:icons/ ArrowLeft.tsx, ArrowRight.tsx, Check.tsx; ui:components/governance/ai-registry/ RegistryAssetField.tsx, RegistryAssetForm.constants.ts, RegistryAssetForm.types.ts, RegistryAssetForm.utils.ts, RegistryIntakeDialog.tsx, RegistryIntakeSummary.tsx, RegistryPackageFields.tsx, RegistrySkillSource.tsx, useRegistryReferences.ts; ui:constants/ aiRegistryPermissions.constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:hooks/governance/ useRegistryCreateTypes.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:api/ai/ createAIApplication.json

## RegistryAssetForm.types.ts
- 이 파일을 씀 (10): ui:components/AIRegistry/ AIRegistryAssetForm.tsx; ui:components/governance/ai-registry/ RegistryAssetField.tsx, RegistryAssetForm.constants.ts, RegistryAssetForm.tsx, RegistryAssetForm.utils.ts, RegistryIntakeSummary.tsx, RegistryPackageFields.tsx, RegistrySkillSource.tsx, useRegistryReferences.ts; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx
- 이 파일이 씀 (3): ui-core:components/application/form-field/ form-field.types.ts; ui:enums/ search.enum.ts; ui:rest/ aiRegistryAPI.ts
- 쓰는 스키마 (3): schema:entity/ai/ aiSkill.json, mcpServer.json; schema:type/ entityReference.json

## RegistryAssetForm.utils.ts
- 이 파일을 씀 (6): ui:components/governance/ai-registry/ RegistryAssetActions.tsx, RegistryAssetField.tsx, RegistryAssetForm.tsx, RegistryIntakeSummary.tsx, useRegistryReferences.ts; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx
- 이 파일이 씀 (7): ui:components/governance/ai-registry/ RegistryAssetForm.constants.ts, RegistryAssetForm.types.ts; ui:context/RuleEnforcementProvider/ RuleEnforcementProvider.interface.ts; ui:enums/ entity.enum.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ DomainFilterUtils.ts, PermissionDerivation.ts
- 쓰는 스키마 (3): schema:api/ai/ createAIApplication.json; schema:entity/policies/ policy.json; schema:type/ entityReference.json

## RegistryIntakeDialog.tsx
- 이 파일을 씀 (1): ui:components/governance/ai-registry/ RegistryAssetForm.tsx
- 이 파일이 씀 (5): ui-core:components/application/modals/ modal.tsx; ui-core:components/application/progress-steps/ progress-steps.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ShieldTick.tsx

## RegistryIntakeSummary.tsx
- 이 파일을 씀 (1): ui:components/governance/ai-registry/ RegistryAssetForm.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Stars01.tsx; ui:components/governance/ai-registry/ RegistryAssetForm.constants.ts, RegistryAssetForm.types.ts, RegistryAssetForm.utils.ts; ui:constants/ Assets.constants.ts

## RegistryPackageFields.tsx
- 이 파일을 씀 (2): ui:components/governance/ai-registry/ RegistryAssetForm.tsx; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx
- 이 파일이 씀 (9): ui-core:components/application/form-field/ form-field.tsx, form-field.types.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx, Trash01.tsx; ui:components/governance/ai-registry/ RegistryAssetForm.types.ts

## RegistrySkillPackage.utils.ts
- 이 파일을 씀 (1): ui:components/governance/ai-registry/ RegistrySkillSource.tsx
- 이 파일이 씀 (1): ui:constants/ regex.constants.ts
- 쓰는 스키마 (1): schema:entity/ai/ aiSkill.json

## RegistrySkillSource.tsx
- 이 파일을 씀 (1): ui:components/governance/ai-registry/ RegistryAssetForm.tsx
- 이 파일이 씀 (12): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/file-upload-trigger/ file-upload-trigger.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, File02.tsx, GitBranch01.tsx; ui:components/governance/ai-registry/ RegistryAssetField.tsx, RegistryAssetForm.constants.ts, RegistryAssetForm.types.ts, RegistrySkillPackage.utils.ts

## aiRegistry.module.ts
- 이 파일을 씀 (2): ui:pages/governance/ai-registry/ AIRegistryPage.tsx; ui:utils/ LeftSidebarClassBase.ts
- 이 파일이 씀 (10): ui-core:icons/ CpuChip01.tsx, LayoutGrid01.tsx, MessageTextSquare01.tsx, MlModel.tsx, Server01.tsx, Sparkle.tsx, Stars01.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts; ui:interface/ app-module.interface.ts

## useRegistryReferences.ts
- 이 파일을 씀 (2): ui:components/governance/ai-registry/ RegistryAssetField.tsx, RegistryAssetForm.tsx
- 이 파일이 씀 (7): ui:components/governance/ai-registry/ RegistryAssetForm.types.ts, RegistryAssetForm.utils.ts; ui:constants/ aiRegistryPermissions.constants.ts; ui:hooks/ useEntityRules.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ PermissionDerivation.ts, ToastUtils.ts
