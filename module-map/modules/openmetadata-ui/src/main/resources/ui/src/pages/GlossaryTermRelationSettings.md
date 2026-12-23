# openmetadata-ui/src/main/resources/ui/src/pages/GlossaryTermRelationSettings

용어집 용어 관계 유형 설정 페이지. GlossaryTermRelationSettings 가 RelationshipTypeTable 과 RelationshipTypeForm 으로 관계 유형과 카디널리티를 관리한다.

## GlossaryTermRelationSettings.tsx
- 이 파일을 씀 (1): ui:components/AppRouter/ SettingsRouter.tsx
- 이 파일이 씀 (21): ui-core:components/application/modals/ modal.tsx; ui-core:components/application/pagination/ pagination.tsx; ui-core:components/application/slideout-menus/ slideout-menu.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/foundations/ typography.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx, TitleBreadcrumb.interface.ts; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:hooks/ authHooks.ts; ui:pages/GlossaryTermRelationSettings/ RelationshipTypeForm.tsx, RelationshipTypeForm.utils.ts, RelationshipTypeForm.validation.ts, RelationshipTypeTable.tsx; ui:rest/ glossaryAPI.ts, ontologyAPI.ts; ui:utils/ GlobalSettingsUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json

## RelationshipTypeForm.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceGlossaryFormPage.tsx; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx
- 이 파일이 씀 (7): ui-core:/ index.ts; ui-core:components/base/checkbox/ checkbox.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/base/select/ select.tsx; ui-core:components/base/textarea/ textarea.tsx; ui-core:components/foundations/ typography.tsx; ui:pages/GlossaryTermRelationSettings/ RelationshipTypeForm.utils.ts
- 쓰는 스키마 (1): schema:api/data/ createRelationshipType.json

## RelationshipTypeForm.utils.ts
- 이 파일을 씀 (5): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceGlossaryFormPage.tsx; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx, RelationshipTypeForm.tsx, RelationshipTypeForm.validation.ts, RelationshipTypeTable.tsx
- 쓰는 스키마 (2): schema:api/data/ createRelationshipType.json; schema:entity/data/ relationshipType.json

## RelationshipTypeForm.validation.ts
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceGlossaryFormPage.tsx; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx
- 이 파일이 씀 (1): ui:pages/GlossaryTermRelationSettings/ RelationshipTypeForm.utils.ts
- 쓰는 스키마 (2): schema:api/data/ createRelationshipType.json; schema:entity/data/ relationshipType.json

## RelationshipTypeTable.tsx
- 이 파일을 씀 (2): ui:components/discovery/personal-space/Profile/tabs/governance/ GovernanceGlossaryList.tsx; ui:pages/GlossaryTermRelationSettings/ GlossaryTermRelationSettings.tsx
- 이 파일이 씀 (11): ui-core:/ index.ts; ui-core:components/application/table/ table.tsx; ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button-utility.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, Edit01.tsx, Lock01.tsx, Trash01.tsx, XClose.tsx; ui:pages/GlossaryTermRelationSettings/ RelationshipTypeForm.utils.ts
- 쓰는 스키마 (1): schema:entity/data/ relationshipType.json
