# openmetadata-ui/src/main/resources/ui/src/components/common/LogViewerModal

인제스천 실행 로그를 모달로 보여 주는 LogViewerModal. useLogStream 이 로그를 스트리밍하고 useLogAutoFollow 가 스크롤 자동 따라가기를 처리하며 LogsViewerModalContainer 가 로그를 가져온다.

## LogViewerModal.component.tsx
- 이 파일을 씀 (4): ui:components/ServiceAgents/components/ MetadataAgentsView.component.tsx; ui:components/Settings/Applications/AppLogsViewer/ AppLogsViewer.component.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/common/LogViewerModal/ LogsViewerModalContainer.tsx
- 이 파일이 씀 (17): ui-core:components/application/modals/ modal.tsx; ui-core:components/base/buttons/ close-button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:icons/ AlignLeft.tsx, ArrowDown.tsx, ChevronDownDouble.tsx, Download01.tsx, File02.tsx, Maximize01.tsx, Minimize01.tsx, Search.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/LogViewerModal/ LogViewerModal.interface.ts, LogViewerModal.utils.tsx, LogViewerToolbarToggle.component.tsx, useLogAutoFollow.ts

## LogViewerModal.interface.ts
- 이 파일을 씀 (4): ui:components/common/LogViewerModal/ LogViewerModal.component.tsx, LogViewerModal.utils.tsx, useLogAutoFollow.ts; ui:utils/ IngestionUtils.tsx
- 이 파일이 씀 (1): ui:utils/ SseStreamUtils.ts

## LogViewerModal.utils.tsx
- 이 파일을 씀 (2): ui:components/common/LogViewerModal/ LogViewerModal.component.tsx, useLogAutoFollow.ts
- 이 파일이 씀 (1): ui:components/common/LogViewerModal/ LogViewerModal.interface.ts

## LogViewerToolbarToggle.component.tsx
- 이 파일을 씀 (1): ui:components/common/LogViewerModal/ LogViewerModal.component.tsx
- 이 파일이 씀 (2): ui-core:components/base/buttons/ button.tsx; ui:components/common/LogViewerModal/ LogViewerToolbarToggle.interface.ts

## LogViewerToolbarToggle.interface.ts
- 이 파일을 씀 (1): ui:components/common/LogViewerModal/ LogViewerToolbarToggle.component.tsx

## LogsViewerModalContainer.tsx
- 이 파일을 씀 (1): ui:hooks/ useLogsModal.tsx
- 이 파일이 씀 (3): ui:components/common/LogViewerModal/ LogViewerModal.component.tsx; ui:hooks/ useEntityLogs.ts, useLogsModal.tsx

## useLogAutoFollow.ts
- 이 파일을 씀 (1): ui:components/common/LogViewerModal/ LogViewerModal.component.tsx
- 이 파일이 씀 (2): ui:components/common/LogViewerModal/ LogViewerModal.interface.ts, LogViewerModal.utils.tsx

## useLogStream.ts
- 이 파일이 씀 (1): ui:hooks/ useLogStream.ts
