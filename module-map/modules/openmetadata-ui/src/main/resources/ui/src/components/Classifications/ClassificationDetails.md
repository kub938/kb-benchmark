# openmetadata-ui/src/main/resources/ui/src/components/Classifications/ClassificationDetails

분류(Classification) 상세 화면. ClassificationDetails가 태그 목록을 보여 주고 useTagUsageCounts 로 태그별 자산 사용 횟수를 조회한다.

## ClassificationDetails.interface.ts
- 이 파일을 씀 (2): ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx; ui:pages/TagsPage/ TagsPage.tsx
- 이 파일이 씀 (2): ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:pages/TagsPage/ TagsPage.interface.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/classification/ classification.json, tag.json

## ClassificationDetails.tsx
- 이 파일을 씀 (2): ui:pages/ClassificationVersionPage/ ClassificationVersionPage.tsx; ui:pages/TagsPage/ TagsPage.tsx
- 이 파일이 씀 (58): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/page-header/ page-header.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ Classification.tsx, Download01.tsx, Edit01.tsx, Lock01.tsx, Plus.tsx, RefreshCcw01.tsx, Tag01.tsx, Upload01.tsx; ui:components/Classifications/ClassificationDetails/ ClassificationDetails.interface.ts, useTagUsageCounts.ts; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/DataAssets/DataAssetsHeader/ StatItem.component.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Entity/EntityPageTitle/ EntityPageTitle.tsx; ui:components/common/Badge/ Badge.component.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageButton.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/NextPrevious/ NextPrevious.interface.ts; ui:components/common/Table/ Table.interface.ts, TableV2.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:components/common/WidgetCard/ WidgetCard.tsx; ui:constants/ Customize.constants.ts, Export.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useAppMode.ts, useApplicationStore.ts, useEntityRules.ts, useFqn.ts; ui:hooks/paging/ usePaging.ts; ui:rest/ tagAPI.ts; ui:utils/ ClassificationPureUtils.ts, ClassificationUtils.tsx, EntityNameUtils.ts, EntityPureUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, RouterUtils.ts, StringUtils.ts, TagClassBase.ts, ToastUtils.ts
- 쓰는 스키마 (5): schema:entity/ type.json; schema:entity/classification/ classification.json, tag.json; schema:entity/policies/ policy.json; schema:type/ paging.json

## useTagUsageCounts.ts
- 이 파일을 씀 (1): ui:components/Classifications/ClassificationDetails/ ClassificationDetails.tsx
- 이 파일이 씀 (3): ui:enums/ search.enum.ts; ui:rest/ miscAPI.ts; ui:utils/ TagsPureUtils.ts
- 쓰는 스키마 (1): schema:entity/classification/ tag.json
