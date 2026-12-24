# openmetadata-ui/src/main/resources/ui/src/components/BlockEditor

블록 에디터(리치 텍스트 편집기)의 본체. BlockEditor 가 확장과 메뉴를 조립하고 EditorSlots 가 버블 메뉴 등 슬롯을 그린다. 확장 설정은 ExtensionOptions 로 한다.

## BlockEditor.interface.ts
- 이 파일을 씀 (19): ui:components/BlockEditor/ BlockEditor.tsx, EditorSlots.tsx; ui:components/BlockEditor/BarMenu/ BarMenu.tsx; ui:components/BlockEditor/Extensions/File/ FileNode.interface.ts, FileNodeView.tsx; ui:components/BlockEditor/Extensions/File/AttachmentComponents/ AttachmentPlaceholder.tsx; ui:components/BlockEditor/Extensions/hashtag/ HashList.tsx, hashtagSuggestion.ts; ui:components/BlockEditor/Extensions/image/ ImageClassBase.ts, ImageComponent.interface.ts; ui:components/BlockEditor/Extensions/mention/ MentionList.tsx, mentionSuggestions.ts; ui:components/BlockEditor/Extensions/slash-command/ items.ts; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:components/common/RichTextEditor/ RichTextEditor.interface.ts, RichTextEditorBlock.tsx; ui:utils/ BlockEditorExtensionsClassBase.ts, BlockEditorFileUtils.ts
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts

## BlockEditor.tsx
- 이 파일을 씀 (7): ui:components/DataContract/ContractTermOfService/ ContractTermsOfService.component.tsx; ui:components/KnowledgeCenter/KnowledgePageDetailComponent/ KnowledgePageDetailComponent.tsx; ui:components/KnowledgeCenter/KnowledgePageVersion/ KnowledgePageVersion.tsx; ui:components/common/RichTextEditor/ RichTextEditorBlock.tsx, RichTextEditorPreviewNew.tsx, RichTextEditorPreviewerV1.tsx, TaskDescriptionPreviewer.tsx
- 이 파일이 씀 (12): ui:components/BlockEditor/ BlockEditor.interface.ts, EditorSlots.tsx; ui:components/BlockEditor/BarMenu/ BarMenu.tsx; ui:components/BlockEditor/Extensions/slash-command/ slashCommand.ts; ui:components/BlockEditor/hooks/ useCustomEditor.ts; ui:components/common/Banner/ Banner.tsx; ui:components/common/EntityDescription/EntityAttachmentProvider/ EntityAttachmentProvider.tsx; ui:constants/ BlockEditor.constants.ts; ui:utils/ BlockEditorExtensionsClassBase.ts, BlockEditorPureUtils.ts, BlockEditorUtils.ts; ui:utils/i18next/ i18nextUtil.ts

## EditorSlots.tsx
- 이 파일을 씀 (1): ui:components/BlockEditor/ BlockEditor.tsx
- 이 파일이 씀 (8): ui:components/BlockEditor/ BlockEditor.interface.ts; ui:components/BlockEditor/BlockMenu/ BlockMenu.tsx; ui:components/BlockEditor/BubbleMenu/ BubbleMenu.tsx; ui:components/BlockEditor/Extensions/ getDialogContainer.ts; ui:components/BlockEditor/LinkModal/ LinkModal.tsx; ui:components/BlockEditor/LinkPopup/ LinkPopup.tsx; ui:components/BlockEditor/TableMenu/ TableMenu.tsx; ui:utils/ SettingsModalLinkUtils.ts
