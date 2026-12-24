# openmetadata-ui/src/main/resources/ui/src/pages/IntakeForms

Intake Form(수집 양식) 관리 페이지. IntakeFormsPage 와 IntakeFormsTable 로 목록을 보이고 IntakeFormDesignerModal 에서 양식을 설계하며 intakeFormFields 가 엔티티별 기본 필드를 정의한다.

## IntakeFormClassBase.ts
- 이 파일을 씀 (1): ui:pages/IntakeForms/ IntakeFormDesignerBody.tsx
- 이 파일이 씀 (1): ui:pages/IntakeForms/ intakeFormFields.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## IntakeFormDesignerBody.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceIntakeFormPage.tsx; ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx
- 이 파일이 씀 (14): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:pages/IntakeForms/ IntakeFormClassBase.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ IntakeFormUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:api/governance/ createIntakeForm.json; schema:entity/ type.json; schema:governance/ intakeForm.json

## IntakeFormDesignerModal.interface.ts
- 이 파일을 씀 (1): ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## IntakeFormDesignerModal.tsx
- 이 파일을 씀 (1): ui:pages/IntakeForms/ IntakeFormsPage.tsx
- 이 파일이 씀 (9): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/DeprecatedFeatureBadge/ DeprecatedFeatureBadge.tsx; ui:components/common/atoms/drawer/ useDrawerFooter.tsx, useDrawerHeader.tsx; ui:pages/IntakeForms/ IntakeFormDesignerBody.tsx, IntakeFormDesignerModal.interface.ts; ui:utils/ IntakeFormUtils.ts

## IntakeFormsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (20): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ChevronDown.tsx, FileCheck02.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/DeprecatedFeatureBadge/ DeprecatedFeatureBadge.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts; ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx, IntakeFormsTable.tsx; ui:rest/ intakeFormsAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, IntakeFormUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## IntakeFormsTable.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceIntakeList.tsx; ui:pages/IntakeForms/ IntakeFormsPage.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/application/table/ table.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx, Trash01.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ constants.ts; ui:utils/ IntakeFormUtils.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## intakeFormFields.ts
- 이 파일을 씀 (2): ui:components/Entity/Task/MetadataCompletionTask/ MetadataCompletionTask.utils.ts; ui:pages/IntakeForms/ IntakeFormClassBase.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json
