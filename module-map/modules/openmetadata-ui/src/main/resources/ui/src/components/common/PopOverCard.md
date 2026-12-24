# openmetadata-ui/src/main/resources/ui/src/components/common/PopOverCard

엔티티, 사용자, 팀 위에 마우스를 올리면 뜨는 팝오버 카드 모듈. UserPopOverCard, EntityPopOverCard 와 UserRoles, UserTeams, TeamPopoverContent 가 내용을 채운다.

## EntityPopOverCard.tsx
- 이 파일을 씀 (11): ui:components/ActivityFeed/ActivityFeedCard/FeedCardHeader/ FeedCardHeader.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardHeader/ FeedCardHeaderV2.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCard.component.tsx, TaskFeedCardFromTask.component.tsx, TaskFeedCardNew.component.tsx; ui:components/Entity/EntityLineage/ CanvasButtonPopover.component.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/LineageTable/ LineageTable.tsx; ui:components/common/MarkdownEditor/EntityMarkdownLink/ EntityMarkdownLink.tsx; ui:components/common/MarkdownEditor/EntityPill/ EntityPill.tsx
- 이 파일이 씀 (8): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/ExploreV1/ExploreSearchCard/ ExploreSearchCard.tsx; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/Loader/ Loader.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## PopoverContent.component.tsx
- 이 파일을 씀 (1): ui:components/common/PopOverCard/ UserPopOverCard.tsx
- 이 파일이 씀 (6): ui:components/common/Loader/ Loader.tsx; ui:components/common/PopOverCard/ UserPopOverCard.interface.ts, UserRoles.component.tsx, UserTeams.component.tsx; ui:enums/ user.enum.ts; ui:hooks/popover/ useEntityPopoverData.ts

## PopoverTitle.component.tsx
- 이 파일을 씀 (1): ui:components/common/PopOverCard/ UserPopOverCard.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button.tsx; ui:components/common/PopOverCard/ UserPopOverCard.interface.ts; ui:enums/ user.enum.ts; ui:hooks/popover/ useEntityPopoverData.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## TeamPopoverContent.component.tsx
- 이 파일을 씀 (1): ui:components/common/PopOverCard/ UserPopOverCard.tsx
- 이 파일이 씀 (7): ui:components/common/Loader/ Loader.tsx; ui:components/common/PopOverCard/ UserPopOverCard.interface.ts; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:enums/ user.enum.ts; ui:hooks/popover/ useEntityPopoverData.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TeamPopoverTitle.component.tsx
- 이 파일을 씀 (1): ui:components/common/PopOverCard/ UserPopOverCard.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ button.tsx; ui:components/common/PopOverCard/ UserPopOverCard.interface.ts; ui:enums/ user.enum.ts; ui:hooks/popover/ useEntityPopoverData.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## UserPopOverCard.interface.ts
- 이 파일을 씀 (7): ui:components/common/PopOverCard/ PopoverContent.component.tsx, PopoverTitle.component.tsx, TeamPopoverContent.component.tsx, TeamPopoverTitle.component.tsx, UserPopOverCard.tsx, UserRoles.component.tsx, UserTeams.component.tsx
- 이 파일이 씀 (1): ui:enums/ user.enum.ts

## UserPopOverCard.tsx
- 이 파일을 씀 (30): ui:components/ActivityFeed/ActivityFeedCard/ ActivityFeedCard.tsx; ui:components/ActivityFeed/ActivityFeedCard/FeedCardHeader/ FeedCardHeader.tsx; ui:components/ActivityFeed/ActivityFeedCardNew/ ActivityFeedcardNew.component.tsx, CommentCard.component.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed/ ActivityOwnersFeed.tsx, OwnersFeed.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter/ FeedCardFooterNew.tsx; ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardHeader/ FeedCardHeaderV2.tsx; ui:components/ActivityFeed/TaskFeedCard/ TaskFeedCard.component.tsx, TaskFeedCardFromTask.component.tsx, TaskFeedCardNew.component.tsx; ui:components/ContextCenter/CreateMemoryModal/ CreateMemoryModal.component.tsx; ui:components/DataInsight/ DataInsightSummary.tsx, TopActiveUsers.tsx, TopViewEntities.tsx; ui:components/Entity/EntityVersionTimeLine/ VersionButton.tsx; ui:components/Entity/Task/TaskTab/ TaskTabNew.component.tsx; ui:components/KnowledgeCenter/KnowledgeCard/ KnowledgeCard.tsx; ui:components/ProfileCard/ ProfileSectionUserDetailsCard.component.tsx; ui:components/Settings/Applications/AppInstallVerifyCard/ AppInstallVerifyCard.component.tsx; ui:components/Settings/Bot/BotDetails/ AuthMechanism.tsx; ui:components/Suggestions/SuggestionsAlert/ SuggestionsAlert.tsx; ui:components/common/AvatarCarouselItem/ AvatarCarouselItem.tsx; ui:components/common/DescriptionSourceBadge/ DescriptionSourceBadge.tsx; ui:components/common/OwnerItem/ OwnerItem.tsx; ui:components/common/OwnerLabel/ OwnerAvatarStack.component.tsx; ui:components/common/OwnerTeamList/ OwnerTeamList.component.tsx; ui:components/common/RemainingOwner/ OwnerReveal.tsx; ui:pages/TasksPage/shared/ FeedbackApprovalTask.tsx; ui:utils/ Users.util.tsx
- 이 파일이 씀 (8): ui:components/common/PopOverCard/ PopoverContent.component.tsx, PopoverTitle.component.tsx, TeamPopoverContent.component.tsx, TeamPopoverTitle.component.tsx, UserPopOverCard.interface.ts; ui:components/common/ProfilePicture/ ProfilePicture.tsx; ui:enums/ user.enum.ts; ui:utils/ RouterUtils.ts

## UserRoles.component.tsx
- 이 파일을 씀 (1): ui:components/common/PopOverCard/ PopoverContent.component.tsx
- 이 파일이 씀 (4): ui:components/common/PopOverCard/ UserPopOverCard.interface.ts; ui:constants/ constants.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ EntityNameUtils.ts

## UserTeams.component.tsx
- 이 파일을 씀 (1): ui:components/common/PopOverCard/ PopoverContent.component.tsx
- 이 파일이 씀 (4): ui:components/common/PopOverCard/ UserPopOverCard.interface.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ EntityNameUtils.ts, TeamUtils.ts
