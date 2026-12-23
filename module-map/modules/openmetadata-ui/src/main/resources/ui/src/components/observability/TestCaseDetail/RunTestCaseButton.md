# openmetadata-ui/src/main/resources/ui/src/components/observability/TestCaseDetail/RunTestCaseButton

테스트 케이스 실행 버튼. RunTestCaseButton 과 getRunnablePipeline, getTriggerPermissions, getRunDisabledReasonKey 가 실행할 파이프라인, 권한, 진행 상태를 판단한다.

## RunTestCaseButton.tsx
- 이 파일을 씀 (1): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx
- 이 파일이 씀 (12): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.utils.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.constants.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ EntityPureUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:api/services/ingestionPipelines/ runIngestionPipelineForEntity.json; schema:entity/policies/ policy.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json

## RunTestCaseButton.utils.ts
- 이 파일을 씀 (1): ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.tsx
- 이 파일이 씀 (2): ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json
