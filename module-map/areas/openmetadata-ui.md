# 영역: openmetadata-ui

UI 프로젝트의 Vite 빌드 설정과 Playwright 테스트 설정을 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-ui/src/main/resources/ui
UI 프로젝트 루트의 빌드와 테스트 설정. vite.config.ts 가 번들러를, playwright.config.ts 와 playwright.sso.config.ts 가 E2E 테스트를, vitest.browser.config.ts 가 브라우저 모드 통합 테스트를 설정한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(playwright.config.ts, vite.config.ts, vitest.browser.config.ts); 이름은 그대로
- 이어진 모듈: openmetadata-ui/src/main/resources/ui/vite

## openmetadata-ui/src/main/resources/ui/vite
Vite 빌드 설정 보조 코드. chunks.ts 의 createChunkClassifier 로 번들 청크를 분류하고 plugins.ts 가 폰트 preload 주입, HTML base path 변환, 번들 그래프 보고서를 맡는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(chunks.ts, plugins.ts); 새 이름: createAppShellChunk, serviceIconsAsFiles, BundleGraphReportOptions
- 이어진 모듈: openmetadata-ui/src/main/resources/ui
