# 영역: ui-components-PendingChanges

엔티티의 승인 대기 중인 변경 사항을 보여 주는 PendingChanges 컴포넌트 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/PendingChanges
자산의 승인 대기 변경 요청 표시기(ChangeRequestsIndicator). Enforce 모드 워크플로가 걸린 자산 유형의 대기 요청을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChangeRequestsIndicator.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:rest, schema:governance/changeRequest, ui-core:components/base/badges

## ui:components/PendingChanges/ChangeRequestChanges
변경 요청이 제안하는 내용을 필드별로 보여 주는 컴포넌트. buildChangeSections 가 추가, 삭제, 이전 값을 구분하고 ById 는 리뷰 태스크의 활성 리비전을 읽는다.
- 파일 3개
- 이어진 모듈: schema:governance/changeRequest, ui-core:components/base/badges, ui:utils, ui-core:components/foundations

## ui:components/PendingChanges/ChangeRequestTools
변경 요청 도구(ChangeRequestTools). RequestHistory 가 요청의 리비전, 검토 결정, 수명주기 이벤트를 보여 준다.
- 파일 1개
- 이어진 모듈: schema:governance/changeRequest, ui-core:components/foundations, ui:components/PendingChanges/ReviewPendingChanges, ui:rest

## ui:components/PendingChanges/ReviewPendingChanges
대기 변경 검토 모달(ReviewPendingChangesModal). 요청별 리뷰 태스크와 결정 가능 여부를 읽고 필드별 제안에 대한 투표와 충돌을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ReviewPendingChanges.utils.ts, ReviewPendingChangesModal.component.tsx); 새 이름: PropertyChange, ElementChange, elementChanges
- 이어진 모듈: schema:governance/changeRequest, ui-core:icons, ui:utils, ui-core:components/base/badges
