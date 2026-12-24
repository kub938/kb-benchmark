# openmetadata-ui/src/main/resources/ui/src/components/observability/TestCaseDetail/RunTestCaseButton

테스트 케이스 상세의 실행 버튼 RunTestCaseButton. useRunTestCase 가 권한, 실행 가능한 파이프라인(getRunnablePipeline), 진행 중 여부와 비활성 사유를 계산한다.

## RunTestCaseButton.tsx
- 이 파일을 씀 (1): ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ Play.tsx; ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.utils.ts, useRunTestCase.ts
- 쓰는 스키마 (1): schema:tests/ testCase.json

## RunTestCaseButton.utils.ts
- 이 파일을 씀 (3): ui:components/DataQuality/IncidentManager/RunExecutionError/ RunExecutionError.tsx; ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.tsx, useRunTestCase.ts
- 이 파일이 씀 (2): ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:utils/ PermissionsUtils.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## useRunTestCase.ts
- 이 파일을 씀 (2): ui:components/DataQuality/IncidentManager/RunExecutionError/ RunExecutionError.tsx; ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.tsx
- 이 파일이 씀 (10): ui:components/observability/TestCaseDetail/RunTestCaseButton/ RunTestCaseButton.utils.ts; ui:constants/ Ingestions.constant.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ ingestionPipelineAPI.ts; ui:utils/ EntityPureUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (4): schema:api/services/ingestionPipelines/ runIngestionPipelineForEntity.json; schema:entity/policies/ policy.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCase.json
