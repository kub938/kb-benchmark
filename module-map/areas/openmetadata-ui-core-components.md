# 영역: openmetadata-ui-core-components

UI 에서 공용으로 쓰는 코어 컴포넌트 라이브러리 패키지 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-ui-core-components/src/main/resources/ui
UI 코어 컴포넌트 패키지의 빌드·테스트 설정. vite.config.ts가 index.ts 진입점을 찾고 vitest.config.ts, vitest.setup.ts가 테스트를 설정한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(vite.config.ts, vitest.setup.ts); 이름은 그대로
