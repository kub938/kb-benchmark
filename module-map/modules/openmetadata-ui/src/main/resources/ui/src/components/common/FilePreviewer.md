# openmetadata-ui/src/main/resources/ui/src/components/common/FilePreviewer

파일 미리보기 공통 컴포넌트. FilePreviewer 가 resolveRenderer 로 CSV, 이미지, PDF, 마크다운, 텍스트 렌더러를 고르고 parseCsvPreview 로 CSV 를 읽는다.

## CsvRenderer.tsx
- 이 파일을 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.tsx
- 이 파일이 씀 (4): ui-core:/ index.ts; ui-core:components/foundations/ typography.tsx; ui:components/common/FilePreviewer/ FilePreviewer.types.ts, FilePreviewer.utils.ts

## FilePreviewer.constants.ts
- 이 파일을 씀 (3): ui:components/common/FilePreviewer/ FilePreviewer.utils.ts, MarkdownRenderer.tsx, TextRenderer.tsx

## FilePreviewer.tsx
- 이 파일을 씀 (1): ui:components/ContextCenter/DocumentsView/FilePreviewModal/ FilePreviewModal.tsx
- 이 파일이 씀 (9): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/common/FilePreviewer/ CsvRenderer.tsx, FilePreviewer.types.ts, FilePreviewer.utils.ts, ImageRenderer.tsx, MarkdownRenderer.tsx, PdfRenderer.tsx, TextRenderer.tsx, UnsupportedRenderer.tsx

## FilePreviewer.types.ts
- 이 파일을 씀 (9): ui:components/ContextCenter/DocumentsView/ DocumentsView.component.tsx; ui:components/common/FilePreviewer/ CsvRenderer.tsx, FilePreviewer.tsx, FilePreviewer.utils.ts, ImageRenderer.tsx, MarkdownRenderer.tsx, PdfRenderer.tsx, TextRenderer.tsx, UnsupportedRenderer.tsx
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## FilePreviewer.utils.ts
- 이 파일을 씀 (3): ui:components/ContextCenter/DocumentsView/ DocumentsView.component.tsx; ui:components/common/FilePreviewer/ CsvRenderer.tsx, FilePreviewer.tsx
- 이 파일이 씀 (2): ui:components/common/FilePreviewer/ FilePreviewer.constants.ts, FilePreviewer.types.ts
- 쓰는 스키마 (1): schema:entity/data/ contextFile.json

## ImageRenderer.tsx
- 이 파일을 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.tsx
- 이 파일이 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.types.ts

## MarkdownRenderer.tsx
- 이 파일을 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.tsx
- 이 파일이 씀 (3): ui:components/common/FilePreviewer/ FilePreviewer.constants.ts, FilePreviewer.types.ts; ui:components/common/MarkdownEditor/ markdownComponents.tsx

## PdfRenderer.tsx
- 이 파일을 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.tsx
- 이 파일이 씀 (2): ui-core:components/foundations/ typography.tsx; ui:components/common/FilePreviewer/ FilePreviewer.types.ts

## TextRenderer.tsx
- 이 파일을 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.tsx
- 이 파일이 씀 (2): ui:components/common/FilePreviewer/ FilePreviewer.constants.ts, FilePreviewer.types.ts

## UnsupportedRenderer.tsx
- 이 파일을 씀 (1): ui:components/common/FilePreviewer/ FilePreviewer.tsx
- 이 파일이 씀 (3): ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/FilePreviewer/ FilePreviewer.types.ts
