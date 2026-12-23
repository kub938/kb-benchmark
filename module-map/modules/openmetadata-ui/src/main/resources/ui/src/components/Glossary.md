# openmetadata-ui/src/main/resources/ui/src/components/Glossary

용어집 화면의 최상위 GlossaryV1 컴포넌트와 용어집 상태를 보관하는 useGlossaryStore. 용어집과 용어 목록을 관리한다.

## GlossaryV1.component.tsx
- 이 파일을 씀 (2): ui:components/Glossary/GlossaryVersion/ GlossaryVersion.component.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx
- 이 파일이 씀 (26): ui:components/AppRouter/ withActivityFeed.tsx; ui:components/Customization/GenericProvider/ GenericProvider.tsx; ui:components/Glossary/ GlossaryV1.interfaces.ts, useGlossary.store.ts; ui:components/Glossary/AddGlossaryTermForm/ AddGlossaryTermForm.interface.ts; ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/Glossary/GlossaryTermDrawer/ GlossaryTermDrawer.tsx; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/common/DeleteModal/ DeleteModal.tsx; ui:components/common/EmptyPlaceholder/ PermissionPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ constants.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts, PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:hooks/ useCustomPages.ts; ui:hooks/governance/glossary/ useGlossaryProposals.ts; ui:hooks/useEntityPermissions/ useEntityPermissions.ts; ui:rest/ glossaryAPI.ts; ui:utils/ GlossaryPureUtils.ts, PermissionDerivation.ts, PermissionsUtils.ts, RouterUtils.ts, ToastUtils.ts, useRequiredParams.ts
- 쓰는 스키마 (3): schema:entity/data/ glossary.json, glossaryTerm.json; schema:system/ui/ page.json

## GlossaryV1.interfaces.ts
- 이 파일을 씀 (1): ui:components/Glossary/ GlossaryV1.component.tsx
- 이 파일이 씀 (2): ui:components/Explore/ ExplorePage.interface.ts; ui:interface/entity/ vote.interface.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json

## useGlossary.store.ts
- 이 파일을 씀 (12): ui:components/Customization/GenericWidget/ GenericWidget.tsx; ui:components/Glossary/ GlossaryV1.component.tsx; ui:components/Glossary/GlossaryDetails/ GlossaryDetails.component.tsx; ui:components/Glossary/GlossaryHeader/ GlossaryHeader.component.tsx; ui:components/Glossary/GlossaryTermTab/ GlossaryTermTab.component.tsx, GlossaryTermTab.utils.ts; ui:components/Glossary/GlossaryTerms/ GlossaryTermsV1.component.tsx; ui:components/Glossary/GlossaryVersion/ GlossaryVersion.component.tsx; ui:components/governance/glossary/GlossaryTermProperties/ GlossaryTermPropertyDeleteModal.tsx, GlossaryTermPropertyModal.tsx; ui:pages/Glossary/GlossaryPage/ GlossaryPage.component.tsx; ui:utils/ GlossaryPureUtils.ts
- 이 파일이 씀 (2): ui:rest/ glossaryAPI.ts; ui:utils/ GlossaryPureUtils.ts
- 쓰는 스키마 (2): schema:entity/data/ glossary.json, glossaryTerm.json
