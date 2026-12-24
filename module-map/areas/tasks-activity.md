# 영역: tasks-activity

활동 피드 카드, 태스크, 대화와 답글 등 사용자 활동과 업무 요청 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ActivityFeed/ActivityFeedCard
활동 피드 카드. ActivityFeedCard 가 헤더, 본문, 푸터를 묶고 PopoverContent 가 카드의 팝오버 동작을 맡는다.
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityThreadPanel, schema:type, ui:enums, schema:entity/feed

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody
활동 피드 카드의 본문. FeedCardBody, FeedCardBodyNew 가 게시글이나 변경 내용을 그린다.
- 파일 3개
- 이어진 모듈: schema:entity/activity, schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCard, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/DescriptionFeed

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardFooter
활동 피드 카드의 푸터 FeedCardFooter. 답글과 반응 등 카드 하단 영역을 그린다.
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCard, ui:components/ActivityFeed/ActivityThreadPanel, ui:components/common/ProfilePicture, ui:utils

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardHeader
활동 피드 카드의 헤더 FeedCardHeader. 작성자와 시각 등 카드 상단 정보를 그린다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedCard, ui:components/common/PopOverCard, schema:entity/feed

## ui:components/ActivityFeed/ActivityFeedCardNew
새 활동 피드 카드. ActivityFeedcardNew, 댓글용 CommentCard, 태스크 댓글용 TaskCommentCard 컴포넌트를 담는다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter, ui:components/ActivityFeed/ActivityFeedPanel, ui:components/common/PopOverCard

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/DescriptionFeed
활동 피드의 설명 변경 본문. DescriptionFeed, DescriptionFeedNew, ActivityDescriptionFeed 가 설명 수정 내용을 보여준다.
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/common/RichTextEditor, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:constants

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed
활동 피드의 소유자 변경 본문. OwnersFeed 와 ActivityOwnersFeed 가 소유자 추가와 삭제를 보여준다.
- 파일 2개
- 이어진 모듈: schema:entity, schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:components/common/OwnerItem

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TagsFeed
활동 피드의 태그 변경 본문. TagsFeed 와 ActivityTagsFeed 가 추가되거나 삭제된 태그를 보여준다.
- 파일 3개
- 이어진 모듈: schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:components/Tag/TagsViewer, schema:entity/activity

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TestCaseFeed
활동 피드의 테스트 케이스 변경 본문. TestCaseFeed 컴포넌트와 TestCaseFeedProps 타입을 담는다.
- 파일 2개
- 이어진 모듈: schema:entity/feed, ui:constants, ui:utils, ui:components/Database/Profiler/TestSummary

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter
활동 피드 V2 카드의 푸터. FeedCardFooterNew 와 ActivityEventFooter 가 카드 하단 정보를 그린다.
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCardNew, schema:type, ui:components/ActivityFeed/ActivityFeedProvider, ui:components/ActivityFeed/Reactions

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardHeader
활동 피드 V2 카드의 헤더. FeedCardHeaderV2 컴포넌트와 FeedCardHeaderV2Props 타입을 담는다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/feed, ui:components/common/PopOverCard, ui:constants

## ui:components/ActivityFeed/ActivityFeedDrawer
활동 피드를 옆 서랍으로 띄우는 ActivityFeedDrawer 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedPanel, ui:components/ActivityFeed/ActivityFeedProvider, schema:entity/feed, ui:components/AppRouter

## ui:components/ActivityFeed/ActivityFeedEditor
활동 피드 입력기. ActivityFeedEditor, ActivityFeedEditorNew 와 단축키 안내 KeyHelp, 전송 버튼 SendButton 이 있다.
- 파일 4개
- 이어진 모듈: ui:components/ActivityFeed/ActivityThreadPanel, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/ActivityFeed/FeedEditor

## ui:components/ActivityFeed/ActivityFeedList
활동 피드 목록. ActivityFeedListV1New 와 태스크 목록 TaskListV1 컴포넌트, 구분선용 FeedListSeparatorProp 타입이 있다.
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedTab, ui:components/common/ErrorWithPlaceholder, ui:components/common/Loader, ui:enums

## ui:components/ActivityFeed/ActivityFeedPanel
활동 피드 패널. 본문 FeedPanelBodyV1, ActivityPanelBody 와 헤더 FeedPanelHeader, ActivityPanelHeader, TaskPanelHeader 를 담는다.
- 파일 8개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedDrawer, schema:entity/feed, schema:entity/activity

## ui:components/ActivityFeed/ActivityFeedProvider
활동 피드 상태를 공유하는 컨텍스트 제공자. ActivityFeedProvider 와 이를 읽는 useActivityFeedProvider 훅을 제공한다.
- 파일 2개
- 이어진 모듈: ui:enums, ui:rest, schema:type, ui:utils

## ui:components/ActivityFeed/ActivityFeedTab
엔티티 상세의 활동 피드 탭. ActivityFeedTab 컴포넌트와 ActivityFeedTabs, ActivityFeedLayoutType 타입을 담는다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:hooks, ui:constants, ui:enums

## ui:components/ActivityFeed/ActivityThreadPanel
활동 스레드 패널. ActivityThreadPanel, ActivityThreadPanelBody, ActivityThreadList, ActivityThread 가 대화 스레드를 보여준다.
- 파일 5개
- 이어진 모듈: schema:entity/feed, ui:utils, ui:components/ActivityFeed/ActivityFeedCard, ui:constants

## ui:components/ActivityFeed/FeedEditor
멘션을 지원하는 피드 편집기 FeedEditor. MentionSuggestionsItem 으로 멘션 후보를 다룬다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedEditor, ui:constants, ui:components/common/RichTextEditor

## ui:components/ActivityFeed/FeedListSeparator
피드 목록 항목 사이의 구분선 FeedListSeparator 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedList, ui:components/ActivityFeed/ActivityThreadPanel

## ui:components/ActivityFeed/Reactions
피드 반응(이모지) 기능. Reactions 가 목록을 그리고 Reaction, Emoji 가 개별 반응을 보여준다.
- 파일 3개
- 이어진 모듈: ui:hooks, schema:type, ui:enums, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter

## ui:components/ActivityFeed/Shared
활동 피드 공용 부품. 피드 항목의 동작 버튼 ActivityFeedActions 와 공지 배지 AnnouncementBadge 를 제공한다.
- 파일 2개
- 이어진 모듈: schema:entity/feed, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/ActivityFeed/ActivityFeedProvider, ui:components/ActivityFeed/TaskFeedCard

## ui:components/ActivityFeed/TaskFeedCard
태스크 피드 카드. TaskFeedCard, TaskFeedCardNew, 태스크 데이터로 그리는 TaskFeedCardFromTask 컴포넌트가 있다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/common/PopOverCard, ui:hooks, ui:pages/TasksPage/shared

## ui:components/Announcement
공지(Announcement) 스레드 목록과 본문, 피드 카드를 보여 주는 컴포넌트 모음. AnnouncementThreads, AnnouncementFeedCard, AnnouncementThreadBody 로 이루어진다.
- 파일 5개
- 이어진 모듈: ui:rest, ui:utils, ui:components/ActivityFeed/ActivityFeedCard, ui:components/ActivityFeed/Shared

## ui:components/BlockEditor
블록 에디터(리치 텍스트 편집기)의 본체. BlockEditor 가 확장과 메뉴를 조립하고 EditorSlots 가 버블 메뉴 등 슬롯을 그린다. 확장 설정은 ExtensionOptions 로 한다.
- 파일 3개
- 이어진 모듈: ui:components/common/RichTextEditor, ui:utils, ui:components/BlockEditor/BarMenu, ui:components/BlockEditor/Extensions/File

## ui:components/BlockEditor/BarMenu
블록 에디터 상단에 놓이는 서식 도구 막대 BarMenu 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/BlockMenu
블록 에디터에서 블록 단위 동작 메뉴를 보여 주는 BlockMenu 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor, ui:components/BlockEditor/Extensions/BlockAndDragDrop

## ui:components/BlockEditor/BubbleMenu
블록 에디터에서 텍스트를 선택하면 뜨는 서식 버블 메뉴. BubbleMenu 와 BubbleMenuItem 으로 이루어진다.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/Extensions
블록 에디터의 기본 확장 모음. AdmonitionNode, SectionNode, Focus, LinkExtension, TrailingNode, diff-view, text-highlight-view 와 팝업 위치를 정하는 getDialogContainer 가 있다.
- 파일 8개
- 이어진 모듈: ui:utils, ui:constants, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/hashtag

## ui:components/BlockEditor/Extensions/BlockAndDragDrop
블록 에디터에서 블록을 끌어 옮기는 드래그 핸들 확장. BlockAndDragHandle 과 좌표로 노드를 찾는 helpers(nodeDOMAtCoords, nodePosAtDOM) 가 있다.
- 파일 3개
- 이어진 모듈: ui:components/BlockEditor/BlockMenu, ui:utils, ui:utils/i18next

## ui:components/BlockEditor/Extensions/Callout
블록 에디터의 콜아웃(Callout) 노드 확장. Callout 이 종류 속성을 정의하고 CalloutComponent 가 화면을 그린다.
- 파일 2개
- 이어진 모듈: ui:constants, ui:utils

## ui:components/BlockEditor/Extensions/CodeBlock
블록 에디터의 코드 블록 확장. CodeBlockComponent 가 코드 화면을 그리고 CodeBlockWithCopy 가 복사 기능을 더한다.
- 파일 2개
- 이어진 모듈: ui:hooks, ui:utils

## ui:components/BlockEditor/Extensions/File
블록 에디터의 파일 첨부 노드 확장. FileNode 가 노드 속성(FileNodeAttrs)을 정의하고 FileNodeView 가 화면을 그린다.
- 파일 3개
- 이어진 모듈: ui:components/BlockEditor/Extensions/File/AttachmentComponents, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/image, ui-core:components/application/popover

## ui:components/BlockEditor/Extensions/File/AttachmentComponents
파일 노드 안에서 첨부 유형별로 그리는 컴포넌트. 업로드 전 AttachmentPlaceholder, 일반 파일 FileAttachment, 이미지 ImageAttachment.
- 파일 3개
- 이어진 모듈: ui:components/BlockEditor/Extensions/File, ui:constants, ui:utils, ui-core:

## ui:components/BlockEditor/Extensions/MathEquation
블록 에디터의 수식 노드 확장. MathEquation 이 노드를 정의하고 MathEquationComponent 가 수식을 편집하고 보여 준다.
- 파일 2개
- 이어진 모듈: ui:utils

## ui:components/BlockEditor/Extensions/hashtag
블록 에디터의 해시태그 확장. Hashtag 와 hashtagSuggestion 이 # 입력 시 제안을 띄우고 HashList 가 제안 목록을 그린다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:enums, ui:components/BlockEditor/Extensions

## ui:components/BlockEditor/Extensions/image
블록 에디터 이미지 확장의 공통 설정. ImageClassBase 가 인증이 필요한 이미지와 파일 URL 처리를, ImagePopoverContentProps 가 팝업 속성을 정의한다.
- 파일 2개
- 이어진 모듈: ui:components/BlockEditor, ui:components/BlockEditor/Extensions/File, ui:components/BlockEditor/Extensions/image/EmbedLinkElement, ui:components/BlockEditor/Extensions/image/UploadFile

## ui:components/BlockEditor/Extensions/image/EmbedLinkElement
이미지 팝업에서 이미지 링크를 직접 넣는 EmbedLinkElement 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor/Extensions/image, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/form

## ui:components/BlockEditor/Extensions/image/UploadFile
이미지 팝업에서 파일을 올리는 UploadFileTab 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:components/BlockEditor/Extensions/image, schema:attachments, ui-core:components/application/file-upload

## ui:components/BlockEditor/Extensions/mention
블록 에디터의 @멘션 확장. Mention 과 mentionSuggestion 이 사용자와 엔티티 제안을 띄우고 MentionList 가 목록을 그린다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:components/BlockEditor/Extensions, ui:components/common/ProfilePicture

## ui:components/BlockEditor/Extensions/slash-command
블록 에디터의 / 슬래시 명령 확장. getSuggestionItems 가 명령 항목을 만들고 SlashCommandList 와 renderItems 가 메뉴를 그린다.
- 파일 4개
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:components/BlockEditor/Extensions, ui:components/common/EntityDescription/EntityAttachmentProvider

## ui:components/BlockEditor/LinkModal
블록 에디터에서 링크 주소와 텍스트를 입력받는 LinkModal 컴포넌트와 LinkData 타입.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/LinkPopup
블록 에디터에서 링크 위에 뜨는 보기, 수정, 삭제 팝업 LinkPopup 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/TableMenu
블록 에디터의 표 편집 메뉴 TableMenu 컴포넌트. 행과 열 추가, 삭제 같은 표 동작을 제공한다.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/BlockEditor/hooks
블록 에디터 인스턴스를 만드는 useCustomEditor 훅. 확장과 옵션을 조합해 편집기를 구성한다.
- 파일 1개
- 이어진 모듈: ui:components/BlockEditor

## ui:components/NotificationBox
알림 패널 NotificationBox. 탭 정의 tabsInfo 와 getFilters, 알림 카드 NotificationFeedCard, 멘션 알림 타입 MentionNotification 을 둔다.
- 파일 5개
- 이어진 모듈: ui:utils, ui:enums, ui:rest, schema:entity/feed

## ui:components/common/AnnouncementsWidget
공지(Announcement)를 위젯에 목록으로 보여주는 컴포넌트. AnnouncementItemV3 가 항목을, AnnouncementsWidgetV3Body 가 본문을 그린다.
- 파일 4개
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:pages/TaskFormSettingsPage
작업(Task) 양식 설정 화면 TaskFormSettingsPage. 작업 유형별 폼 스키마를 불러와 편집하고 저장한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:rest, ui:components/AppRouter, schema:governance/workflows

## ui:pages/TaskFormSettingsPage/components
작업 양식 설정 화면의 TaskFormBuilderSection. 작업 폼의 필드 구성을 편집하는 빌더 영역이다.
- 파일 1개
- 이어진 모듈: ui:pages/TaskFormSettingsPage, ui:pages/TasksPage/shared, ui:rest, ui:utils

## ui:pages/TasksPage
작업 페이지에서 쓰는 타입 정의. EntityData, Option, TaskAction, TaskActionMode, TaskTabs 를 선언한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/IncidentManager, ui:components/Explore/EntitySummaryPanel

## ui:pages/TasksPage/EntityTasks
엔티티 상세 화면에서 설명이나 태그 작업 요청 버튼을 보여 주는 EntityTasks.component. 열린 작업 수와 요청 동작을 연결한다.
- 파일 2개
- 이어진 모듈: ui:constants, ui:utils, schema:type, schema:api/feed

## ui:pages/TasksPage/RequestDescriptionPage
엔티티 설명 변경을 요청하는 작업을 만드는 RequestDescriptionPage. 담당자와 제안 설명을 입력받아 작업을 생성한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui:rest, schema:entity/data

## ui:pages/TasksPage/RequestTagPage
엔티티 태그 추가를 요청하는 작업을 만드는 RequestTagPage. 담당자와 제안 태그를 입력받아 작업을 생성한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui:rest, schema:entity/data

## ui:pages/TasksPage/UpdateDescriptionPage
설명 변경 요청 작업을 처리하는 UpdateDescriptionPage. 현재 설명과 제안 설명을 비교하고 수정해 작업을 반영한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:pages/TasksPage/shared, ui:rest

## ui:pages/TasksPage/UpdateTagPage
태그 변경 요청 작업을 처리하는 UpdateTagPage. 현재 태그와 제안 태그를 비교하고 수정해 작업을 반영한다.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:constants, ui:pages/TasksPage/shared

## ui:pages/TasksPage/shared
작업 페이지의 공유 컴포넌트. 설명과 태그 작업 폼, 변경 비교(DescriptionTabs, TagsTabs, TagsDiffView), 담당자 선택 Assignees, 작업 payload 필드를 포함한다.
- 파일 13개
- 이어진 모듈: ui:utils, ui:components/common/RichTextEditor, schema:type, schema:entity/feed

## ui:pages/TasksPage/shared/DiffView
텍스트 변경 전후를 비교해 보여 주는 DiffView. 작업 화면에서 설명 차이를 추가와 삭제로 표시한다.
- 파일 1개
- 이어진 모듈: ui:pages/TasksPage/shared, ui:components/common/RichTextEditor
