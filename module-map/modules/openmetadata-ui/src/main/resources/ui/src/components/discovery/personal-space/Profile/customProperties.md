# openmetadata-ui/src/main/resources/ui/src/components/discovery/personal-space/Profile/customProperties

사용자 프로필의 커스텀 속성 목록. CustomPropertiesList, CustomPropertyRow, UserCustomPropertiesList 가 사용자 접근 권한에 따라 속성을 보여 준다.

## CustomPropertiesList.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesList.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamDetail.tsx
- 이 파일이 씀 (13): ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Settings02.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.constants.ts, CustomPropertyCard.interface.ts, CustomPropertyCard.utils.ts, CustomPropertySearchSortBar.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertyRow.tsx; ui:hooks/discovery/personal-space/ useCustomPropertyEditor.ts

## CustomPropertyRow.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx, UserCustomPropertiesSection.tsx
- 이 파일이 씀 (10): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Edit01.tsx; ui:components/common/CustomPropertyTable/CustomPropertyCard/ CustomPropertyCard.utils.ts, CustomPropertyHeader.tsx, CustomPropertyRenderers.ts; ui:constants/ constants.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:type/ customProperty.json

## UserCustomProperties.constants.ts
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesSection.tsx

## UserCustomProperties.types.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/customProperties/ UserCustomPropertiesList.tsx, UserCustomPropertiesSection.tsx
- 쓰는 스키마 (1): schema:entity/teams/ user.json

## UserCustomPropertiesList.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/tabs/members/ UserDetailTabContent.tsx
- 이 파일이 씀 (4): ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertiesList.tsx, UserCustomProperties.types.ts; ui:enums/ entity.enum.ts; ui:hooks/discovery/personal-space/ useUserCustomPropertyAccess.ts

## UserCustomPropertiesSection.tsx
- 이 파일을 씀 (1): ui:components/discovery/personal-space/Profile/ ProfileDetailsPanel.tsx
- 이 파일이 씀 (16): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ ArrowUpRight.tsx, ChevronDown.tsx, ChevronUp.tsx; ui:components/discovery/personal-space/Profile/customProperties/ CustomPropertyRow.tsx, UserCustomProperties.constants.ts, UserCustomProperties.types.ts; ui:components/discovery/personal-space/Profile/tabs/custom-properties/ CustomPropertiesPanel.utils.ts; ui:enums/ entity.enum.ts; ui:hooks/ authHooks.ts, useSettingsHash.ts; ui:hooks/discovery/personal-space/ useCustomPropertyEditor.ts, useUserCustomPropertyAccess.ts
