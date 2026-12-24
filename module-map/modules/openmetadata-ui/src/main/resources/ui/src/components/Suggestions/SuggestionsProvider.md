# openmetadata-ui/src/main/resources/ui/src/components/Suggestions/SuggestionsProvider

제안(Suggestion) 데이터를 불러와 SuggestionsContext 로 하위에 공급하고 수락/거절 동작을 처리하는 SuggestionsProvider. useSuggestionsContext 로 쓴다.

## SuggestionsProvider.interface.ts
- 이 파일을 씀 (2): ui:components/Suggestions/SuggestionsProvider/ SuggestionsProvider.tsx; ui:utils/Suggestion/ SuggestionUtils.tsx
- 이 파일이 씀 (2): ui:enums/ Suggestion.enum.ts; ui:types/ taskSuggestion.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## SuggestionsProvider.tsx
- 이 파일을 씀 (10): ui:components/AppRouter/ withSuggestions.tsx; ui:components/DataAssets/DataAssetsHeader/ DataAssetsHeader.component.tsx; ui:components/Database/TableDescription/ TableDescription.component.tsx; ui:components/Suggestions/SuggestionsAlert/ SuggestionsAlert.tsx; ui:components/Suggestions/SuggestionsSlider/ SuggestionsSlider.tsx; ui:components/Tag/TagsContainerV2/ TagsContainerV2.tsx; ui:components/common/AvatarCarousel/ AvatarCarousel.tsx; ui:components/common/AvatarCarouselItem/ AvatarCarouselItem.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx
- 이 파일이 씀 (12): ui:components/Suggestions/SuggestionsProvider/ SuggestionsProvider.interface.ts; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ Suggestion.enum.ts, entity.enum.ts; ui:hooks/ useFqn.ts, usePubSub.ts; ui:rest/ suggestionsAPI.ts; ui:types/ taskSuggestion.ts; ui:utils/ ToastUtils.ts, useRequiredParams.ts; ui:utils/Suggestion/ SuggestionUtils.tsx
- 쓰는 스키마 (1): schema:entity/ type.json
