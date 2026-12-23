# openmetadata-ui-core-components/src/main/resources/ui/src/components/application/owner

UI 코어 컴포넌트의 소유자(Owner) 표시. Owner 컴포넌트와 OwnerChip, OwnerAvatarStack, OwnerInheritedBadge 가 소유자 목록과 상속 표시를 그리고 owner-renderer 가 앱 전역 렌더러와 링크를 등록한다.

## owner-avatar-stack.tsx
- 이 파일을 씀 (2): ui-core:components/ index.ts; ui-core:components/application/owner/ owner.tsx
- 이 파일이 씀 (4): ui-core:components/application/owner/ owner-chip.tsx, owner.types.ts; ui-core:components/base/avatar/ avatar-group.tsx; ui-core:utils/ cx.ts

## owner-chip.tsx
- 이 파일을 씀 (7): ui-core:components/ index.ts; ui-core:components/application/owner/ owner-avatar-stack.tsx, owner-overflow-popover-content.tsx, owner.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed/ ActivityOwnersFeed.tsx; ui:components/AuditLog/ AuditLogList.component.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentList.tsx
- 이 파일이 씀 (7): ui-core:components/application/owner/ owner-inherited-badge.tsx, owner-renderer.ts, owner.types.ts; ui-core:components/base/avatar/ avatar.tsx; ui-core:icons/ Teams.tsx, User01.tsx; ui-core:utils/ cx.ts

## owner-inherited-badge.tsx
- 이 파일을 씀 (2): ui-core:components/application/owner/ owner-chip.tsx; ui-core:components/base/avatar/ avatar-group.tsx
- 이 파일이 씀 (4): ui-core:components/base/avatar/ avatar.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ InheritedBadge.tsx; ui-core:utils/ cx.ts

## owner-overflow-popover-content.tsx
- 이 파일을 씀 (1): ui-core:components/base/avatar/ avatar-group.tsx
- 이 파일이 씀 (3): ui-core:/ types.ts; ui-core:components/application/owner/ owner-chip.tsx; ui-core:components/base/divider/ divider.tsx

## owner-renderer.ts
- 이 파일을 씀 (5): ui-core:components/ index.ts; ui-core:components/application/owner/ owner-chip.tsx; ui-core:components/application/user/ user-badge.tsx; ui-core:components/base/avatar/ avatar-group.tsx; ui:/ index.tsx
- 이 파일이 씀 (2): ui-core:/ types.ts; ui-core:components/application/owner/ owner.types.ts

## owner-utils.ts
- 이 파일을 씀 (8): ui-core:components/ index.ts; ui-core:components/application/context-card/ context-card.types.ts; ui-core:components/application/owner/ owner.tsx, owner.types.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailSummary.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsTable.tsx, IncidentList.tsx; ui:utils/Owner/ ownerConversionUtils.ts
- 이 파일이 씀 (1): ui-core:/ types.ts

## owner.tsx
- 이 파일을 씀 (54): ui-core:components/ index.ts; ui-core:components/application/context-card/ context-card.tsx; ui-core:stories/ Owner.stories.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed/ ActivityOwnersFeed.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCardFromTask.component.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:components/ContextCenter/ArticleDetailHeader/ ArticleDetailHeader.component.tsx; ui:components/ContextCenter/DocumentsView/ DocumentGovernanceCard.tsx; ui:components/DataAssetSummaryPanelV1/ DataAssetSummaryPanelV1.tsx; ui:components/DataAssets/CommonWidgets/widgets/ OwnerWidget.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/DataAssets/DataAssetsVersionHeader/ DataAssetsVersionHeader.tsx; ui:components/DataContract/ContractDetailTab/ ContractDetail.tsx; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ IncidentManagerPageHeader.component.tsx; ui:components/DataQuality/TestSuite/TestSuiteList/ TestSuitesTable.component.tsx; ui:components/Database/Profiler/TestSummaryCustomTooltip/ TestSummaryCustomTooltip.component.tsx; ui:components/Database/TableQueries/TableQueryRightPanel/ TableQueryRightPanel.component.tsx; ui:components/Domain/DomainTabs/DocumentationTab/ DocumentationTab.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/Entity/Task/TaskTabIncidentManagerHeader/ TasktabIncidentManagerHeaderNewFromTask.tsx; ui:components/Explore/EntitySummaryPanel/DataProductSummary/ DataProductSummary.component.tsx; ui:components/Explore/EntitySummaryPanel/DataQualityTab/ DataQualityTab.tsx; ui:components/Explore/EntitySummaryPanel/DomainSummary/ DomainSummary.component.tsx; ui:components/Explore/EntitySummaryPanel/GlossaryTermSummary/ GlossaryTermSummary.component.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx; ui:components/IncidentManager/ IncidentManagerTable.component.tsx; ui:components/KnowledgeCenter/KnowledgePageSummary/ KnowledgePageSummary.tsx; ui:components/KnowledgeCenter/KnowledgePageVersion/ KnowledgePageVersion.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ TopicRowOwners.tsx; ui:components/Settings/Services/AddIngestion/IngestionOwnersField/ IngestionOwnersField.tsx; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsInfo.component.tsx; ui:components/common/TableDataCardV2/ TableDataCardV2.tsx; ui:components/common/atoms/domain/ui/ domainFieldRenderers.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamInfoWidgets.tsx; ui:components/discovery/personal-space/Profile/tabs/notification/ NotificationAlertDetail.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssetCard.tsx; ui:components/integration/ConnectionServiceDetailsPage/DataAssetHeaderDetailsRow/ DataAssetHeaderDetailsRow.tsx; ui:components/integration/ConnectionsPage/ ConnectionsListView.tsx, ServiceConnectionCard.tsx; ui:components/observability/Alerts/ AlertDetailsPage.tsx; ui:components/observability/TestSuiteDetail/ TestSuiteDetail.tsx; ui:components/platform/ai-shell/GlobalSearch/ AssetSummaryPanel.tsx; ui:pages/AlertDetailsPage/components/ AlertDetailsContent.tsx; ui:pages/TestSuiteDetailsPage/ TestSuiteDetailsPage.component.tsx; ui:pages/data-contract/DataContractVersionPage/ DataContractVersionPage.tsx; ui:utils/ DataAssetSummaryPanelUtils.tsx, EntityVersionUtils.tsx, LazyTagComponents.tsx, TableColumn.util.tsx; ui:utils/GenericWidget/ GenericWidgetUtils.tsx; ui:utils/GlossaryTerm/ GlossaryTermWidgetUtils.tsx
- 이 파일이 씀 (9): ui-core:components/application/owner/ owner-avatar-stack.tsx, owner-chip.tsx, owner-utils.ts, owner.types.ts; ui-core:components/application/popover/ popover.tsx; ui-core:components/foundations/ typography.tsx; ui-core:i18n/ useCoreTranslation.ts; ui-core:icons/ User01.tsx; ui-core:utils/ cx.ts

## owner.types.ts
- 이 파일을 씀 (6): ui-core:components/ index.ts; ui-core:components/application/owner/ owner-avatar-stack.tsx, owner-chip.tsx, owner-renderer.ts, owner.tsx; ui-core:components/base/avatar/ avatar-group.tsx
- 이 파일이 씀 (2): ui-core:/ types.ts; ui-core:components/application/owner/ owner-utils.ts
