# openmetadata-ui/src/main/resources/ui/src/components/common/DeleteWidget

삭제 UI. DeleteEntityModal 과 DeleteEntityPopover 로 소프트/하드 삭제를 고르고 useEntityDelete 가 삭제 요청과 토스트를 처리한다.

## DeleteEntityModal.tsx
- 이 파일을 씀 (7): ui:components/Database/Profiler/DataQualityTab/ DataQualityTab.tsx; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/Settings/Bot/BotListV1/ BotListV1.component.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/governance/ontology/OntologyAuthoringWorkspace/ OntologyDefinitionList.tsx; ui:components/integration/ConnectionServiceDetailsPage/ ConnectionServiceDetailsPage.tsx; ui:pages/UserListPage/ UserListPageV1.tsx
- 이 파일이 씀 (14): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Trash01.tsx; ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/common/DeleteWidget/ DeleteWidget.interface.ts; ui:context/AsyncDeleteProvider/ AsyncDeleteProvider.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ miscAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/DeleteWidget/ DeleteWidgetClassBase.ts

## DeleteEntityPopover.tsx
- 이 파일을 씀 (12): ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlPoliciesPanel.tsx, AccessControlPolicyDetail.tsx, AccessControlRoleDetail.tsx, AccessControlRolesPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/bots/ BotDetailPanel.tsx, BotsListPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx, MembersUsersPanel.tsx, useMembersUserDetailHeader.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx, NotificationAlertsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/personas/ PersonaDetail.tsx
- 이 파일이 씀 (5): ui-core:components/application/confirm-popover/ confirm-popover.tsx; ui-core:components/base/radio-buttons/ radio-buttons.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/DeleteWidget/ DeleteWidget.interface.ts, useEntityDelete.ts

## DeleteWidget.interface.ts
- 이 파일을 씀 (8): ui:components/common/DeleteWidget/ DeleteEntityModal.tsx, DeleteEntityPopover.tsx, useEntityDelete.ts; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.interface.ts, ManageButton.tsx; ui:context/AsyncDeleteProvider/ AsyncDeleteProvider.interface.ts, AsyncDeleteProvider.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts

## useEntityDelete.ts
- 이 파일을 씀 (1): ui:components/common/DeleteWidget/ DeleteEntityPopover.tsx
- 이 파일이 씀 (7): ui:components/Auth/AuthProviders/ AuthProvider.tsx; ui:components/common/DeleteWidget/ DeleteWidget.interface.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ miscAPI.ts; ui:utils/ ToastUtils.ts; ui:utils/DeleteWidget/ DeleteWidgetClassBase.ts
