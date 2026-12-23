# openmetadata-ui/src/main/resources/ui/src/components/common/DomainSelect

도메인 TreeSelect 선택기 DomainSelect. domainToTreeNode, fetchAllDomainChildren, buildDomainSearchQuery 로 도메인 트리를 만들고 DomainSelectTrigger 가 트리거를 담당한다.

## DomainSelect.tsx
- 이 파일을 씀 (7): ui:components/NavBar/ NavBar.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/components/ DomainsRow.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersAddTeamForm.tsx, MembersCreateUserForm.tsx, MembersTeamInfoWidgets.tsx
- 이 파일이 씀 (14): ui-core:components/application/tag/ domain-tag.tsx; ui-core:components/application/tree-select/ tree-select.tsx, tree-select.types.ts; ui-core:icons/ Globe01.tsx; ui:components/common/DomainSelect/ DomainSelect.types.ts, DomainSelect.utils.tsx; ui:constants/ constants.ts; ui:hooks/governance/domain/ useDomainStyles.ts; ui:rest/ domainAPI.ts; ui:utils/ DomainRestrictionUtils.ts, DomainSyncUtils.ts, EntityNameUtils.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/domains/ domain.json

## DomainSelect.types.ts
- 이 파일을 씀 (2): ui:components/common/DomainSelect/ DomainSelect.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.interface.ts
- 이 파일이 씀 (1): ui-core:components/application/tree-select/ tree-select.types.ts
- 쓰는 스키마 (1): schema:entity/ type.json

## DomainSelect.utils.tsx
- 이 파일을 씀 (1): ui:components/common/DomainSelect/ DomainSelect.tsx
- 이 파일이 씀 (8): ui-core:components/application/tree-select/ tree-select.types.ts; ui-core:icons/ Globe01.tsx, GlobeLinked.tsx; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, EntityReferenceUtils.ts, Fqn.ts, StringUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/domains/ domain.json

## DomainSelectTrigger.tsx
- 이 파일을 씀 (3): ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/DomainSelectableList/ DomainSelectableList.component.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersTeamInfoWidgets.tsx
