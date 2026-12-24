# openmetadata-ui/src/main/resources/ui/src/components/PendingChanges/ReviewPendingChanges

대기 변경 검토 모달(ReviewPendingChangesModal). 요청별 리뷰 태스크와 결정 가능 여부를 읽고 필드별 제안에 대한 투표와 충돌을 처리한다.

## ReviewPendingChanges.utils.ts
- 이 파일을 씀 (1): ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChangesModal.component.tsx
- 이 파일이 씀 (1): ui:components/PendingChanges/ChangeRequestChanges/ ChangeRequestChanges.utils.ts
- 쓰는 스키마 (3): schema:api/tasks/ resolveTask.json; schema:governance/changeRequest/ approvalDecision.json, changeRequest.json

## ReviewPendingChangesModal.component.tsx
- 이 파일을 씀 (1): ui:components/PendingChanges/ ChangeRequestsIndicator.component.tsx
- 이 파일이 씀 (27): ui-core:components/application/hover-card/ hover-card.tsx; ui-core:components/application/modals/ modal.tsx; ui-core:components/base/badges/ badge-types.ts, badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/select/ select-native.tsx; ui-core:components/foundations/ dot-icon.tsx, typography.tsx; ui-core:icons/ AlertCircle.tsx, Check.tsx, XClose.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionModal.interface.ts; ui:components/Entity/Task/TaskTab/ TaskTab.utils.ts; ui:components/PendingChanges/ChangeRequestTools/ ChangeRequestTools.component.tsx; ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChanges.utils.ts, ReviewPendingChangesModal.interface.ts; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ changeRequestsAPI.ts, tasksAPI.ts; ui:utils/ Fqn.ts, TaskNavigationUtils.ts, ToastUtils.ts; ui:utils/Assets/ AssetsUtils.tsx; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/tasks/ task.json; schema:governance/changeRequest/ changeRequest.json

## ReviewPendingChangesModal.interface.ts
- 이 파일을 씀 (1): ui:components/PendingChanges/ReviewPendingChanges/ ReviewPendingChangesModal.component.tsx
- 쓰는 스키마 (1): schema:governance/changeRequest/ changeRequest.json
