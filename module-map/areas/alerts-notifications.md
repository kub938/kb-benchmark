# 영역: alerts-notifications

알림(Alert) 규칙, 대상(destination), 관측성 알림의 목록, 상세, 생성 폼을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Alerts
알림 규칙 화면의 클래식 규칙 영역. ClassicAlertRuleSection, getClassicRuleItems, 규칙 목록의 안정적인 React 키를 만드는 useAlertRuleKeys 훅을 둔다.
- 파일 3개
- 이어진 모듈: ui:components/observability/Alerts, schema:events, ui-core:, ui-core:components/base/box

## ui:components/Alerts/AlertDetails/AlertConfigDetails
알림(Alert) 상세의 설정 정보 영역. AlertConfigDetails 컴포넌트와 AlertConfigLoadingState 타입을 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertConfigDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, schema:events, ui:context/PermissionProvider

## ui:components/Alerts/AlertDetails/AlertDiagnosticInfo
알림 상세의 진단 정보 탭 AlertDiagnosticInfoTab 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDiagnosticInfoTab.tsx); 이름은 그대로
- 이어진 모듈: schema:events/api, ui-core:components/base/buttons, ui-core:components/base/card, ui-core:components/base/grid

## ui:components/Alerts/AlertDetails/AlertRecentEventsTab
알림 상세의 최근 이벤트 탭. AlertRecentEventsTab 이 AlertEventDetailsToDisplay 형태로 이벤트를 보여준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertRecentEventsTab.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:utils/Alerts, schema:events/api

## ui:components/Alerts/AlertFormSourceItem
알림 폼의 소스 선택 항목 AlertFormSourceItem 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AlertFormSourceItem.interface.ts, AlertFormSourceItem.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils/Alerts, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/Alerts/AlertSourcePicker
알림의 소스 선택 UI. AlertSourcePicker가 한 알림에 여러 소스를 종류별로 묶어 고르게 한다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:events/api, ui-core:, ui-core:components/base/alert

## ui:components/Alerts/DestinationFormItem
알림(Alert) 설정의 대상(Destination) 입력 항목. 외부 대상 유형 판별(hasExternalDestination), 테스트 가능 대상 추출, 폼 필드 등록·검증 브리지가 있다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(DestinationFormItem.component.tsx, DestinationFormItem.constants.ts, DestinationFormItem.utils.ts, DestinationFormItemFormBridge.tsx); 새 이름: DESTINATIONS_MIN_COUNT_ERROR_PATH, isTestableExternalDestination, alignDestinationsWithTestStatus
- 이어진 모듈: ui:components/discovery/personal-space/Profile/tabs/notification, schema:events, ui:constants, ui:pages/AddObservabilityPage

## ui:components/Alerts/DestinationFormItem/DestinationSelectItem
알림 대상 유형을 고르는 DestinationSelectItem. buildGroupedOptions로 대상 옵션을 그룹으로 묶어 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DestinationSelectItem.interface.ts, DestinationSelectItem.tsx, DestinationSelectItem.utils.ts); 이름은 그대로
- 이어진 모듈: schema:events, ui:utils, ui:utils/Alerts, ui-core:

## ui:components/Alerts/DestinationFormItem/DestinationSelectItem/DestinationConfigField
알림 대상별 설정 입력 DestinationConfigField. isValidEmailAddress로 이메일을 검증하고 펼쳐진 설정 키를 계산한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DestinationConfigField.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/input, ui-core:icons, ui:constants, schema:events

## ui:components/Alerts/DestinationFormItem/TeamAndUserSelectItem
알림(Alert) 대상 폼에서 팀과 사용자를 고르는 선택 항목 컴포넌트. TeamAndUserSelectItem 과 TeamAndUserSelectItemProps 를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TeamAndUserSelectItem.interface.ts, TeamAndUserSelectItem.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/AsyncSelectList, ui-core:components/application/popover, ui-core:components/base/badges, ui-core:components/base/checkbox

## ui:components/Alerts/FQNListSelect
알림에서 FQN 목록을 고르는 FQNListSelect 컴포넌트와 와일드카드 FQN을 풀어 주는 resolveWildcardFqns 유틸을 둔다.
- 파일 2개
- 이어진 모듈: ui:enums, ui:utils, ui-core:, ui-core:components/base/box

## ui:components/Alerts/ObservabilityFormFiltersItem
옵저버빌리티 알림 폼에서 필터 조건을 설정하는 ObservabilityFormFiltersItem 컴포넌트와 ObservabilityFormFiltersItemProps 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ObservabilityFormFiltersItem.interface.ts, ObservabilityFormFiltersItem.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Alerts, ui:components/Alerts/AlertDetails/AlertConfigDetails, ui:components/observability/Alerts, ui:pages/AddObservabilityPage/components

## ui:components/Alerts/ObservabilityFormTriggerItem
옵저버빌리티 알림 폼에서 알림을 일으키는 트리거 조건을 설정하는 ObservabilityFormTriggerItem 컴포넌트와 Props 타입.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ObservabilityFormTriggerItem.interface.ts, ObservabilityFormTriggerItem.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Alerts, ui:components/Alerts/AlertDetails/AlertConfigDetails, ui:components/observability/Alerts, ui:pages/AddObservabilityPage/components

## ui:components/Settings/Alerts/AlertsDetails
알림(Alert) 상세 화면. AlertDetailsComponent 가 알림 설정과 정보를 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDetails.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/PageHeader, ui:components/common/TitleBreadcrumb, ui:utils/Alerts, schema:events

## ui:pages/AddObservabilityPage
관측성(Observability) 알림을 추가하는 AddObservabilityPage. 리소스 설명자 변환 유틸과 폼 관련 타입을 포함한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AddObservabilityPage.interface.ts, AddObservabilityPage.tsx, ObservabilityAlertForm.utils.ts); 새 이름: UseAlertFormDataOptions, UseAlertFormDataReturn; 없어진 이름: UseObservabilityAlertFormOptions, ModifiedWebhookConfig, ModifiedDestination, ModifiedEventSubscription, ModifiedCreateEventSubscription, UseObservabilityAlertFormReturn, ObservabilityAlertFormProps, ObservabilityAlertFormFieldsProps
- 이어진 모듈: ui:components/observability/Alerts, ui:pages/AddObservabilityPage/hooks, schema:events, ui:pages/AddObservabilityPage/components

## ui:pages/AddObservabilityPage/components
관측성 알림 생성 폼 컴포넌트 ObservabilityAlertForm 과 입력 필드 묶음 ObservabilityAlertFormFields.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ObservabilityAlertForm.tsx, ObservabilityAlertFormFields.tsx); 이름은 그대로
- 이어진 모듈: ui:components/observability/Alerts, ui:pages/AddObservabilityPage, ui-core:components/base/box, ui-core:components/base/form

## ui:pages/AddObservabilityPage/hooks
관찰성 알림 추가 페이지의 폼 훅. useAlertFormData, useAlertResources, useObservabilityAlertForm 이 알림 소스, 템플릿, 저장을 처리한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(useAlertFormData.ts, useAlertResources.ts, useObservabilityAlertForm.ts, useObservabilityAlertResources.ts); 새 이름: UseObservabilityAlertFormOptions, UseObservabilityAlertFormReturn, ObservabilityAlertFormProps, ObservabilityAlertFormFieldsProps, useSelectedAlertSources; 없어진 이름: useSelectedAlertTrigger
- 이어진 모듈: ui:pages/AddObservabilityPage, ui:utils, ui:rest, ui:constants

## ui:pages/AlertDetailsPage
알림(Alert) 상세 페이지 AlertDetailsPage. 설정, 최근 이벤트 등 탭과 AlertDetailsPageProps 를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDetailsPage.interface.ts); 없어진 이름: AlertDetailsPermissions
- 이어진 모듈: ui:components/AppRouter, ui:pages/AlertDetailsPage/components, ui:pages/AlertDetailsPage/hooks, ui:components/PageLayoutV1

## ui:pages/AlertDetailsPage/components
알림 상세 화면의 본문을 그리는 AlertDetailsContent 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDetailsContent.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:enums, ui:pages/AlertDetailsPage, schema:events

## ui:pages/AlertDetailsPage/hooks
알림 상세 페이지의 상태와 동작을 묶은 useAlertDetailsPage 훅.
- 파일 1개
- 이어진 모듈: ui:enums, ui:pages/AlertDetailsPage, ui:components/Alerts/AlertDetails/AlertConfigDetails, ui:components/Alerts/AlertDetails/AlertDiagnosticInfo

## ui:pages/NotificationListPage
알림 목록 페이지. NotificationListPage.tsx 가 사용자의 알림을 목록으로 보여준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NotificationListPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui-core:components/base/buttons

## ui:pages/ObservabilityAlertsPage
관측성 알림 페이지. ObservabilityAlertsPage.tsx 가 알림 목록 화면을 구성하고, 상수와 utils 가 표 열 배치 클래스를 정한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ObservabilityAlertsPage.interface.ts, ObservabilityAlertsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:pages/ObservabilityAlertsPage/components, ui:components/observability/Alerts, ui:pages/ObservabilityAlertsPage/hooks, schema:events

## ui:pages/ObservabilityAlertsPage/components
관측성 알림 목록의 구성 요소. ObservabilityAlertsHeader, ObservabilityAlertsTable, ObservabilityAlertActions 가 머리말·표·행 작업을 그린다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ObservabilityAlertActions.tsx, ObservabilityAlertsHeader.tsx, ObservabilityAlertsTable.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:pages/ObservabilityAlertsPage, ui-core:components/base/buttons, schema:events

## ui:pages/ObservabilityAlertsPage/hooks
관측성 알림 페이지용 훅. useObservabilityAlerts 가 알림 목록 조회와 권한, 삭제 같은 상태와 동작을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useObservabilityAlerts.ts); 이름은 그대로
- 이어진 모듈: ui:pages/ObservabilityAlertsPage, ui:utils, ui:context/PermissionProvider, schema:events
