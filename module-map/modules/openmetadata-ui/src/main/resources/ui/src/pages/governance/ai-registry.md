# openmetadata-ui/src/main/resources/ui/src/pages/governance/ai-registry

(설명 없음)

## AIRegistryDetailPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (37): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/tabs/ tabs.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ ClockRewind.tsx, Edit01.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, PermissionPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/common/RichTextEditor/ RichTextEditorPreviewNew.tsx; ui:components/discovery/personal-space/ personalSpace.constants.ts; ui:components/discovery/personal-space/InboxPage/components/ TaskDetailPanel.tsx; ui:components/governance/ai-registry/ RegistryAssetActions.tsx, RegistryAssetForm.tsx; ui:constants/ aiRegistry.constants.ts, constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useAppMode.ts; ui:pages/governance/ai-registry/ RegistryAssetHeader.tsx, RegistryAssetSearch.tsx, RegistryDetail.types.ts, RegistryDetail.utils.ts, RegistryDetailContent.tsx, RegistryDetailEditor.tsx, RegistryMetadata.tsx, RegistrySocialActions.tsx, RegistryVersionHistory.tsx; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts

## AIRegistryPage.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ AuthenticatedAppRouter.tsx
- 이 파일이 씀 (23): ui-core:components/application/page-layout/ page-layout.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ CpuChip01.tsx; ui:components/common/DocumentTitle/ DocumentTitle.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, NoFilteredResultsPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:components/governance/ai-registry/ RegistryAssetForm.tsx, aiRegistry.module.ts; ui:hooks/ useAppMode.ts, useDomainStore.ts; ui:hooks/governance/ useRegistryCreateTypes.ts; ui:pages/governance/ai-registry/ RegistryAssetSearch.tsx, RegistryBrowse.utils.ts, RegistryFilterBar.tsx, RegistryPresentation.constants.ts, RegistryResults.tsx, RegistrySearch.utils.ts; ui:utils/ RouterUtils.ts

## RegistryApplicationDetail.utils.ts
- 이 파일을 씀 (3): ui:pages/governance/ai-registry/ RegistryDetail.utils.ts, RegistryExecutionList.tsx, RegistryServerDetail.utils.ts
- 이 파일이 씀 (2): ui:pages/governance/ai-registry/ RegistryDetail.types.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/ai/ aiApplication.json

## RegistryAssetHeader.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (25): ui-core:components/application/owner/ owner.tsx; ui-core:components/application/tag/ classification-tag.tsx, domain-tag.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ Edit01.tsx; ui:components/Certification/ Certification.component.tsx; ui:components/common/CertificationTag/ CertificationTag.tsx; ui:components/common/CopyButton/ CopyButton.tsx; ui:components/common/HeaderBreadcrumb/ HeaderBreadcrumb.component.tsx; ui:components/common/TierCard/ TierCard.tsx; ui:constants/ aiRegistry.constants.ts, constants.ts; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx, RegistryPresentation.constants.ts, RegistryStatus.utils.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityNameUtils.ts, Fqn.ts, RouterUtils.ts, TablePureUtils.ts, TagsPureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/policies/ policy.json

## RegistryAssetSearch.tsx
- 이 파일을 씀 (3): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx, AIRegistryPage.tsx, RegistryTopBar.tsx
- 이 파일이 씀 (12): ui-core:/ index.ts; ui-core:components/application/popover/ popover.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Search.tsx; ui:components/platform/ai-shell/GlobalSearch/ GlobalSearch.constants.ts; ui:constants/ aiRegistry.constants.ts; ui:hooks/ useDomainStore.ts; ui:hooks/common/ useDebouncedValue.ts; ui:pages/governance/ai-registry/ RegistryPresentation.constants.ts; ui:rest/ searchAPI.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts

## RegistryBrowse.utils.ts
- 이 파일을 씀 (6): ui:pages/governance/ai-registry/ AIRegistryPage.tsx, RegistryFacet.tsx, RegistryFilterBar.tsx, RegistryPresentation.constants.ts, RegistryResults.tsx, RegistrySearch.utils.ts
- 이 파일이 씀 (3): ui:constants/ aiRegistry.constants.ts; ui:pages/governance/ai-registry/ RegistryStatus.utils.ts; ui:rest/ aiRegistryAPI.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## RegistryDetail.types.ts
- 이 파일을 씀 (7): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx, RegistryApplicationDetail.utils.ts, RegistryDetail.utils.ts, RegistryDetailContent.tsx, RegistryExecutionList.tsx, RegistryServerDetail.utils.ts, RegistrySpecification.tsx
- 쓰는 스키마 (1): schema:type/ entityReference.json

## RegistryDetail.utils.ts
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (4): ui:pages/governance/ai-registry/ RegistryApplicationDetail.utils.ts, RegistryDetail.types.ts, RegistryServerDetail.utils.ts; ui:rest/ aiRegistryAPI.ts
- 쓰는 스키마 (3): schema:entity/ai/ aiSkill.json, llmModel.json, promptTemplate.json

## RegistryDetailContent.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (17): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui:components/ActivityFeed/ActivityFeedProvider/ ActivityFeedProvider.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.component.tsx, ActivityFeedTab.interface.ts; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ aiRegistry.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/governance/dataContract/ useEntityDataContract.ts; ui:pages/governance/ai-registry/ RegistryDetail.types.ts, RegistryExecutionList.tsx, RegistryLineage.tsx, RegistrySpecification.tsx; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## RegistryDetailEditor.tsx
- 이 파일을 씀 (4): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx, RegistryAssetHeader.tsx, RegistryMetadata.tsx, RegistrySpecification.tsx
- 이 파일이 씀 (11): ui-core:components/application/modals/ simple-modal.tsx; ui-core:components/base/form/ hook-form.tsx; ui:components/governance/ai-registry/ RegistryAssetField.tsx, RegistryAssetForm.constants.ts, RegistryAssetForm.types.ts, RegistryAssetForm.utils.ts, RegistryPackageFields.tsx; ui:constants/ aiRegistryPermissions.constants.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ ToastUtils.ts

## RegistryExecutionList.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ RegistryDetailContent.tsx
- 이 파일이 씀 (9): ui-core:components/base/box/ box.tsx; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx, SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:pages/governance/ai-registry/ RegistryApplicationDetail.utils.ts, RegistryDetail.types.ts, RegistrySpecification.tsx; ui:rest/ aiRegistryExecutionsAPI.ts; ui:utils/date-time/ DateTimeUtils.ts
- 쓰는 스키마 (1): schema:entity/ai/ agentExecution.json

## RegistryFacet.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ RegistryFilterBar.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:icons/ DataProduct.tsx, Globe01.tsx; ui:constants/ aiRegistry.constants.ts; ui:hooks/ useDomainStore.ts; ui:hooks/common/ useDebouncedValue.ts; ui:pages/governance/ai-registry/ RegistryBrowse.utils.ts, RegistryPresentation.constants.ts; ui:rest/ miscAPI.ts

## RegistryFilterBar.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryPage.tsx
- 이 파일이 씀 (16): ui-core:/ index.ts; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:icons/ CheckCircle.tsx, Columns03.tsx, FilterFunnel01.tsx, Grid01.tsx, List.tsx, Plus.tsx; ui:components/common/SearchBarComponent/ SearchBar.component.tsx; ui:constants/ aiRegistry.constants.ts; ui:pages/governance/ai-registry/ RegistryBrowse.utils.ts, RegistryFacet.tsx, RegistryPresentation.constants.ts

## RegistryLineage.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ RegistryDetailContent.tsx
- 이 파일이 씀 (6): ui-core:components/base/box/ box.tsx; ui:components/Explore/EntitySummaryPanel/LineageTab/ LineageTabContent.tsx; ui:components/common/EmptyPlaceholder/ SomethingWentWrongPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:rest/ aiRegistryAPI.ts, lineageAPI.ts

## RegistryMetadata.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (19): ui-core:components/application/tag/ classification-tag.tsx, data-product-tag.tsx, glossary-tag.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ Edit01.tsx; ui:components/common/ClassificationTagPicker/ ClassificationTagPicker.tsx; ui:components/common/CustomPropertyTable/ CustomPropertyTable.tsx; ui:components/common/GlossaryTermPicker/ GlossaryTermPicker.tsx; ui:constants/ aiRegistry.constants.ts; ui:pages/governance/ai-registry/ RegistryDetailEditor.tsx; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityNameUtils.ts, EntityRightPanelClassBase.ts, RouterUtils.ts, TablePureUtils.ts, TagsPureUtils.ts
- 쓰는 스키마 (1): schema:type/ tagLabel.json

## RegistryPresentation.constants.ts
- 이 파일을 씀 (7): ui:pages/governance/ai-registry/ AIRegistryPage.tsx, RegistryAssetHeader.tsx, RegistryAssetSearch.tsx, RegistryFacet.tsx, RegistryFilterBar.tsx, RegistryResults.tsx, RegistrySearch.utils.ts
- 이 파일이 씀 (15): ui-core:components/base/badges/ badge-types.ts; ui-core:icons/ Alert.tsx, Check.tsx, Clock.tsx, CpuChip01.tsx, MessageTextSquare01.tsx, MlModel.tsx, Server01.tsx, ShieldTick.tsx, Sparkle.tsx, Stars01.tsx; ui:constants/ aiRegistry.constants.ts; ui:pages/governance/ai-registry/ RegistryBrowse.utils.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityStatusUtils.ts

## RegistryResults.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryPage.tsx
- 이 파일이 씀 (22): ui-core:/ index.ts; ui-core:components/application/owner/ owner-avatar-stack.tsx, owner-utils.ts; ui-core:components/application/tag/ data-product-tag.tsx, domain-tag.tsx; ui-core:components/base/avatar/ avatar-group.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ CheckCircle.tsx, ClipboardCheck.tsx; ui:components/discovery/personal-space/InboxPage/ useCurrentUserIds.ts; ui:hooks/governance/ useRegistryReviewTasks.ts; ui:pages/governance/ai-registry/ RegistryBrowse.utils.ts, RegistryPresentation.constants.ts; ui:utils/ BlockEditorPureUtils.ts, EntityNameUtils.ts, RouterUtils.ts; ui:utils/GlossaryReview/ GlossaryReview.utils.ts; ui:utils/date-time/ DateTimeUtils.ts

## RegistrySearch.utils.ts
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryPage.tsx
- 이 파일이 씀 (5): ui:constants/ aiRegistry.constants.ts; ui:pages/governance/ai-registry/ RegistryBrowse.utils.ts, RegistryPresentation.constants.ts, RegistryStatus.utils.ts; ui:rest/ searchAPI.ts

## RegistryServerDetail.utils.ts
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ RegistryDetail.utils.ts
- 이 파일이 씀 (3): ui:pages/governance/ai-registry/ RegistryApplicationDetail.utils.ts, RegistryDetail.types.ts; ui:utils/ EntityNameUtils.ts
- 쓰는 스키마 (1): schema:entity/ai/ mcpServer.json

## RegistrySocialActions.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (13): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ ClipboardCheck.tsx, Star01.tsx, StarFilled.tsx; ui:components/ActivityFeed/ActivityFeedTab/ ActivityFeedTab.interface.ts; ui:components/Entity/Voting/ Voting.component.tsx; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts; ui:rest/ aiRegistryAPI.ts; ui:utils/ EntityVoteUtils.ts, RouterUtils.ts, ToastUtils.ts

## RegistrySpecification.tsx
- 이 파일을 씀 (2): ui:pages/governance/ai-registry/ RegistryDetailContent.tsx, RegistryExecutionList.tsx
- 이 파일이 씀 (13): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/card/ card.tsx; ui-core:icons/ CpuChip01.tsx, Edit01.tsx; ui:enums/ entity.enum.ts; ui:pages/governance/ai-registry/ RegistryDetail.types.ts, RegistryDetailEditor.tsx; ui:utils/ EntityLinkUtils.ts, EntityNameUtils.ts, StringUtils.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## RegistryStatus.utils.ts
- 이 파일을 씀 (3): ui:pages/governance/ai-registry/ RegistryAssetHeader.tsx, RegistryBrowse.utils.ts, RegistrySearch.utils.ts
- 이 파일이 씀 (1): ui:rest/ aiRegistryAPI.ts

## RegistryTopBar.tsx
- 이 파일을 씀 (1): ui:components/NavBar/ NavBar.tsx
- 이 파일이 씀 (9): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:icons/ Bell01.tsx, CpuChip01.tsx, HelpCircle.tsx; ui:components/MyData/Widgets/MyTasksWidget/ useMyTasksPath.ts; ui:constants/ docs.constant.ts; ui:pages/governance/ai-registry/ RegistryAssetSearch.tsx

## RegistryVersionHistory.tsx
- 이 파일을 씀 (1): ui:pages/governance/ai-registry/ AIRegistryDetailPage.tsx
- 이 파일이 씀 (5): ui-core:components/base/buttons/ button.tsx; ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeLine.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ aiRegistry.constants.ts; ui:rest/ aiRegistryAPI.ts
