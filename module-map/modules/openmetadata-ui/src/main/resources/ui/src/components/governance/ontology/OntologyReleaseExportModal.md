# openmetadata-ui/src/main/resources/ui/src/components/governance/ontology/OntologyReleaseExportModal

온톨로지 릴리스 내보내기와 네이티브 가져오기 화면. 내보내기 형식 카드(ONTOLOGY_RELEASE_EXPORT_FORMATS)와 SHACL, 가져오기 파일 검출·파싱 reducer(nativeImportReducer)를 다룬다.

## OntologyNativeImportPanel.tsx
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyNativeImportDialog/ OntologyNativeImportDialog.tsx; ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.tsx
- 이 파일이 씀 (26): ui-core:/ index.ts; ui-core:components/application/file-upload/ file-upload.tsx; ui-core:components/application/progress-steps/ progress-steps.tsx; ui-core:components/base/alert/ alert.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/file-upload-trigger/ file-upload-trigger.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Upload01.tsx; ui:components/governance/ontology/OntologyNativeLibraryDetail/ OntologyNativeLibraryDetail.utils.ts; ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyNativeImportPanel.utils.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ permissions.enum.ts; ui:hooks/ authHooks.ts, useAppMode.ts, useApplicationStore.ts; ui:hooks/governance/ontology/ useNativeOntologyInstall.ts, useOntologyStudioScopes.ts; ui:rest/ ontologyAPI.ts; ui:utils/ EntityNameUtils.ts, PermissionsUtils.ts, StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (3): schema:api/data/ nativeOntologyImportSummary.json; schema:entity/data/ ontology.json; schema:entity/policies/ policy.json

## OntologyNativeImportPanel.utils.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyNativeImportPanel.tsx
- 이 파일이 씀 (3): ui:components/Glossary/AddGlossary/ AddGlossary.utils.ts; ui:rest/ ontologyAPI.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (4): schema:api/data/ createOntology.json, createOntologyChangeSet.json, nativeOntologyImportSummary.json; schema:entity/data/ ontology.json

## OntologyReleaseExportContent.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.tsx
- 이 파일이 씀 (12): ui-core:components/base/alert/ alert.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.constants.ts, OntologyReleaseExportModal.types.ts, OntologyReleaseExportShacl.tsx; ui:hooks/ useAppMode.ts; ui:rest/ ontologyExport.constants.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyReleaseValidation.json

## OntologyReleaseExportModal.constants.ts
- 이 파일을 씀 (3): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportContent.tsx, OntologyReleaseExportModal.tsx, OntologyReleaseExportModal.types.ts
- 이 파일이 씀 (1): ui:rest/ ontologyExport.constants.ts

## OntologyReleaseExportModal.tsx
- 이 파일을 씀 (1): ui:components/OntologyExplorer/ OntologyImportExportMenu.tsx
- 이 파일이 씀 (20): ui-core:components/application/modals/ modal.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx, close-button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Download01.tsx, SwitchVertical01.tsx; ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyNativeImportPanel.tsx, OntologyReleaseExportContent.tsx, OntologyReleaseExportModal.constants.ts, OntologyReleaseExportModal.types.ts, OntologyReleaseExportModal.utils.ts; ui:hooks/ useAppMode.ts; ui:hooks/governance/ontology/ useOntologyReleaseExport.ts, useOntologyReleaseShacl.ts; ui:rest/ ontologyExport.constants.ts; ui:utils/ EntityNameUtils.ts; ui:utils/Export/ ExportUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontology.json

## OntologyReleaseExportModal.types.ts
- 이 파일을 씀 (3): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportContent.tsx, OntologyReleaseExportModal.tsx, OntologyReleaseExportModal.utils.ts
- 이 파일이 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.constants.ts
- 쓰는 스키마 (1): schema:api/data/ ontologyReleaseExportOptions.json

## OntologyReleaseExportModal.utils.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.tsx
- 이 파일이 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.types.ts
- 쓰는 스키마 (1): schema:entity/data/ ontologyRelease.json

## OntologyReleaseExportShacl.tsx
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportContent.tsx
- 이 파일이 씀 (4): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx
- 쓰는 스키마 (1): schema:api/data/ ontologyReleaseValidation.json
