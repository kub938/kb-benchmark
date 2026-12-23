# 영역: tasks-activity

태스크 화면. 설명·태그 요청과 변경 제안 페이지, EntityTasks, 태스크 폼 설정 TaskFormSettingsPage, DiffView 를 포함한다.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ActivityFeed/ActivityFeedCard
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityThreadPanel, schema:type, ui:enums, schema:entity/feed

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:entity/activity, schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCard, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/DescriptionFeed

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardFooter
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCard, ui:components/ActivityFeed/ActivityThreadPanel, ui:components/common/ProfilePicture, ui:utils

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardHeader
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedCard, ui:components/common/PopOverCard, schema:entity/feed

## ui:components/ActivityFeed/ActivityFeedCardNew
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter, ui:components/ActivityFeed/ActivityFeedPanel, ui:components/common/PopOverCard

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/DescriptionFeed
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/common/RichTextEditor, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:constants

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity, schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:components/common/OwnerItem

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TagsFeed
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:components/Tag/TagsViewer, schema:entity/activity

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TestCaseFeed
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/feed, ui:constants, ui:utils, ui:components/Database/Profiler/TestSummary

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCardNew, schema:type, ui:components/ActivityFeed/ActivityFeedProvider, ui:components/ActivityFeed/Reactions

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardHeader
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/feed, ui:components/common/PopOverCard, ui:constants

## ui:components/ActivityFeed/ActivityFeedDrawer
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedPanel, ui:components/ActivityFeed/ActivityFeedProvider, schema:entity/feed, ui:components/AppRouter

## ui:components/ActivityFeed/ActivityFeedEditor
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:components/ActivityFeed/ActivityThreadPanel, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/ActivityFeed/FeedEditor

## ui:components/ActivityFeed/ActivityFeedList
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedTab, ui:components/common/ErrorWithPlaceholder, ui:components/common/Loader, ui:enums

## ui:components/ActivityFeed/ActivityFeedPanel
(설명 없음)
- 파일 8개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedDrawer, schema:entity/feed, schema:entity/activity

## ui:components/ActivityFeed/ActivityFeedProvider
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:enums, ui:rest, schema:type, ui:utils

## ui:components/ActivityFeed/ActivityFeedTab
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:enums

## ui:components/ActivityFeed/ActivityThreadPanel
(설명 없음)
- 파일 5개
- 이어진 모듈: schema:entity/feed, ui:utils, ui:components/ActivityFeed/ActivityFeedCard, ui:constants

## ui:components/ActivityFeed/FeedEditor
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedEditor, ui:constants, ui:components/common/RichTextEditor

## ui:components/ActivityFeed/FeedListSeparator
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedList, ui:components/ActivityFeed/ActivityThreadPanel

## ui:components/ActivityFeed/Reactions
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:hooks, schema:type, ui:enums, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter

## ui:components/ActivityFeed/Shared
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/ActivityFeed/ActivityFeedProvider, ui:components/ActivityFeed/TaskFeedCard

## ui:components/ActivityFeed/TaskFeedCard
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/common/PopOverCard, ui:hooks, ui:pages/TasksPage/shared

## ui:components/Announcement
(설명 없음)
- 파일 5개
- 이어진 모듈: ui:rest, ui:utils, ui:components/ActivityFeed/ActivityFeedCard, ui:components/ActivityFeed/Shared

## ui:components/BlockEditor
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/common/RichTextEditor, ui:utils, ui:components/BlockEditor/BarMenu, ui:components/BlockEditor/Extensions/File

## ui:components/BlockEditor/BarMenu
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/BlockMenu
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor, ui:components/BlockEditor/Extensions/BlockAndDragDrop

## ui:components/BlockEditor/BubbleMenu
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/Extensions
(설명 없음)
- 파일 8개
- 이어진 모듈: ui:utils, ui:constants, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/hashtag

## ui:components/BlockEditor/Extensions/BlockAndDragDrop
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/BlockEditor/BlockMenu, ui:utils, ui:utils/i18next

## ui:components/BlockEditor/Extensions/Callout
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:constants, ui:utils

## ui:components/BlockEditor/Extensions/CodeBlock
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:hooks, ui:utils

## ui:components/BlockEditor/Extensions/File
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/BlockEditor/Extensions/File/AttachmentComponents, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/image, ui-core:components/application/popover

## ui:components/BlockEditor/Extensions/File/AttachmentComponents
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/BlockEditor/Extensions/File, ui:constants, ui:utils, ui-core:

## ui:components/BlockEditor/Extensions/MathEquation
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils

## ui:components/BlockEditor/Extensions/hashtag
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:enums, ui:components/BlockEditor/Extensions

## ui:components/BlockEditor/Extensions/image
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:components/BlockEditor, ui:components/BlockEditor/Extensions/File, ui:components/BlockEditor/Extensions/image/EmbedLinkElement, ui:components/BlockEditor/Extensions/image/UploadFile

## ui:components/BlockEditor/Extensions/image/EmbedLinkElement
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor/Extensions/image, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/form

## ui:components/BlockEditor/Extensions/image/UploadFile
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/BlockEditor/Extensions/image, schema:attachments, ui-core:components/application/file-upload

## ui:components/BlockEditor/Extensions/mention
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:components/BlockEditor/Extensions, ui:components/common/ProfilePicture

## ui:components/BlockEditor/Extensions/slash-command
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:components/BlockEditor/Extensions, ui:components/common/EntityDescription/EntityAttachmentProvider

## ui:components/BlockEditor/LinkModal
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/LinkPopup
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/TableMenu
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/hooks
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/NotificationBox
(설명 없음)
- 파일 5개
- 이어진 모듈: ui:utils, ui:enums, ui:rest, schema:entity/feed

## ui:components/common/AnnouncementsWidget
(설명 없음)
- 파일 4개
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:pages/TaskFormSettingsPage
태스크 폼 설정 화면 TaskFormSettingsPage. 태스크 유형별 폼을 설정한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:rest, ui:components/AppRouter, schema:governance/workflows

## ui:pages/TaskFormSettingsPage/components
태스크 폼 설정 화면에서 폼 구조를 구성하는 TaskFormBuilderSection 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:pages/TaskFormSettingsPage, ui:pages/TasksPage/shared, ui:rest, ui:utils

## ui:pages/TasksPage
태스크 페이지에서 쓰는 타입 정의. EntityData, Option, TaskAction, TaskActionMode, TaskTabs 를 선언한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/IncidentManager, ui:components/Explore/EntitySummaryPanel

## ui:pages/TasksPage/EntityTasks
엔티티에 걸린 태스크를 보여 주고 요청 버튼을 제공하는 EntityTasks 컴포넌트. EntityTasksProps 를 받는다.
- 파일 2개
- 이어진 모듈: ui:constants, ui:utils, schema:type, schema:api/feed

## ui:pages/TasksPage/RequestDescriptionPage
엔티티 설명(description) 작성을 요청하는 태스크를 만드는 RequestDescriptionPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui:rest, schema:entity/data

## ui:pages/TasksPage/RequestTagPage
엔티티 태그 지정을 요청하는 태스크를 만드는 RequestTagPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui:rest, schema:entity/data

## ui:pages/TasksPage/UpdateDescriptionPage
기존 설명을 바꾸자고 제안하는 태스크를 만드는 UpdateDescriptionPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:pages/TasksPage/shared, ui:rest

## ui:pages/TasksPage/UpdateTagPage
기존 태그를 바꾸자고 제안하는 태스크를 만드는 UpdateTagPage 화면.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:constants, ui:pages/TasksPage/shared

## ui:pages/TasksPage/shared
태스크 화면 공통 컴포넌트. 담당자 Assignees, 설명·태그 태스크와 DescriptionTabs, TagsDiffView 같은 차이 보기가 있다.
- 파일 13개
- 이어진 모듈: ui:utils, ui:components/common/RichTextEditor, schema:type, schema:entity/feed

## ui:pages/TasksPage/shared/DiffView
태스크의 설명 변경을 이전과 새 내용의 차이로 보여 주는 DiffView 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:pages/TasksPage/shared, ui:components/common/RichTextEditor
