# openmetadata-ui/src/main/resources/ui/src/components/Glossary/GlossaryHeader

용어집과 용어 상세의 헤더 GlossaryHeader. 브레드크럼, 제목, 액션 메뉴를 그리고 GlossaryHeaderWidget 을 포함한다.

## GlossaryHeader.component.tsx
- 이 파일을 씀 (3): ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:utils/CustomizeGlossaryTerm/ CustomizeGlossaryTermBaseClass.ts
- 이 파일이 씀 (46): ui-core:components/application/page-header/ page-header.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/foundations/icon/ icon.tsx; ui-core:icons/ ChevronDown.tsx, RefreshCcw01.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/DataAssetsHeader/ StatItem.component.tsx; ui:components/Entity/EntityExportModalProvider/ EntityExportModalProvider.component.tsx; ui:components/Entity/EntityHeaderTitle/ EntityHeaderTitle.component.tsx; ui:components/Entity/EntityStatusBadge/ EntityStatusBadge.component.tsx; ui:components/Entity/Voting/ Voting.component.tsx; ui:components/Glossary/ useGlossary.store.ts; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.interface.tsx; ui:components/Glossary/ImportOntologyModal/ ImportOntologyModal.component.tsx; ui:components/Learning/LearningIcon/ LearningIcon.component.tsx; ui:components/Modals/ChangeParentHierarchy/ ChangeParentHierarchy.component.tsx; ui:components/Modals/EntityNameModal/ EntityNameModal.component.tsx; ui:components/Modals/IconColorModal/ IconColorModal.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/EntityPageInfos/ManageButton/ ManageMenu.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/IconPicker/ IconPicker.constants.ts; ui:components/common/ManageButtonContentItem/ ManageButtonContentItem.component.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.interface.ts; ui:constants/ Export.constants.ts, Learning.constants.ts, char.constants.ts, constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useApplicationStore.ts, useFqn.ts; ui:interface/entity/ vote.interface.ts; ui:rest/ glossaryAPI.ts; ui:utils/ EntityNameUtils.ts, EntityPureUtils.ts, EntityVoteUtils.ts, Fqn.ts, PermissionDerivation.ts, PermissionsUtils.ts, RouterUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (5): schema:entity/data/ glossary.json, glossaryTerm.json; schema:entity/policies/ policy.json; schema:type/ tagLabel.json, votes.json

## GlossaryHeader.interface.tsx
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:utils/CustomizeGlossaryTerm/ CustomizeGlossaryTermBaseClass.ts
- 이 파일이 씀 (1): ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (1): schema:entity/data/ glossaryTerm.json

## GlossaryHeaderWidget.tsx
- 이 파일을 씀 (2): ui:components/MyData/CustomizableComponents/CustomiseGlossaryTermDetailPage/ CustomiseGlossaryTermDetailPage.tsx; ui:utils/CustomizeGlossaryTerm/ CustomizeGlossaryTermBaseClass.ts
- 이 파일이 씀 (3): ui:components/Entity/EntityHeader/ EntityHeader.component.tsx; ui:constants/ constants.ts; ui:enums/ entity.enum.ts
