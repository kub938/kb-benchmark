# openmetadata-ui/src/main/resources/ui/src/components/MyData/CustomizableComponents/CustomiseLandingPageHeader

랜딩 페이지 헤더를 사용자 지정하는 CustomiseLandingPageHeader. 검색창(CustomiseSearchBar), 도메인 선택, RecentlyViewedCarousel 을 포함한다.

## CustomiseLandingPageHeader.interface.ts
- 이 파일을 씀 (1): ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader/ CustomiseLandingPageHeader.tsx
- 이 파일이 씀 (1): ui:rest/ announcementsAPI.ts
- 쓰는 스키마 (1): schema:entity/docStore/ document.json

## CustomiseLandingPageHeader.tsx
- 이 파일을 씀 (3): ui:components/MyData/CustomizableComponents/CustomizeMyData/ CustomizeMyData.tsx; ui:components/MyData/HeaderTheme/ HeaderTheme.tsx; ui:pages/MyDataPage/ MyDataPage.component.tsx
- 이 파일이 씀 (12): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/MyData/CustomizableComponents/CustomiseHomeModal/ CustomiseHomeModal.tsx; ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader/ CustomiseLandingPageHeader.interface.ts, CustomiseSearchBar.tsx, LandingPageDomainSelector.tsx, RecentlyViewedCarousel.tsx; ui:components/MyData/Widgets/AnnouncementsWidgetV1/ AnnouncementsWidgetV1.component.tsx; ui:constants/ Mydata.constants.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ announcementsAPI.ts; ui:utils/ ColorUtils.ts, ToastUtils.ts

## CustomiseSearchBar.constants.ts
- 이 파일을 씀 (1): ui:utils/ CustomizeMyDataPageClassBase.ts
- 이 파일이 씀 (2): ui:enums/ Explore.enum.ts, search.enum.ts

## CustomiseSearchBar.tsx
- 이 파일을 씀 (1): ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader/ CustomiseLandingPageHeader.tsx
- 이 파일이 씀 (10): ui:components/AppBar/ SearchOptions.tsx, Suggestions.tsx; ui:context/TourProvider/ TourProvider.tsx; ui:enums/ tour.enum.ts; ui:hooks/ useApplicationStore.ts, useSearchStore.ts; ui:hooks/useCustomLocation/ useCustomLocation.ts; ui:utils/ CustomizeMyDataPageClassBase.ts, RecentActivityUtils.ts, RouterUtils.ts

## LandingPageDomainSelector.tsx
- 이 파일을 씀 (1): ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader/ CustomiseLandingPageHeader.tsx
- 이 파일이 씀 (4): ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:constants/ constants.ts; ui:hooks/ useDomainStore.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## RecentlyViewedCarousel.tsx
- 이 파일을 씀 (1): ui:components/MyData/CustomizableComponents/CustomiseLandingPageHeader/ CustomiseLandingPageHeader.tsx
- 이 파일이 씀 (5): ui:enums/ entity.enum.ts; ui:utils/ CustomizableLandingPageCarouselUtils.tsx, EntityLinkUtils.ts, LandingPageWidgetIconUtils.tsx, RecentActivityUtils.ts
