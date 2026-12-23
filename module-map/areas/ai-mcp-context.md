# 영역: ai-mcp-context

AI agents and governance, the MCP server, context memory, prompts, LLM clients.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-mcp/src/main/java/org/openmetadata/mcp
MCP 서버 본체. McpServer 가 도구와 프롬프트를 등록하고 stateless 전송을 붙이며, McpUtils 가 도구 정의 JSON 을 읽고 OAuthWellKnownFilter 가 well-known 경로를 처리한다.
- 파일 4개
- 이어진 모듈: service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth
MCP OAuth 에 쓰는 데이터 모델. AccessToken, RefreshToken, AuthorizationCode, OAuthClientMetadata, OAuthMetadata 등 RFC 6749, 7591, 8414, 9728 형식을 담는다.
- 파일 12개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception
MCP OAuth 의 예외. AuthorizeException, RegistrationException, TokenException 이 오류 코드와 설명(getError, getErrorDescription)을 담는다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/prompts
MCP 프롬프트. DefaultPromptsContext 가 JSON 에서 프롬프트 정의를 읽어 callPrompt 로 실행하고, SearchPrompt 는 검색용 프롬프트를 만든다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, service:security, service:security/auth

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers
MCP OAuth 의 HTTP 핸들러. 인가 요청(AuthorizationHandler), 클라이언트 등록(RegistrationHandler), 토큰 폐기(RevocationHandler), Basic 로그인과 SSO 콜백 서블릿을 처리한다.
- 파일 5개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, service:security/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/html
MCP OAuth 로그인 화면용 HtmlTemplates. generateLoginForm 으로 로그인 폼 HTML 을 만들고 escapeHtml 로 값을 이스케이프한다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/jobs
만료된 MCP OAuth 토큰을 정리하는 Quartz 작업. OAuthTokenCleanupScheduler 가 주기를 예약하고 OAuthTokenCleanupJob.execute 가 삭제한다.
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/middleware
ClientAuthenticator. OAuth 클라이언트의 client_id 와 client_secret 을 확인해 클라이언트를 인증한다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/model
AuthorizationErrorResponse. RFC 6749 인가 오류 응답을 error, errorDescription, state 로 담고 toQueryParams 로 쿼리 문자열을 만든다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider
UserSSOOAuthProvider. 사용자 SSO 와 Basic 인증을 지원하는 MCP OAuth 제공자로, 클라이언트 등록, authorize, 대기 중 인가 요청 처리를 맡는다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository, openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth/exception, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository
MCP OAuth 저장소. 클라이언트(BCrypt 해시), 인가 코드, 액세스와 리프레시 토큰, 대기 중 인가 요청을 DB 에 저장하고 조회하며 만료분을 삭제한다.
- 파일 4개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, service:, service:jdbi3

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/util
MCP OAuth 보조 유틸. ClientCredentialsExtractor 가 요청에서 클라이언트 자격 증명을 꺼내고 UriUtils 가 리다이렉트 URI 와 엔드포인트 URL 을 만든다.
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, common/src/main/java/org/openmetadata/common/utils, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/provider, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/validators
IdTokenValidator. OIDC 제공자의 ID 토큰을 JWKS 서명으로 검증하고 디코드한다(validateAndDecode). CachingMultiUrlJwkProvider 가 키를 캐시한다.
- 파일 1개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/transport
MCP HTTP 전송 계층. HttpServletStatelessServerTransport 가 JSON-RPC 요청을 처리하고, OAuthHttpStatelessServerTransportProvider 가 OAuth 경로, CORS, 인증을 더하며 JsonRpcErrorBody 가 오류를 만든다.
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/auth, openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/handlers, openmetadata-mcp/src/main/java/org/openmetadata/mcp/server/auth/repository

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools
MCP 도구 구현 모음. SearchMetadataTool, GetEntityTool, GetLineageTool, PatchEntityTool, RootCauseAnalysisTool, 생성 도구, 컨텍스트 조회 도구와 DefaultToolContext 의 도구 호출 처리를 담는다.
- 파일 30개
- 이어진 모듈: service:security/policyevaluator, service:security, openmetadata-mcp/src/main/java/org/openmetadata/mcp/util, service:security/auth

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage
McpUsageRecorder. MCP 도구를 호출할 때마다 사용 기록을 한 줄씩 DB 에 남기며, 실패해도 호출에는 영향을 주지 않는다.
- 파일 1개
- 이어진 모듈: service:apps, schema:entity/applications, service:, service:apps/bundles/mcp

## openmetadata-mcp/src/main/java/org/openmetadata/mcp/util
MCP 도구 공용 유틸. McpParams 의 인자 변환, McpResponseTrim 과 ResponseBudget 의 응답 크기 제한, PageCursor 의 페이지 커서, VectorPagingContract 를 제공한다.
- 파일 5개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:search/vector/utils

## service:aicontext
(설명 없음)
- 파일 12개
- 이어진 모듈: schema:type, schema:entity/data, openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:

## service:clients/llm
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:search, schema:configuration

## service:context
(설명 없음)
- 파일 6개
- 이어진 모듈: schema:type, schema:entity/data, service:jdbi3, common/src/main/java/org/openmetadata/common/utils

## service:jdbi3
(설명 없음)
- 이 영역의 파일 14개 (폴더 전체 142개): AIApplicationRepository.java, AIAssetStatusSync.java, AIFrameworkControlRepository.java, AIGovernanceFrameworkRepository.java, AIGovernancePolicyRepository.java, AgentExecutionRepository.java, AuditReportRepository.java, ContextMemoryRepository.java, LLMModelRepository.java, LLMServiceRepository.java, McpExecutionRepository.java, McpServerRepository.java, McpServiceRepository.java, PromptTemplateRepository.java
- 이어진 모듈: service:resources/ai, schema:type, schema:entity/ai, service:

## service:llm
(설명 없음)
- 파일 11개
- 이어진 모듈: schema:configuration, service:, service:util, schema:security/credentials

## service:resources/ai
(설명 없음)
- 파일 32개
- 이어진 모듈: service:jdbi3, schema:entity/ai, schema:type, schema:api/ai

## service:resources/context
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:type, service:jdbi3, service:security, schema:entity/context

## service:resources/mcp
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps, schema:entity/applications, service:apps/bundles/mcp, service:jdbi3
