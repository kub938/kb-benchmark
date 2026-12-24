# 영역: tasks-activity

활동 피드 카드, 태스크, 대화와 답글 등 사용자 활동과 업무 요청 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody
활동 피드 카드 본문(FeedCardBody). FeedCardBodyNew 컴포넌트와 FeedCardBodyV1Props 타입을 담는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(FeedCardBodyNew.tsx, FeedCardBodyV1.interface.ts); 이름은 그대로
- 이어진 모듈: schema:entity/activity, ui:utils, schema:entity/feed, ui-core:components/base/box

## ui:components/ActivityFeed/ActivityFeedCardNew
활동 피드 카드(ActivityFeedCardNew). 피드 카드와 CommentCard 의 레이아웃·헤더·푸터 클래스, getFeedCardClassName, canManageConversation 같은 표시 규칙을 담는다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ActivityFeedcardNew.component.tsx, ActivityFeedcardNew.utils.ts, CommentCard.component.tsx); 없어진 이름: getFeedCardClassName
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedPanel, ui:components/common/PopOverCard, ui:enums

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/DescriptionFeed
활동 피드 카드에서 설명(description) 변경을 보여 주는 ActivityDescriptionFeed 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityDescriptionFeed.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/activity, ui-core:components/base/box, ui:components/ActivityFeed/ActivityFeedCard/FeedCardBody

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/OwnerFeed
활동 피드 카드에서 소유자 변경을 보여 주는 ActivityOwnersFeed 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityOwnersFeed.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/owner, ui-core:icons, schema:entity, schema:entity/activity

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TagsFeed
활동 피드 카드에서 태그 변경을 보여 주는 ActivityTagsFeed 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityTagsFeed.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, schema:entity/activity, schema:type, ui-core:components/base/box

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter
활동 피드 카드 V2 의 푸터. FeedCardFooterNew 와 ActivityEventFooter 가 답글 수 표시와 답글 버튼 노출(isReplyButtonShown)을 정한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ActivityEventFooter.tsx, FeedCardFooter.interface.ts, FeedCardFooterNew.tsx, FeedCardFooterNew.utils.ts); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedProvider, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardReplyButton, schema:type, ui-core:components/base/box

## ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardReplyButton
활동 피드 카드의 답글 버튼. FeedCardReplyButton 컴포넌트가 피드 카드에서 답글 입력을 여는 버튼을 그린다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(FeedCardReplyButton.tsx); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardFooter, ui-core:icons, ui-core:components/base/buttons

## ui:components/ActivityFeed/ActivityFeedDrawer
활동 피드를 옆 서랍으로 띄우는 ActivityFeedDrawer 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityFeedDrawer.tsx); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedPanel, ui:components/ActivityFeed/ActivityFeedProvider, ui-core:components/application/slideout-menus, ui:components/AppRouter

## ui:components/ActivityFeed/ActivityFeedEditor
UI 활동 피드의 입력 편집기. ActivityFeedEditorNew 가 피드 메시지와 댓글을 작성하는 편집 영역을 그린다.
- 파일 1개
- 이어진 모듈: ui:components/ActivityFeed/FeedEditor, ui:components/AppRouter, ui:components/common/CommentComposer, ui:components/common/RichTextEditor

## ui:components/ActivityFeed/ActivityFeedList
UI 활동 피드 목록 컴포넌트. ActivityFeedListV1New 가 대화와 활동 항목을, TaskListV1 이 태스크 목록을 렌더링한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskListV1.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedTab, ui-core:icons, ui:components/common/EmptyPlaceholder, ui:components/common/Loader

## ui:components/ActivityFeed/ActivityFeedPanel
UI 활동 피드 상세 패널. FeedItemDetail 이 대화나 활동과 답글 및 입력창을 보여 주고, FeedPanelHeader 와 TaskPanelHeader 가 패널 머리글을 그린다.
- 파일 6개
- 이어진 모듈: schema:entity/feed, ui-core:components/base/buttons, ui-core:icons, ui:components/ActivityFeed/ActivityFeedCardNew

## ui:components/ActivityFeed/ActivityFeedProvider
UI 활동 피드 상태 제공자. ActivityFeedProvider 가 선택과 드로어 동작을 제공하고, useFeedLists 와 useFeedReplies 가 React Query 로 태스크, 대화, 활동, 답글을 읽는다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ActivityFeedProvider.tsx, useFeedLists.ts); 이름은 그대로
- 이어진 모듈: ui:rest, schema:entity/feed, ui:enums, schema:entity/activity

## ui:components/ActivityFeed/ActivityFeedTab
UI 활동 피드 탭. ActivityFeedTab 이 전체, 대화, 태스크 하위 탭과 태스크 수를 보여 주고, useActivityFeedTabLists 가 활동과 대화 목록을 합쳐 읽는다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: ui:utils, ui-core:icons, ui:hooks, ui:rest

## ui:components/ActivityFeed/ActivityThreadPanel
활동 피드 스레드 패널. ActivityThreadPanel과 ActivityThreadPanelBody가 엔티티의 대화와 작업 스레드를 목록으로 보여 준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ActivityThreadPanel.interface.ts, ActivityThreadPanel.tsx, ActivityThreadPanelBody.tsx); 이름은 그대로
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedPanel, ui:hooks, ui:utils, ui-core:components/foundations

## ui:components/ActivityFeed/FeedEditor
멘션을 지원하는 피드 편집기 FeedEditor. MentionSuggestionsItem 으로 멘션 후보를 다룬다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(FeedEditor.interface.ts, FeedEditor.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/ActivityFeed/ActivityFeedEditor, ui:components/common/RichTextEditor

## ui:components/ActivityFeed/Reactions
피드 반응(이모지) 기능. Reactions 가 목록을 그리고 Reaction, Emoji 가 개별 반응을 보여준다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(Emoji.tsx, Reaction.tsx, Reactions.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, schema:type, ui-core:components/base/buttons, ui:enums

## ui:components/ActivityFeed/Shared
활동 피드에서 공유하는 ActivityFeedActions 컴포넌트. 사용자가 피드 항목을 수정하거나 삭제할 수 있는지에 따라 동작을 보여 준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityFeedActions.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/ActivityFeed/ActivityFeedCardNew, ui:components/ActivityFeed/ActivityFeedProvider, schema:entity/feed

## ui:components/ActivityFeed/Shared/FeedFieldPath
피드가 가리키는 필드 경로 표시. FeedFieldPath 와 getFeedFieldPath 가 entity link 에서 하위 필드(컬럼 등)와 필드 이름을 뽑아 보여 준다.
- 파일 2개
- 이어진 모듈: ui-core:icons, ui:utils, ui-core:components/base/box, ui-core:components/foundations

## ui:components/ActivityFeed/TaskFeedCard
Task 데이터로 만든 피드 카드 TaskFeedCardFromTask. 작업 요청을 활동 피드에 표시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskFeedCardFromTask.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui-core:components/base/buttons, ui:components/common/PopOverCard

## ui:components/Announcement
공지(Announcement) UI. AnnouncementThreads, AnnouncementThreadBody, AnnouncementFeedCard 카드와 공지 삭제 확인 대화상자 AnnouncementDeleteDialog를 제공한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AnnouncementFeedCardBody.component.tsx, AnnouncementThreadBody.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/box, ui-core:components/foundations, ui-core:icons

## ui:components/BlockEditor
블록 에디터(리치 텍스트 편집기)의 본체. BlockEditor 가 확장과 메뉴를 조립하고 EditorSlots 가 버블 메뉴 등 슬롯을 그린다. 확장 설정은 ExtensionOptions 로 한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(BlockEditor.interface.ts, BlockEditor.tsx, EditorSlots.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/RichTextEditor, ui:utils, ui:components/BlockEditor/BarMenu, ui:components/BlockEditor/Extensions/File

## ui:components/BlockEditor/BarMenu
블록 에디터 상단에 놓이는 서식 도구 막대 BarMenu 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BarMenu.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/BlockEditor, ui-core:components/base/buttons, ui-core:components/base/divider

## ui:components/BlockEditor/BlockMenu
블록 에디터에서 블록 단위 동작 메뉴를 보여 주는 BlockMenu 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BlockMenu.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/BlockAndDragDrop

## ui:components/BlockEditor/BubbleMenu
블록 에디터에서 텍스트를 선택하면 뜨는 서식 버블 메뉴. BubbleMenu 와 BubbleMenuItem 으로 이루어진다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BubbleMenu.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui-core:components/foundations, ui:components/BlockEditor

## ui:components/BlockEditor/Extensions
블록 에디터의 기본 확장 모음. AdmonitionNode, SectionNode, Focus, LinkExtension, TrailingNode, diff-view, text-highlight-view 와 팝업 위치를 정하는 getDialogContainer 가 있다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(focus.ts, getDialogContainer.ts, text-highlight-view.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/hashtag

## ui:components/BlockEditor/Extensions/BlockAndDragDrop
블록 에디터에서 블록을 끌어 옮기는 드래그 핸들 확장. BlockAndDragHandle 과 좌표로 노드를 찾는 helpers(nodeDOMAtCoords, nodePosAtDOM) 가 있다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BlockAndDragHandle.ts); 이름은 그대로
- 이어진 모듈: ui:utils/i18next, ui:components/BlockEditor/BlockMenu, ui:utils

## ui:components/BlockEditor/Extensions/Callout
블록 에디터의 콜아웃(Callout) 노드 확장. Callout 이 종류 속성을 정의하고 CalloutComponent 가 화면을 그린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CalloutComponent.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui:constants, ui-core:components/application/popover, ui:utils

## ui:components/BlockEditor/Extensions/CodeBlock
블록 에디터의 코드 블록 확장. CodeBlockComponent 가 코드 화면을 그리고 CodeBlockWithCopy 가 복사 기능을 더한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(CodeBlockComponent.tsx); 이름은 그대로
- 이어진 모듈: ui:components/common/CopyButton, ui:utils

## ui:components/BlockEditor/Extensions/File
블록 에디터의 파일 첨부 노드 확장. FileNode 가 노드 속성(FileNodeAttrs)을 정의하고 FileNodeView 가 화면을 그린다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(FileNode.ts, FileNodeView.tsx); 이름은 그대로
- 이어진 모듈: ui:components/BlockEditor/Extensions/File/AttachmentComponents, ui:components/BlockEditor, ui:components/BlockEditor/Extensions/image, ui-core:components/application/popover

## ui:components/BlockEditor/Extensions/File/AttachmentComponents
파일 노드 안에서 첨부 유형별로 그리는 컴포넌트. 업로드 전 AttachmentPlaceholder, 일반 파일 FileAttachment, 이미지 ImageAttachment.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AttachmentPlaceholder.tsx, FileAttachment.tsx, ImageAttachment.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/BlockEditor/Extensions/File, ui-core:components/foundations, ui:constants

## ui:components/BlockEditor/Extensions/MathEquation
블록 에디터의 수식 노드 확장. MathEquation 이 노드를 정의하고 MathEquationComponent 가 수식을 편집하고 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MathEquationComponent.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/textarea

## ui:components/BlockEditor/Extensions/hashtag
블록 에디터의 해시태그 확장. Hashtag 노드, hashtagSuggestion, HashList 로 # 입력 시 태그·용어 제안 목록을 띄운다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(HashList.tsx, Hashtag.ts, hashtagSuggestion.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:enums, ui-core:components/base/box

## ui:components/BlockEditor/Extensions/image
블록 에디터 이미지 확장의 공통 설정. ImageClassBase 가 인증이 필요한 이미지와 파일 URL 처리를, ImagePopoverContentProps 가 팝업 속성을 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ImageClassBase.ts); 이름은 그대로
- 이어진 모듈: ui:components/BlockEditor, ui:components/BlockEditor/Extensions/File, ui:components/BlockEditor/Extensions/image/EmbedLinkElement, ui:components/BlockEditor/Extensions/image/UploadFile

## ui:components/BlockEditor/Extensions/image/EmbedLinkElement
이미지 팝업에서 이미지 링크를 직접 넣는 EmbedLinkElement 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmbedLinkElement.tsx); 이름은 그대로
- 이어진 모듈: ui:components/BlockEditor/Extensions/image, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/base/form

## ui:components/BlockEditor/Extensions/image/UploadFile
이미지 팝업에서 파일을 올리는 UploadFileTab 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UploadFileTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/BlockEditor/Extensions/image, schema:attachments, ui-core:components/application/file-upload

## ui:components/BlockEditor/Extensions/mention
블록 에디터의 멘션 확장. Mention 노드, mentionSuggestion, MentionList 로 @ 입력 시 사용자·팀 제안 목록을 띄운다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(Mention.ts, MentionList.tsx, mentionSuggestions.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/BlockEditor, ui:constants, ui-core:components/base/box

## ui:components/BlockEditor/Extensions/slash-command
블록 에디터의 슬래시 명령 확장. SlashCommandList와 getSuggestionItems 로 / 입력 시 삽입 가능한 블록 메뉴를 보여 준다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(SlashCommandList.tsx, items.ts, renderItems.ts); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:components/BlockEditor, ui-core:components/base/box

## ui:components/BlockEditor/LinkModal
블록 에디터에서 링크 주소와 텍스트를 입력받는 LinkModal 컴포넌트와 LinkData 타입.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LinkModal.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/buttons, ui-core:components/base/input, ui:components/BlockEditor

## ui:components/BlockEditor/LinkPopup
블록 에디터에서 링크 위에 뜨는 보기, 수정, 삭제 팝업 LinkPopup 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LinkPopup.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui:components/BlockEditor

## ui:components/BlockEditor/TableMenu
블록 에디터의 표 편집 메뉴 TableMenu 컴포넌트. 행과 열 추가, 삭제 같은 표 동작을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TableMenu.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:components/base/box, ui-core:components/base/buttons, ui:components/BlockEditor

## ui:components/BlockEditor/hooks
블록 에디터 인스턴스를 만드는 useCustomEditor 훅. 확장과 옵션을 조합해 편집기를 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(useCustomEditor.ts); 이름은 그대로
- 이어진 모듈: ui:components/BlockEditor

## ui:components/NotificationBox
알림 벤치 NotificationBox. 탭별 필터(getFilters)와 NotificationRow, NotificationFeedCard, TaskMentionCard 로 알림 목록을 그린다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(NotificationFeedCard.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:enums, ui-core:components/foundations

## ui:components/activity-feed/ActivityFeed
엔티티 페이지의 Activity Feeds & Tasks 탭. ActivityFeed, ActivityFeedTasks, 날짜·상태 URL 파라미터 훅과 활동·태스크 개수 훅(useActivityFeedCounts)을 둔다.
- 파일 9개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityFeedEntityTab.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/discovery/personal-space/InboxPage, ui-core:icons, ui:components/ActivityFeed/ActivityFeedTab

## ui:components/activity-feed/ConversationDrawer
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:components/ActivityFeed/ActivityFeedProvider, ui:hooks, ui:utils, ui-core:icons

## ui:components/common/AnnouncementsWidget
공지(Announcement) 배너와 위젯 본문 화면. AnnouncementBanner 는 닫기·펼치기 버튼이 있는 배너이고 AnnouncementsWidgetV3Body 가 위젯 목록을 그린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AnnouncementBanner.component.tsx, AnnouncementsWidgetV3Body.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/base/buttons, ui-core:icons, ui:rest

## ui:components/platform/settings/announcements/AnnouncementBannerPreview
시스템 공지 배너가 저장 후 어떻게 보일지 미리 보여 주는 AnnouncementBannerPreview.
- 파일 1개
- 이어진 모듈: ui:components/Modals/AnnouncementModal, ui:utils, ui-core:components/base/badges, ui-core:components/base/box

## ui:components/platform/settings/announcements/AnnouncementsNotificationSection
설정 모달 Notification 탭 안의 공지 섹션 AnnouncementsNotificationSection. parseAnnouncementSectionPath 가 해시 하위 경로를 보여 줄 페이지로 바꾼다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AnnouncementsNotificationSection.tsx); 이름은 그대로
- 이어진 모듈: ui:constants/platform, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:icons

## ui:components/platform/settings/announcements/SystemAnnouncementForm
엔티티 링크 없이 조직 전체에 보이는 시스템 공지를 추가, 편집, 복제하는 SystemAnnouncementForm. getSystemAnnouncementDefaultValues 가 시작 값을 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(SystemAnnouncementForm.tsx, SystemAnnouncementForm.types.ts); 이름은 그대로
- 이어진 모듈: ui:components/Modals/AnnouncementModal, schema:entity/feed, ui-core:components/base/input, ui:components/platform/settings/announcements/SystemAnnouncementFormLoader

## ui:components/platform/settings/announcements/SystemAnnouncementFormLoader
편집하거나 복제할 시스템 공지를 불러와 SystemAnnouncementForm 에 넘기는 SystemAnnouncementFormLoader.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SystemAnnouncementFormLoader.tsx); 이름은 그대로
- 이어진 모듈: ui:components/platform/settings/announcements/SystemAnnouncementForm, ui-core:components/base/box, ui:components/common/EmptyPlaceholder, ui:components/common/Loader

## ui:components/platform/settings/announcements/SystemAnnouncementsTable
시스템 공지 목록 표 SystemAnnouncementsTable. 서버 검색과 필터, 커서 페이징을 쓰고 행마다 편집, 복제, 삭제를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SystemAnnouncementsTable.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:components/common/EmptyPlaceholder, ui:utils, schema:entity/feed

## ui:pages/TaskFormSettingsPage
작업(Task) 양식 설정 화면 TaskFormSettingsPage. 작업 유형별 폼 스키마를 불러와 편집하고 저장한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskFormSettingsPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:rest, ui:components/AppRouter, schema:governance/workflows

## ui:pages/TaskFormSettingsPage/components
작업 양식 설정 화면의 TaskFormBuilderSection. 작업 폼의 필드 구성을 편집하는 빌더 영역이다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TaskFormBuilderSection.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui-core:, ui-core:components/base/box, ui-core:components/base/buttons

## ui:pages/TasksPage
작업 페이지에서 쓰는 타입 정의. EntityData, Option, TaskAction, TaskActionMode, TaskTabs 를 선언한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/IncidentManager, ui:pages/TasksPage/shared

## ui:pages/TasksPage/EntityTasks
엔티티 상세 화면에서 설명이나 태그 작업 요청 버튼을 보여 주는 EntityTasks.component. 열린 작업 수와 요청 동작을 연결한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityTasks.component.tsx, EntityTasks.interface.ts); 이름은 그대로
- 이어진 모듈: ui:constants, ui:utils, schema:type, ui-core:components/base/box

## ui:pages/TasksPage/RequestDescriptionPage
엔티티 설명 변경을 요청하는 작업을 만드는 RequestDescriptionPage. 담당자와 제안 설명을 입력받아 작업을 생성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RequestDescriptionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui-core:components/application/form-field, ui:rest

## ui:pages/TasksPage/RequestTagPage
엔티티 태그 추가를 요청하는 작업을 만드는 RequestTagPage. 담당자와 제안 태그를 입력받아 작업을 생성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RequestTagPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui-core:components/application/form-field, ui:rest

## ui:pages/TasksPage/UpdateDescriptionPage
설명 변경 요청 작업을 처리하는 UpdateDescriptionPage. 현재 설명과 제안 설명을 비교하고 수정해 작업을 반영한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UpdateDescriptionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, ui-core:components/application/form-field, ui:rest

## ui:pages/TasksPage/UpdateTagPage
태그 변경 요청 작업을 처리하는 UpdateTagPage. 현재 태그와 제안 태그를 비교하고 수정해 작업을 반영한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UpdateTagPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:pages/TasksPage/shared, schema:entity/data, ui-core:components/application/form-field

## ui:pages/TasksPage/shared
작업(Task) 페이지 공용 컴포넌트. 담당자(Assignees), 설명과 태그 제안 탭, 변경 비교(DiffViewNew, TagsDiffView), 승인 피드백, 폼 레이아웃과 페이로드 스키마 필드를 담는다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(Assignees.tsx, DescriptionTabs.tsx, DiffViewNew.tsx, FeedbackApprovalTask.tsx, TagsTaskFromTask.tsx, TaskFormLayout.tsx 외 1개); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/common/RichTextEditor, ui-core:components/foundations, ui-core:icons

## ui:pages/TasksPage/shared/DiffView
텍스트 변경 전후를 비교해 보여 주는 DiffView. 작업 화면에서 설명 차이를 추가와 삭제로 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/common/RichTextEditor, ui:pages/TasksPage/shared
