# openmetadata-ui/src/main/resources/ui/src/components/Settings/Bot/BotDetails

봇(Bot) 상세 화면. BotDetails 가 봇 정보를 보여 주고 AuthMechanism 과 AuthMechanismForm 이 봇 인증 토큰과 방식을 관리한다.

## AuthMechanism.tsx
- 이 파일을 씀 (1): ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx
- 이 파일이 씀 (3): ui:components/common/CopyToClipboardButton/ CopyToClipboardButton.tsx; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:utils/ BotsUtils.tsx
- 쓰는 스키마 (3): schema:auth/ personalAccessToken.json; schema:entity/ bot.json; schema:entity/teams/ user.json

## AuthMechanismForm.tsx
- 이 파일을 씀 (1): ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx
- 이 파일이 씀 (4): ui:constants/ constants.ts; ui:rest/ settingConfigAPI.ts; ui:utils/ BotsUtils.tsx, ToastUtils.ts
- 쓰는 스키마 (4): schema:auth/ personalAccessToken.json; schema:entity/teams/ user.json; schema:scim/ scimConfiguration.json; schema:settings/ settings.json

## BotDetails.component.tsx
- 이 파일을 씀 (1): ui:pages/BotDetailsPage/ BotDetailsPage.tsx
- 이 파일이 씀 (17): ui:components/PageLayoutV1/ PageLayoutV1.tsx; ui:components/Settings/Bot/BotDetails/ BotDetails.interfaces.ts; ui:components/Settings/Users/AccessTokenCard/ AccessTokenCard.component.tsx; ui:components/common/EntityDescription/ Description.tsx; ui:components/common/IconButtons/ EditIconButton.tsx; ui:components/common/InheritedRolesCard/ InheritedRolesCard.component.tsx; ui:components/common/RolesCard/ RolesCard.component.tsx; ui:components/common/TitleBreadcrumb/ TitleBreadcrumb.component.tsx; ui:constants/ GlobalSettings.constants.ts, constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:enums/ entity.enum.ts; ui:rest/ rolesAPIV1.ts; ui:utils/ EntityNameUtils.ts, PermissionDerivation.ts, RouterUtils.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/teams/ role.json

## BotDetails.interfaces.ts
- 이 파일을 씀 (1): ui:components/Settings/Bot/BotDetails/ BotDetails.component.tsx
- 이 파일이 씀 (1): ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (2): schema:entity/ bot.json; schema:entity/teams/ user.json
