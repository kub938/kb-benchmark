# openmetadata-ui/src/main/resources/ui/src/components/Settings/Team/TeamDetails/TeamsHeaderSection

팀 상세 상단 영역. TeamsInfo 가 팀 정보, TeamsSubscription 이 구독 웹훅, TeamsHeadingLabel 이 제목을 보여 주고 TeamHierarchyNameCell 이 계층 표의 이름 셀을 그린다.

## TeamHierarchyNameCell.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamHierarchy.tsx
- 이 파일이 씀 (3): ui:utils/ EntityNameUtils.ts, EntitySearchUtils.tsx, RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TeamsHeadingLabel.component.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (8): ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:constants/ constants.ts; ui:hooks/ authHooks.ts, useApplicationStore.ts; ui:utils/ EntityNameUtils.ts, EntityPermissionUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ team.json

## TeamsInfo.component.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/ TeamDetailsV1.tsx
- 이 파일이 씀 (17): ui-core:components/application/owner/ owner.tsx; ui-core:components/foundations/ typography.tsx; ui:components/MyData/Persona/PersonaSelectableList/ PersonaSelectableList.component.tsx; ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsSubscription.component.tsx; ui:components/common/DomainLabel/ DomainLabel.component.tsx; ui:components/common/TeamTypeSelect/ TeamTypeSelect.component.tsx; ui:components/common/UserTeamSelectableList/ UserTeamSelectableList.component.tsx; ui:constants/ constants.ts, regex.constants.ts; ui:enums/ entity.enum.ts; ui:hooks/ useApplicationStore.ts, useEntityRules.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:entity/teams/ team.json

## TeamsSubscription.component.tsx
- 이 파일을 씀 (1): ui:components/Settings/Team/TeamDetails/TeamsHeaderSection/ TeamsInfo.component.tsx
- 이 파일이 씀 (4): ui:components/Settings/Team/TeamDetails/ team.interface.ts; ui:constants/ Teams.constants.ts, constants.ts; ui:utils/ TeamUtils.ts
- 쓰는 스키마 (1): schema:type/ profile.json
