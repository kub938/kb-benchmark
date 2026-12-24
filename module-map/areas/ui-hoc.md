# 영역: ui-hoc

컴포넌트를 감싸 기능을 더하는 고차 컴포넌트(HOC) 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:hoc
고차 컴포넌트 모음. LimitWrapper(사용 한도 제한), withActivePersonaHeader, withLanguageHeader(UI 언어 헤더), withDomainFilter, withLoader, withPageLayout.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(LimitWrapper.tsx, withDomainFilter.tsx, withPageLayout.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Auth/AuthProviders, ui:components/integration/ConnectionsPage, ui:hooks
