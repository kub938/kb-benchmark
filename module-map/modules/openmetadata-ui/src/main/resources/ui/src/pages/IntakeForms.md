# openmetadata-ui/src/main/resources/ui/src/pages/IntakeForms

인테이크 폼 관리 페이지. IntakeFormsPage 가 폼 목록을 보이고, IntakeFormDesignerModal 이 엔티티별 기본 필드(intakeFormFields)로 폼을 설계한다.

## IntakeFormClassBase.ts
- 이 파일을 씀 (1): ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx
- 이 파일이 씀 (1): ui:pages/IntakeForms/ intakeFormFields.ts
- 쓰는 스키마 (1): schema:governance/ intakeForm.json

## IntakeFormDesignerModal.interface.ts
- 이 파일을 씀 (1): ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## IntakeFormDesignerModal.tsx
- 이 파일을 씀 (1): ui:pages/IntakeForms/ IntakeFormsPage.tsx
- 이 파일이 씀 (18): ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/Loader/ Loader.tsx; ui:pages/IntakeForms/ IntakeFormClassBase.ts, IntakeFormDesignerModal.interface.ts, intakeFormFields.ts; ui:rest/ metadataTypeAPI.ts; ui:utils/ IntakeFormUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:api/governance/ createIntakeForm.json; schema:entity/ type.json; schema:governance/ intakeForm.json

## IntakeFormsPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (21): ui-core:/ index.ts; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/dropdown/ dropdown.tsx; ui-core:components/base/toggle/ toggle.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui:components/PageHeader/ PageHeader.component.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/EmptyPlaceholder/ CreatePlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:pages/IntakeForms/ IntakeFormDesignerModal.tsx; ui:rest/ intakeFormsAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, IntakeFormUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/governance/ createIntakeForm.json; schema:governance/ intakeForm.json

## intakeFormFields.ts
- 이 파일을 씀 (2): ui:pages/IntakeForms/ IntakeFormClassBase.ts, IntakeFormDesignerModal.tsx
- 쓰는 스키마 (1): schema:governance/ intakeForm.json
