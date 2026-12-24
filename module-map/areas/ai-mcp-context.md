# 영역: ai-mcp-context

AI agents and governance, the MCP server, context memory, prompts, LLM clients.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-mcp/src/main/java/org/openmetadata/mcp
MCP 서버의 시작과 요청 처리를 맡는다. McpServer 가 도구와 프롬프트를 등록하고, McpAvailabilityFilter, OAuthWellKnownFilter, ToolCallLimiter 가 접근과 호출 횟수를 제어한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, service:

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth
MCP OAuth 의 데이터 모델. AccessToken, RefreshToken, AuthorizationCode, OAuthClientMetadata, OAuthMetadata(RFC 8414), ProtectedResourceMetadata(RFC 9728) 등을 정의한다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AccessToken.java, AuthorizationCode.java, OAuthAuthorizationServerProvider.java, OAuthClientMetadata.java, OAuthMetadata.java); 새 이름: keepKnownScopes, grantedScopes, getAuthorizationResponseIssParameterSupported, setAuthorizationResponseIssParameterSupported, getJwksUri, setJwksUri, getSubjectTypesSupported, setSubjectTypesSupported, getIdTokenSigningAlgValuesSupported, setIdTokenSigningAlgValuesSupported; 없어진 이름: getAudience, setAudience, isRedirectUriProvidedExplicitly, setRedirectUriProvidedExplicitly
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception
MCP OAuth 흐름의 예외. AuthorizeException, RegistrationException, TokenException 이 오류 코드와 설명을 담는다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts
MCP 프롬프트 정의. DefaultPromptsContext 가 JSON 에서 프롬프트를 읽어 callPrompt 로 실행하고 SearchPrompt 가 검색 프롬프트를 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(DefaultPromptsContext.java, SearchPrompt.java); 이름은 그대로
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, service:security/auth

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers
MCP OAuth 핸들러와 서블릿. AuthorizationHandler, RegistrationHandler(RFC 7591), RevocationHandler, BasicAuthLoginServlet, SSO 콜백을 받는 McpCallbackServlet 을 둔다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AuthorizationHandler.java, BasicAuthLoginServlet.java, McpCallbackServlet.java, RegistrationHandler.java, RevocationHandler.java); 새 이름: completeLogin, ValidatorBinding, isAnsweredOnAnotherHost, isCallbackOnAnotherHost, relayToMcpHost, completeSsoCallback; 없어진 이름: getClaimsMapping, getClaimsOrder, getPrincipalDomain, createIdTokenValidator, doPost, getServerOrigin, handleDirectIdTokenFlow, serveFragmentExtractionPage, isLoopback
- 이어진 모듈: service:security/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/html
MCP 로그인 화면 HTML 을 만드는 HtmlTemplates. generateLoginForm 과 escapeHtml 을 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(HtmlTemplates.java); 새 이름: generateErrorReturnPage, setSignInPageHeaders, generateConsentForm
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs
만료된 MCP OAuth 토큰을 지우는 Quartz 작업 OAuthTokenCleanupJob 과 이를 예약하는 OAuthTokenCleanupScheduler.
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/middleware
OAuth 클라이언트의 client_id 와 client_secret 을 검증하는 ClientAuthenticator. 실패하면 AuthenticationException 을 던진다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/model
OAuth 인가 오류 응답 AuthorizationErrorResponse. RFC 6749 의 error, error_description, state 를 담아 toQueryParams 로 변환한다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider
UserSSOOAuthProvider. MCP OAuth 에서 SSO 와 Basic Auth 로 사용자를 인증하고 클라이언트 등록, authorize, 인가 코드와 토큰 발급을 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserSSOOAuthProvider.java); 새 이름: PendingConsent, requireRegisteredRedirect, serveConsentPage, writeAccessDenied, handleConsentDecision, ConsentOutcome, completeConsent, consentResponseParams, serveConsentOutcome, handleSSOErrorCallback, GrantExchangeResult, exchangeWithGrantLock 외 6개; 없어진 이름: getCredentialAuthenticator, loadRefreshToken, loadAccessToken
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception, service:security

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository
MCP OAuth 상태를 DB 에 저장하는 저장소. 클라이언트 등록(BCrypt), 인가 코드, 액세스와 리프레시 토큰, 대기 중인 인가 요청을 다룬다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(McpPendingAuthRequestRepository.java, OAuthAuthorizationCodeRepository.java, OAuthClientRepository.java, OAuthTokenRepository.java); 새 이름: dao, storeConsent, takeConsent, dao, dao, accessTokenDAO, refreshTokenDAO, revokeAccessTokenIssuedTo, revokeRefreshTokenIssuedTo; 없어진 이름: deleteAccessToken
- 이어진 모듈: service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util
MCP OAuth 인증에 쓰는 유틸리티. ClientCredentialsExtractor 가 클라이언트 자격 증명을 읽고, McpResourceUri 가 리소스 URI 를 검증하며, UriUtils 가 리다이렉트 URI 를 만든다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, common/src/main/java/org/openmetadata/common/utils, openmetadata-mcp/src/main/java/org/openmetadata/mcp

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators
OIDC ID 토큰을 JWKS 서명으로 검증하는 IdTokenValidator. validateAndDecode 가 토큰을 해독하고 JWK 제공자는 결과를 캐시한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(IdTokenValidator.java); 새 이름: providerKeys; 없어진 이름: CachingMultiUrlJwkProvider, get
- 이어진 모듈: service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, schema:entity/services/connections/metadata

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport
MCP HTTP 전송 계층. HttpServletStatelessServerTransport 가 JSON-RPC 요청을 받고, OAuthHttpStatelessServerTransportProvider 가 OAuth 경로, CORS, 인증을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(HttpServletStatelessServerTransport.java, JsonRpcErrorBody.java, OAuthHttpStatelessServerTransportProvider.java); 새 이름: pathInContext, readBody, isJsonContentType, supportsProtocolVersion, unknownMethodError, writeResponse, setContextPath, warnIfBaseUrlMissesContextPath, buildResourceUri, buildProtectedResourceMetadata, mcpTokenAudience, addOpenIdDiscoveryFields 외 8개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools
MCP 도구 구현 모음. SearchMetadataTool, GetEntityTool, GetLineageTool, CreateEntityTool, PatchEntityTool 과 SPARQL, 온톨로지, 컨텍스트 조회 도구를 제공한다.
- 파일 49개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:security, schema:type, openmetadata-mcp/src/main/java/org/openmetadata/mcp/util, service:security/policyevaluator

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage
MCP 도구 호출을 한 건씩 DB 에 기록하는 McpUsageRecorder. record 가 실패해도 도구 실행에는 영향을 주지 않는다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, schema:entity/applications, schema:entity/applications/mcp, service:

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/util
MCP 도구가 함께 쓰는 유틸리티. PageCursor 페이지 커서, ResponseBudget 응답 크기 제한, McpParams 인자 변환, McpResponseTrim 응답 축소, HiddenCharacters 숨은 문자 제거를 맡는다.
- 파일 7개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:search/vector/utils

## service:aicontext
데이터 자산과 Persona 의 AI Context 를 조립해 마크다운으로 렌더링한다. AIContextBuilder, AIContextFinder, PersonaContextBuilder, PersonaContextCache 가 용어집·아티클·지표 지식과 권한 필터를 다룬다.
- 파일 20개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AIContextBuilder.java, AIContextFinder.java, AIContextFinderAccess.java, AIContextMarkdown.java, PersonaContextCache.java); 새 이름: withLinkedDocumentPills, findLinkedDocuments, loadDocuments, openableByCaller, extractedPills, findExtractedPills, contextFileRepository, appendColumnProfileRow, lowCardinalityValues, isLowCardinalityProfile, collectLowCardinalitySpans, joinCodeSpansWithinBudget 외 22개
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, service:security

## service:clients/llm
openmetadata.yaml 에서 읽은 LLM 설정을 보관하는 LlmConfigHolder. 다른 기능이 get 과 isEnabled 로 LLM 사용 여부와 설정을 확인한다.
- 파일 1개
- 이어진 모듈: service:, service:context/center, service:jdbi3, service:search

## service:context/center
Context Center 의 파일과 문서에서 지식 조각(ContextMemory)을 추출하는 서비스. ContextMemoryExtractor, ContextMemoryReconciler, 중복 탐지와 출처 공개 범위 처리를 맡는다.
- 파일 33개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ContextFileProcessingService.java, MemoryGlossaryDerivationQueue.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/context, service:

## service:context/entity
AI 채팅 프롬프트에 붙일 컨텍스트 엔티티 처리. ContextEntityPromptService 가 파일과 페이지 본문에서 관련 부분을 골라 토큰 한도에 맞춰 조립한다.
- 파일 6개
- 이어진 모듈: schema:type, service:jdbi3, schema:entity/data, common/src/main/java/org/openmetadata/common/utils

## service:context/outcome
메모리 결과 집계 기록. MemoryOutcomeWriter 가 재계산한 결과 카운터를 메모리에 쓰고 다시 색인한다.
- 파일 1개
- 이어진 모듈: schema:type, service:, service:jdbi3, service:resources/context

## service:context/review
Context 메모리 충돌 검토. MemoryConflictResolution 이 검토 작업의 결정을 적용하고, MemoryConflictReviewTasks 가 검토 작업을 열고 닫으며, ExtractedMemoryApprover 가 추출된 메모리를 승인한다.
- 파일 7개
- 이어진 모듈: schema:type, schema:entity/context, service:exception, service:jdbi3

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 21개 (폴더 전체 224개): AIApplicationConsumerRepository.java, AIApplicationRepository.java, AIAssetStatusSync.java, AIFrameworkControlRepository.java, AIGovernanceFrameworkRepository.java, AIGovernancePolicyRepository.java, AISkillRepository.java, AgentExecutionRepository.java, AiGovernanceDAOs.java, AuditReportRepository.java, ContextMemoryLifecycle.java, ContextMemoryRepository.java, LLMModelRepository.java, LLMServiceRepository.java, McpConnectionDAO.java, McpExecutionRepository.java, McpGrantTransaction.java, McpServerRepository.java, McpServiceRepository.java, PromptTemplateRepository.java, RegistryDefinition.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:resources/ai, service:util, service:

## service:llm
Anthropic, OpenAI, Bedrock, Google Gemini 에 대한 LLM 채팅 완성 클라이언트. LLMCompletionClient 의 동시 호출 제한과 LLMClientHolder 의 공유 인스턴스, 설정별 LLMCompletionClientFactory 를 포함한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AnthropicCompletionClient.java, BedrockCompletionClient.java, LLMClientHolder.java, LLMCompletionClient.java, OpenAICompletionClient.java); 새 이름: extractText, inferenceConfig, buildClient, getUnavailableReason, isMemoryExtractionEnabled, isMemoryExtractionSwitchedOn, supportsTemperature, usesMaxCompletionTokens, matchesModelPattern
- 이어진 모듈: service:context/center, schema:configuration, service:jdbi3, service:ontology

## service:resources/ai
AI 거버넌스 REST 리소스. AIApplication, LLMModel, McpServer, 프롬프트 템플릿, 프레임워크 리소스와 DashboardRollup, FrameworkCoverageComputer, PolicyEvaluator, 감사 팩 생성기를 담는다.
- 파일 39개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, schema:entity/ai, schema:type, schema:api/ai

## service:resources/context
Context Center 메모리 REST 와 접근 제어. ContextMemoryResource 가 메모리 목록과 CRUD 를 제공하고, 가시성, 쓰기 권한, 앵커 자산과 근거 Query 열람 권한에 따라 내용을 가린다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ContextMemoryDocumentAccess.java, ContextMemoryEvidenceAccess.java); 새 이름: referenceRedaction, redactSearchReferences, retainSearchReferenceIdentity, distinctSearchQueries, visibleSearchQueries, hidesSearchReference, searchReferenceId
- 이어진 모듈: schema:type, service:security, schema:entity/context, service:jdbi3

## service:resources/mcp
MCP 연동용 REST API. McpOAuthClientResource 가 OAuth 클라이언트 목록, 토큰 폐기, 삭제를 맡고 McpUsageResource 가 도구 호출 사용량을 요약, 이력, 도구별, 사용자별로 읽기 전용 조회한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, service:security, schema:api/mcp, schema:type
