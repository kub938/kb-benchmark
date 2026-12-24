# openmetadata-ui/src/main/resources/ui/src/components/Customization/CustomizeTabWidget

페이지 커스터마이징 화면에서 탭의 위젯을 끌어 놓아 배치하는 CustomizeTabWidget. tabLayouts 와 leftPanelWidget 이 바뀔 때만 위젯 배열을 다시 만든다.

## CustomizeTabWidget.tsx
- 이 파일을 씀 (5): ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage/ CustomiseGlossaryTermDetailPage.tsx; ui:pages/CustomizableDataProductPage/ CustomizableDataProductPage.tsx; ui:pages/CustomizableDomainPage/ CustomizableDomainPage.tsx; ui:pages/CustomizeDetailsPage/ CustomizeDetailsPage.tsx; ui:utils/CustomizeGlossaryTerm/ CustomizeGlossaryTermBaseClass.ts
- 이 파일이 씀 (18): ui:components/AppRouter/ withSuspenseFallback.tsx; ui:components/Customization/GenericTab/ LeftPanelContainer.tsx; ui:components/Customization/GenericWidget/ GenericWidget.tsx; ui:components/MyData/CustomizableComponents/AddDetailsPageWidgetModal/ AddDetailsPageWidgetModal.tsx; ui:components/MyData/CustomizableComponents/EmptyWidgetPlaceholder/ EmptyWidgetPlaceholder.tsx; ui:components/common/DraggableTabs/ DraggableTabs.tsx; ui:constants/ CustomizeWidgets.constants.ts; ui:enums/ CustomizablePage.enum.ts, CustomizeDetailPage.enum.ts, entity.enum.ts; ui:hooks/ useGridLayoutDirection.ts; ui:pages/CustomizablePage/ CustomizablePage.interface.ts, CustomizeStore.ts; ui:utils/ CustomizableLandingPagePureUtils.ts, EntityNameUtils.ts; ui:utils/CustomizePage/ CustomizePageDispatchUtils.ts, CustomizePageEntityTabUtils.ts, CustomizePageWidgetUtils.ts
- 쓰는 스키마 (2): schema:system/ui/ page.json, uiCustomization.json
