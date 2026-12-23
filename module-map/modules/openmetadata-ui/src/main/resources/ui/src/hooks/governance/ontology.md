# openmetadata-ui/src/main/resources/ui/src/hooks/governance/ontology

온톨로지 스튜디오 데이터 훅. 모델과 범위 조회, 게시(useOntologyPublication), 편집 임대(lease), 초안 보호, 변경 세트 적용, 개념 바인딩, 내보내기, 설치를 다룬다.

## useNativeOntologyDataGraph.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyGraphView/ OntologyNativeDataMode.tsx
- 이 파일이 씀 (3): ui:hooks/governance/ontology/ useOntologyConceptBindings.ts; ui:rest/ ontologyAPI.ts; ui:utils/governance/ontology/ OntologyNativeDataGraph.utils.ts
- 쓰는 스키마 (2): schema:api/data/ nativeOntologyDataGraphPage.json, nativeOntologyDataGraphPageRequest.json

## useNativeOntologyInstall.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyNativeImportPanel.tsx
- 이 파일이 씀 (4): ui:enums/ permissions.enum.ts; ui:hooks/governance/ontology/ useOntologyChangeSetApply.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:utils/ StringUtils.ts
- 쓰는 스키마 (3): schema:api/data/ createOntology.json, createOntologyChangeSet.json; schema:entity/data/ ontology.json

## useOntologyChangeSetApply.ts
- 이 파일을 씀 (3): ui:components/governance/ontology/OntologyNativeLibraryDetail/ OntologyNativeLibraryDetail.tsx; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx; ui:hooks/governance/ontology/ useNativeOntologyInstall.ts
- 이 파일이 씀 (4): ui:hooks/governance/ontology/ useOntologyEditLease.ts; ui:rest/ ontologyAPI.ts; ui:utils/ EntityNameUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:api/data/ createOntologyChangeSet.json; schema:entity/data/ ontologyChangeSet.json

## useOntologyConceptBindings.ts
- 이 파일을 씀 (5): ui:components/governance/ontology/OntologyConceptInspector/ OntologyColumnBindingEditor.tsx, OntologyConceptAssets.tsx, OntologyConceptInspector.tsx, OntologyPropertyBindings.tsx; ui:hooks/governance/ontology/ useNativeOntologyDataGraph.ts
- 이 파일이 씀 (2): ui:interface/governance/ontology/ ontologyConceptBindings.types.ts; ui:rest/ ontologyAPI.ts

## useOntologyDraftGuard.ts
- 이 파일을 씀 (11): ui:components/OntologyExplorer/ OntologyImportExportMenu.tsx; ui:components/governance/ontology/OntologyAuthoringWorkspace/ OntologyDefinitionList.tsx; ui:components/governance/ontology/OntologyAxiomEditor/ OntologyAxiomEditor.tsx; ui:components/governance/ontology/OntologyConceptEditor/ OntologyConceptEditor.tsx; ui:components/governance/ontology/OntologyCreateDialog/ OntologyCreateDialog.tsx; ui:components/governance/ontology/OntologyCreateForm/ OntologyCreateForm.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx; ui:components/governance/ontology/OntologyNewClassPanel/ OntologyNewClassPanel.tsx; ui:components/governance/ontology/OntologyPropertyEditor/ OntologyPropertyEditor.tsx; ui:components/governance/ontology/OntologyStudioWorkspace/ OntologyStudioWorkspace.tsx; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (1): ui:context/OntologyDraft/ OntologyDraftContext.ts

## useOntologyEditLease.ts
- 이 파일을 씀 (4): ui:components/OntologyExplorer/ OntologyEditLeaseStatus.tsx, OntologyMemoryReviewPanel.tsx; ui:hooks/governance/ontology/ useOntologyChangeSetApply.ts; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (3): ui:rest/ ontologyAPI.ts; ui:utils/ StringUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:type/ ontologyEditLock.json

## useOntologyPublication.ts
- 이 파일을 씀 (4): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleaseHistory.tsx, OntologyReleasePanel.tsx, OntologyReleaseValidation.tsx; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (10): ui:hooks/ useApplicationStore.ts; ui:hooks/governance/ontology/ useOntologyPublication.types.ts, useOntologyPublication.utils.ts, useOntologyStudioModel.ts, useOntologyStudioScopes.ts; ui:rest/ ontologyAPI.ts, tasksAPI.ts; ui:utils/ EntityPureUtils.ts, TaskUtils.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:api/tasks/ createTask.json; schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ ontologyState.json

## useOntologyPublication.types.ts
- 이 파일을 씀 (5): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.types.ts, OntologyReleasePanel.utils.ts, OntologyReleaseReviewers.tsx; ui:hooks/governance/ontology/ useOntologyPublication.ts, useOntologyPublication.utils.ts
- 쓰는 스키마 (5): schema:api/data/ captureOntologyRelease.json, ontologyReleaseReview.json; schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ ontologyState.json

## useOntologyPublication.utils.ts
- 이 파일을 씀 (2): ui:components/governance/ontology/OntologyReleasePanel/ OntologyReleasePanel.utils.ts; ui:hooks/governance/ontology/ useOntologyPublication.ts
- 이 파일이 씀 (2): ui:hooks/governance/ontology/ useOntologyPublication.types.ts; ui:rest/ ontologyAPI.ts
- 쓰는 스키마 (6): schema:api/data/ captureOntologyRelease.json, ontologyReleaseReview.json; schema:entity/data/ ontology.json, ontologyRelease.json; schema:type/ ontologyPublicationStatus.json, ontologyState.json

## useOntologyReleaseExport.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.tsx
- 이 파일이 씀 (2): ui:rest/ ontologyAPI.ts, ontologyExport.constants.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseExportOptions.json; schema:entity/data/ ontologyRelease.json

## useOntologyReleaseShacl.ts
- 이 파일을 씀 (1): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyReleaseExportModal.tsx
- 이 파일이 씀 (3): ui:rest/ ontologyAPI.ts, ontologyExport.constants.ts; ui:utils/ ToastUtils.ts
- 쓰는 스키마 (2): schema:api/data/ ontologyReleaseExportOptions.json, ontologyReleaseValidation.json

## useOntologyStudioModel.ts
- 이 파일을 씀 (5): ui:components/OntologyExplorer/ OntologyVisualQueryBuilder.tsx; ui:components/governance/ontology/OntologyAxiomWorkspace/ OntologyAxiomWorkspace.tsx; ui:components/governance/ontology/OntologyGraphView/ OntologyGraphView.tsx; ui:hooks/governance/ontology/ useOntologyPublication.ts; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (3): ui:rest/ ontologyAPI.ts; ui:utils/governance/ontology/ OntologyPaging.utils.ts, OntologyStudioModel.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ ontology.json

## useOntologyStudioScopes.ts
- 이 파일을 씀 (4): ui:components/governance/ontology/OntologyReleaseExportModal/ OntologyNativeImportPanel.tsx; ui:components/governance/ontology/OntologyStudioScopeMenu/ OntologyStudioScopeMenu.tsx; ui:hooks/governance/ontology/ useOntologyPublication.ts; ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (5): ui:hooks/ useApplicationStore.ts; ui:rest/ glossaryAPI.ts, ontologyAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/governance/ontology/ OntologyPaging.utils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, ontology.json

## useOntologyUnpublishedCount.ts
- 이 파일을 씀 (1): ui:pages/OntologyExplorerPage/ OntologyExplorerPage.tsx
- 이 파일이 씀 (5): ui:enums/ permissions.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ permissionAPI.ts; ui:utils/ PermissionDerivation.ts, PermissionsUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ ontology.json; schema:entity/policies/accessControl/ resourcePermission.json
