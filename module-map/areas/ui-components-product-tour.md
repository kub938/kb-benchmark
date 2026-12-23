# 영역: ui-components-product-tour

신규 사용자를 위한 제품 투어 화면과 단계 안내 컴포넌트 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/product-tour/ProductTour
제품 투어(ProductTour)를 실행하는 컴포넌트. 대상 요소가 안정될 때까지 기다리고(waitForStableTarget) 스크롤, 포커스, 투어 종료(leaveTour)와 화면 전환을 처리한다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/AppRouter, ui-core:components/application/modals, ui-core:components/base/buttons

## ui:components/product-tour/ProductTourPathRecorder
Help > Tour 를 연 페이지 경로를 기억해 두는 ProductTourPathRecorder. 투어가 끝나면 그 페이지로 돌아가게 한다.
- 파일 1개
- 이어진 모듈: ui:components/product-tour/ProductTour, ui:hooks/product-tour

## ui:components/product-tour/ProductTourStepContent
제품 투어 단계의 안내 문구를 보여 주는 ProductTourStepContent. 기능 이름을 굵게 표시한다.
- 파일 1개
- 이어진 모듈: ui:components/product-tour/ProductTour, ui:interface/product-tour, ui:utils/i18next
