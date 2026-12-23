# openmetadata-ui/src/main/resources/ui/src/components/Settings/Bot/BotDetails

봇(Bot) 상세 화면. BotDetails 가 봇 정보를 보여 주고 AuthMechanism 과 AuthMechanismForm 이 봇 인증 토큰과 방식을 관리한다.

## AuthMechanism.tsx
- 이 파일을 씀 (1): ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx
- 이 파일이 씀 (8): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/divider/ divider.tsx; ui-core:components/base/input/ password-input.tsx; ui-core:components/foundations/ typography.tsx; ui:components/common/CopyToClipboardButton/ CopyToClipboardButton.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:utils/ BotsUtils.tsx
- 쓰는 스키마 (3): schema:auth/ personalAccessToken.json; schema:entity/ bot.json; schema:entity/teams/ user.json

## AuthMechanismForm.tsx
- 이 파일을 씀 (1): ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx
- 이 파일이 씀 (9): ui-core:/ index.ts; ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/form/ hook-form.tsx; ui-core:components/foundations/ typography.tsx; ui:enums/ Axios.enum.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ BotsUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (4): schema:auth/ personalAccessToken.json; schema:entity/teams/ user.json; schema:scim/ scimConfiguration.json; schema:settings/ settings.json

## BotDetails.component.tsx
- 이 파일을 씀 (1): ui:pages/BotDetailsPage/ BotDetailsPage.tsx
- 이 파일이 씀 (26): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/card/ card.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/base/input/ input.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Check.tsx, XClose.tsx; ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/Settings/Bot/BotDetails/ BotDetails.interfaces.ts; ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/InheritedRolesCard/ InheritedRolesCard.component.tsx; ui:components/common/RolesCard/ RolesCard.component.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, RouterUtils.ts, ToastUtils.ts; ui:utils/common/ layout.utils.ts
- 쓰는 스키마 (1): schema:entity/teams/ role.json

## BotDetails.interfaces.ts
- 이 파일을 씀 (1): ui:components/Settings/Bot/BotDetails/ BotDetails.component.tsx
- 이 파일이 씀 (1): ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (2): schema:entity/ bot.json; schema:entity/teams/ user.json
