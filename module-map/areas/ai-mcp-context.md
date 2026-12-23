# 영역: ai-mcp-context

AI agents and governance, the MCP server, context memory, prompts, LLM clients.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-mcp/src/main/java/org/openmetadata/mcp
MCP 서버의 진입점 McpServer. 도구와 프롬프트를 등록하고 stateless 전송을 붙이며, OAuthWellKnownFilter 와 McpUtils 가 well-known 경로와 정의 JSON 로딩을 처리한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AuthEnrichedMcpContextExtractor.java, McpServer.java); 새 이름: rdfEnabled
- 이어진 모듈: service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, service:security/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth
MCP OAuth 의 데이터 모델. AccessToken, RefreshToken, AuthorizationCode, OAuthClientMetadata, OAuthMetadata(RFC 8414), ProtectedResourceMetadata(RFC 9728) 등을 정의한다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AccessToken.java, AuthorizationCode.java, OAuthAuthorizationServerProvider.java); 없어진 이름: getAudience, setAudience, isRedirectUriProvidedExplicitly, setRedirectUriProvidedExplicitly
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception
MCP OAuth 흐름의 예외. AuthorizeException, RegistrationException, TokenException 이 오류 코드와 설명을 담는다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts
MCP 프롬프트 정의. DefaultPromptsContext 가 JSON 에서 프롬프트를 읽어 callPrompt 로 실행하고 SearchPrompt 가 검색 프롬프트를 처리한다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, service:security, service:security/auth

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers
MCP OAuth 핸들러와 서블릿. AuthorizationHandler, RegistrationHandler(RFC 7591), RevocationHandler, BasicAuthLoginServlet, SSO 콜백을 받는 McpCallbackServlet 을 둔다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(BasicAuthLoginServlet.java, McpCallbackServlet.java); 이름은 그대로
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, service:security/auth

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/html
MCP 로그인 화면 HTML 을 만드는 HtmlTemplates. generateLoginForm 과 escapeHtml 을 제공한다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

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
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider
UserSSOOAuthProvider. MCP OAuth 에서 SSO 와 Basic Auth 로 사용자를 인증하고 클라이언트 등록, authorize, 인가 코드와 토큰 발급을 처리한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(UserSSOOAuthProvider.java); 새 이름: handleSSOErrorCallback, canonicalizeIdpErrorCode, serveErrorPage; 없어진 이름: loadRefreshToken, loadAccessToken
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository
MCP OAuth 상태를 DB 에 저장하는 저장소. 클라이언트 등록(BCrypt), 인가 코드, 액세스와 리프레시 토큰, 대기 중인 인가 요청을 다룬다.
- 파일 4개
- 이어진 모듈: service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util
OAuth 요청에서 클라이언트 자격 증명을 꺼내는 ClientCredentialsExtractor(RFC 6749)와 리다이렉트 URI 와 엔드포인트 URL 을 만드는 UriUtils.
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, common/src/main/java/org/openmetadata/common/utils, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators
OIDC ID 토큰을 JWKS 서명으로 검증하는 IdTokenValidator. validateAndDecode 가 토큰을 해독하고 JWK 제공자는 결과를 캐시한다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport
MCP HTTP 전송 계층. HttpServletStatelessServerTransport 가 JSON-RPC 요청을 받고, OAuthHttpStatelessServerTransportProvider 가 OAuth 경로, CORS, 인증을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(HttpServletStatelessServerTransport.java, OAuthHttpStatelessServerTransportProvider.java); 새 이름: unknownMethodError, writeResponse
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools
MCP 서버가 노출하는 도구 모음. SearchMetadataTool, GetEntityTool, CreateEntityTool, PatchEntityTool, GetLineageTool, SparqlQueryTool 등 엔티티 검색·조회·생성·수정과 지식 그래프 도구를 구현한다.
- 파일 35개
- 이어진 모듈: service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/util, schema:type, service:security/policyevaluator

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage
MCP 도구 호출을 한 건씩 DB 에 기록하는 McpUsageRecorder. record 가 실패해도 도구 실행에는 영향을 주지 않는다.
- 파일 1개
- 이어진 모듈: service:apps, schema:entity/applications, openmetadata-mcp/src/main/java/org/openmetadata/mcp, service:

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/util
MCP 도구 공용 유틸. McpParams 인자 변환, McpResponseTrim 과 ResponseBudget 응답 크기 제한, PageCursor 커서 인코딩, VectorPagingContract 벡터 검색 페이징.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(McpParams.java, McpResponseTrim.java); 새 이름: getString, getStringList, slimRef, inheritedSuffix, unquoteSegment, slimRefs, slimTag, slimCertification, expirySuffix, expiryOf, summarizeFailure, firstLine 외 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:search/vector/utils

## service:aicontext
AI 컨텍스트 플랫폼. AIContextBuilder 와 AIContextFinder 가 자산 컨텍스트를 조립하고 검색하며, Persona 컨텍스트를 빌드·캐시하고 마크다운으로 렌더링한다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AIContextBuilder.java, AIContextMarkdown.java, PersonaContextAccess.java, PersonaContextBuilder.java, PersonaContextMarkdown.java); 새 이름: upstreamDataQuality, stampStaleness, isFailing, isActivePill, resolveSampleData, boundedSampleData, appendCoverageVerdict, appendSampleData, appendSampleRow, sampleCell, staleCue, isAdminOrBot 외 9개
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## service:clients/llm
openmetadata.yaml 에서 읽은 LLM 설정을 보관하는 LlmConfigHolder. 다른 기능이 get 과 isEnabled 로 LLM 사용 여부와 설정을 확인한다.
- 파일 1개
- 이어진 모듈: service:, service:context/center, service:jdbi3, service:search

## service:context/center
Context Center 의 파일·페이지 처리. 텍스트를 추출하고 LLM 으로 지식 필(ContextMemory)을 만들며 ContextMemoryReconciler 가 중복과 변경을 정리한다.
- 파일 16개
- 이어진 모듈: service:jdbi3, schema:entity/context, schema:entity/data, service:

## service:context/entity
AI 채팅 프롬프트에 붙일 컨텍스트 엔티티 처리. ContextEntityPromptService 가 파일과 페이지 본문에서 관련 부분을 골라 토큰 한도에 맞춰 조립한다.
- 파일 6개
- 이어진 모듈: schema:type, service:jdbi3, schema:entity/data, common/src/main/java/org/openmetadata/common/utils

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 15개 (폴더 전체 175개): AIApplicationRepository.java, AIAssetStatusSync.java, AIFrameworkControlRepository.java, AIGovernanceFrameworkRepository.java, AIGovernancePolicyRepository.java, AgentExecutionRepository.java, AiGovernanceDAOs.java, AuditReportRepository.java, ContextMemoryRepository.java, LLMModelRepository.java, LLMServiceRepository.java, McpExecutionRepository.java, McpServerRepository.java, McpServiceRepository.java, PromptTemplateRepository.java
- 이어진 모듈: service:resources/ai, schema:type, schema:entity/ai, service:

## service:llm
Anthropic, OpenAI, Bedrock, Google Gemini 에 대한 LLM 채팅 완성 클라이언트. LLMCompletionClient 의 동시 호출 제한과 LLMClientHolder 의 공유 인스턴스, 설정별 LLMCompletionClientFactory 를 포함한다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LLMClientHolder.java); 새 이름: isMemoryExtractionEnabled
- 이어진 모듈: schema:configuration, service:context/center, service:, service:jdbi3

## service:resources/ai
AI 거버넌스 REST API. AIApplication·LLMModel·McpServer·PromptTemplate 리소스와 프레임워크 커버리지, 정책 평가(PolicyEvaluator), 감사 팩 생성(AuditPackGenerator)을 맡는다.
- 파일 32개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(AIApplicationResource.java, AIGovernancePolicyResource.java, FrameworkSeedLoader.java, LLMModelResource.java, McpServerResource.java, PromptTemplateResource.java); 새 이름: createOrReuse
- 이어진 모듈: service:jdbi3, schema:entity/ai, schema:type, schema:api/ai

## service:resources/context
컨텍스트 메모리 REST API. ContextMemoryResource 가 메모리 목록과 검색 기반 조회를 처리하고, ContextMemoryVisibility 가 소유자·공유 대상 기준으로 공개 범위를 검사한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(ContextMemoryMapper.java, ContextMemoryResource.java, ContextMemoryVisibility.java); 새 이름: hasVisibilityRules, guardFields, splitFields, callerName, isAdmin
- 이어진 모듈: schema:type, service:jdbi3, service:security, schema:entity/context

## service:resources/mcp
McpUsageResource 가 MCP 도구 호출 사용량을 읽기 전용으로 제공한다. 요약, 일별 이력, 도구별·사용자별 집계와 내 사용량을 조회한다.
- 파일 1개
- 이어진 모듈: service:apps, schema:entity/applications, service:apps/bundles/mcp, service:jdbi3
