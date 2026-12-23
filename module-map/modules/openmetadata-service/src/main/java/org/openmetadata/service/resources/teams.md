# openmetadata-service/src/main/java/org/openmetadata/service/resources/teams

사용자, 팀, 역할, 페르소나를 관리하는 REST API. UserResource, TeamResource, RoleResource, PersonaResource 가 CRUD 를 처리하고 UserMapper 가 사용자 생성 요청을 변환한다. 토큰, 팀 계층, AI 컨텍스트 규칙, 자가 가입 여부(isSelfSignUpEnabled), 사용자 이름 중복 방지(ensureUniqueUsername), 역할 상승과 권한 필드 PATCH 검사(isPrivilegedUserPatchPath, hasRoleElevation)를 다룬다.

## PersonaMapper.java
- 이 파일을 씀 (1): service:resources/teams/ PersonaResource.java
- 이 파일이 씀 (3): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/teams/ createPersona.json; schema:entity/teams/ persona.json

## PersonaResource.java
- 이 파일을 씀 (1): service:jdbi3/ PersonaRepository.java
- 이 파일이 씀 (16): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:aicontext/ AIContextMarkdown.java, PersonaContextAccess.java, PersonaContextBuilder.java, PersonaContextCache.java; service:jdbi3/ ListFilter.java, PersonaRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/teams/ PersonaMapper.java; service:security/ Authorizer.java; service:security/policyevaluator/ OperationContext.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (8): schema:api/teams/ createPersona.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ persona.json; schema:type/ entityHistory.json, include.json, personaContext.json, personaContextDefinition.json, personaContextStatus.json
- API (1): ui:rest/ PersonaAPI.ts

## RoleMapper.java
- 이 파일을 씀 (1): service:resources/teams/ RoleResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (2): schema:api/teams/ createRole.json; schema:entity/teams/ role.json

## RoleResource.java
- 이 파일을 씀 (1): service:jdbi3/ RoleRepository.java
- 이 파일이 씀 (13): service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, RoleRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/teams/ RoleMapper.java; service:security/ Authorizer.java; service:seeding/ SeedDataGate.java; service:util/ EntityUtil.java, RestUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ ResultList.java
- 쓰는 스키마 (7): schema:api/data/ restoreEntity.json; schema:api/teams/ createRole.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ role.json; schema:type/ entityHistory.json, entityReference.json, include.json
- API (1): ui:rest/ rolesAPIV1.ts

## TeamMapper.java
- 이 파일을 씀 (1): service:resources/teams/ TeamResource.java
- 이 파일이 씀 (4): service:/ Entity.java; service:exception/ CatalogExceptionMessage.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java
- 쓰는 스키마 (3): schema:api/teams/ createTeam.json; schema:entity/teams/ team.json; schema:type/ include.json

## TeamResource.java
- 이 파일을 씀 (1): service:jdbi3/ TeamRepository.java
- 이 파일이 씀 (15): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:jdbi3/ ListFilter.java, TeamRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:resources/teams/ TeamMapper.java; service:security/ Authorizer.java, DefaultAuthorizer.java; service:security/policyevaluator/ OperationContext.java; service:util/ CSVExportResponse.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java, ResultList.java
- 쓰는 스키마 (12): schema:api/ bulkAssets.json; schema:api/data/ restoreEntity.json; schema:api/teams/ createTeam.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ team.json, teamHierarchy.json; schema:type/ bulkOperationResult.json, changeEvent.json, csvImportResult.json, entityHistory.json, entityReference.json, include.json
- API (2): ui:rest/ csvAPI.ts, teamsAPI.ts

## UserMapper.java
- 이 파일이 씀 (4): service:/ Entity.java; service:mapper/ EntityMapper.java; service:util/ EntityUtil.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java
- 쓰는 스키마 (2): schema:api/teams/ createUser.json; schema:entity/teams/ user.json

## UserResource.java
- 설명: 사용자 REST API. getCurrentLoggedInUser(/users/loggedInUser)가 보안 컨텍스트의 이름·이메일로 UserRepository.getLoggedInUserByNameAndEmail 을 불러 저장된 사용자를 돌려주고, 필요하면 토큰의 역할을 동기화한다. (⚠ 이 설명을 쓴 뒤 코드가 바뀜)
- 이 파일을 씀 (4): service:jdbi3/ UserRepository.java; service:security/auth/ BasicAuthenticator.java, BotTokenCache.java, TestLoginCredentialHandler.java
- 이 파일이 씀 (53): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java, OpenMetadataApplicationConfig.java; service:auth/ JwtResponse.java; service:exception/ CatalogExceptionMessage.java, CustomExceptionMessage.java, EntityNotFoundException.java; service:jdbi3/ CollectionDAO.java, ListFilter.java, RoleRepository.java, TeamRepository.java, TokenRepository.java, UserPreferencesRepository.java, UserRepository.java, EntityRepository.java; service:limits/ Limits.java; service:resources/ Collection.java, EntityResource.java; service:secrets/ ExternalSecretsManager.java, SecretsManager.java, SecretsManagerFactory.java; service:secrets/masker/ EntityMaskerFactory.java; service:security/ AuthServeletHandlerRegistry.java, AuthorizationException.java, Authorizer.java, CatalogPrincipal.java, DefaultAuthorizer.java, IdentityEndpoint.java, SecurityUtil.java; service:security/auth/ AuthenticatorHandler.java, CatalogSecurityContext.java, SecurityConfigurationManager.java; service:security/credentials/ Credentials.java; service:security/jwt/ JWTTokenGenerator.java; service:security/mask/ PIIMasker.java; service:security/policyevaluator/ OperationContext.java, ResourceContext.java, SubjectContext.java; service:security/saml/ JwtTokenCacheManager.java; service:security/session/ SessionService.java; service:util/ CSVExportResponse.java, EntityUtil.java, PasswordUtil.java, RestUtil.java, TokenUtil.java, UserUtil.java; service:util/email/ EmailUtil.java, TemplateConstants.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java, TokenInterface.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java, ResultList.java
- 쓰는 스키마 (29): schema:api/data/ restoreEntity.json; schema:api/teams/ createUser.json, userPreferences.json; schema:api/teams/preferences/ appModePreference.json; schema:auth/ basicAuth.json, changePasswordRequest.json, createPersonalToken.json, emailRequest.json, emailVerificationToken.json, generateToken.json, jwtAuth.json, loginRequest.json, logoutRequest.json, passwordResetRequest.json, personalAccessToken.json, registrationRequest.json, revokePersonalToken.json, revokeToken.json, serviceTokenEnum.json, tokenRefreshRequest.json; schema:configuration/ authenticationConfiguration.json, authorizerConfiguration.json; schema:entity/policies/accessControl/ resourceDescriptor.json; schema:entity/teams/ user.json; schema:type/ csvImportResult.json, entityHistory.json, entityReference.json, entityRelationship.json, include.json
- API (4): ui:rest/ auth-API.ts, csvAPI.ts, teamsAPI.ts, userAPI.ts
