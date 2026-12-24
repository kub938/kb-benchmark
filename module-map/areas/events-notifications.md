# 영역: events-notifications

Change events, event subscriptions, alerts, notification templates and channels, email.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:alerting
알림(Alert) 발송 처리. AlertPublisher 가 이벤트를 대상(destination)별로 보내고, AlertDiagnostics 가 진단 정보를, TemplatePreview·TestSends 가 템플릿 미리보기와 테스트 발송을 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AlertDiagnostics.java); 새 이름: isEnabled, setDestinationStatuses, withStatus, setStatuses; 없어진 이름: destinationsWithHealth
- 이어진 모듈: service:alerting/channel, service:events/consumer, schema:events, service:events/consumer/ledger

## service:alerting/audience
알림 수신자 결정. RecipientResolver 가 OwnerRecipientResolver, FollowerRecipientResolver, MentionRecipientResolver 등으로 사용자·팀을 찾고 LineageBasedDownstreamHandler 가 하위 이해관계자를 찾는다.
- 파일 25개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(ConversationLineageResolver.java, DataContractLineageResolver.java, DefaultLineageResolver.java, EntityLineageResolver.java, LineageBasedDownstreamHandler.java, OwnerRecipientResolver.java 외 3개); 새 이름: ofActivity, typeOf, resolvePeople, byId, addressOf; 없어진 이름: getEntityType, getEntityType, getEntityType, ofConversation, ofSubject, getEntityType, getEntityType
- 이어진 모듈: schema:type, openmetadata-spec/src/main/java/org/openmetadata/schema, service:, schema:events

## service:alerting/channel
알림 목적지 전송 채널. Channel 과 Transport 로 전송 방식을 나누고, DestinationSecrets 와 ConfigSecrets 가 웹훅 비밀값을 암호화하고 마스킹하며, DestinationValidation 이 설정을 검증한다.
- 파일 25개
- 이어진 모듈: schema:events, service:alerting/delivery, service:alerting/channel/webhook, service:alerting

## service:alerting/channel/builtin
OpenMetadata 가 기본 제공하는 알림 채널을 등록하는 BuiltInChannels. 목적지 유형 값별로 각 채널을 만들고 미리보기용 렌더러를 연결한다.
- 파일 1개
- 이어진 모듈: service:alerting/channel, service:alerting, service:alerting/channel/email, service:alerting/channel/feed

## service:alerting/channel/email
이메일 알림 채널. EmailChannel, EmailPublisher 가 사용자·팀에게 HTML 메일을 SmtpTransport 로 보내고 EmailHtmlRenderer, EmailConfigRules 가 본문과 수신자 설정을 검증한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmailPublisher.java); 새 이름: Dependencies, deliveryFailure, deliverEmail
- 이어진 모듈: schema:events, service:alerting/channel, service:alerting/content/render, service:alerting/audience

## service:alerting/channel/feed
서버 내부 활동 피드 알림 채널. FeedChannel 과 ActivityStreamPublisher 가 변경 이벤트를 activity_stream 테이블에 기록한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ActivityStreamPublisher.java); 이름은 그대로
- 이어진 모듈: service:alerting/channel, service:alerting/audience, schema:events, schema:type

## service:alerting/channel/gchat
Google Chat 알림 채널. GChatChannel, GChatPublisher 가 웹훅으로 카드를 보내고 GChatCardRenderer, GChatCardAssembler 가 마크다운을 카드 위젯으로 바꾼다.
- 파일 8개
- 이어진 모듈: service:alerting/content/render, service:alerting/channel/webhook, service:alerting/channel, service:alerting/audience

## service:alerting/channel/slack
Slack 알림 채널. SlackChannel, SlackEventPublisher 가 웹훅으로 Block Kit 메시지를 보내고 SlackBlockKitRenderer, SlackBlockAssembler 가 마크다운을 블록으로 변환한다.
- 파일 8개
- 이어진 모듈: service:alerting/content/render, service:alerting/channel/webhook, service:alerting/channel, service:alerting/audience

## service:alerting/channel/teams
Microsoft Teams 알림 채널. TeamsChannel, MSTeamsPublisher 가 웹훅으로 어댑티브 카드를 보내고 TeamsAdaptiveCardRenderer, TeamsCardAssembler 가 카드 본문을 만든다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TeamsAdaptiveCardRenderer.java); 이름은 그대로
- 이어진 모듈: service:alerting/content/render, service:alerting/channel/webhook, service:alerting/channel, service:alerting/audience

## service:alerting/channel/webhook
웹훅 알림 채널. WebhookChannel, GenericPublisher 가 변경 이벤트를 JSON 으로 HTTP 엔드포인트에 보내며 WebhookRequests 가 헤더·서명·OAuth2 토큰을, WebhookConfigRules 가 설정 검증을 맡는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(SecretWebhookConfigRules.java, WebhookAddresses.java, WebhookConfigRules.java, WebhookRequests.java); 새 이름: secretFields, ofProfile, withoutReceivers, literally; 없어진 이름: encryptSecrets, encryptedBearer, encryptedOAuth2, store, encrypted, decryptWebhookSecretKey
- 이어진 모듈: service:alerting/channel, schema:events, service:alerting/channel/gchat, service:alerting/channel/slack

## service:alerting/content
알림 메시지 내용 생성. EventContent 와 HandlebarsNotificationMessageEngine 이 이벤트에 맞는 템플릿을 마크다운으로 렌더링하고 TemplateLookup 이 템플릿을 읽어 온다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(HandlebarsNotificationMessageEngine.java); 새 이름: resolveSystemTemplate
- 이어진 모듈: service:alerting/content/render, schema:type, schema:entity/events, schema:events

## service:alerting/content/attachment
알림에 첨부되는 파일. AttachmentProvider 가 엔티티 유형별 파일을 만들고 AttachmentProviders 가 클래스패스의 제공자를 유형별로 모아 attachmentFor 로 찾아 준다.
- 파일 3개
- 이어진 모듈: service:alerting/content, schema:events, schema:type

## service:alerting/content/preview
알림 템플릿 미리보기용 가짜 이벤트. MockChangeEventFactory, MockChangeEventRegistry 가 EntityFixtureLoader 로 읽은 픽스처에 시나리오를 적용해 ChangeEvent 를 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EntityFixtureLoader.java, MockChangeEventRegistry.java); 이름은 그대로
- 이어진 모듈: schema:type, service:alerting, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:alerting/content/render
알림 내용을 채널별로 변환하는 렌더러. HtmlToMarkdownAdapter, MarkdownParser, HtmlSanitizer, TableCells 와 RenderLimits 로 채팅 메시지 크기를 제한한다.
- 파일 10개
- 이어진 모듈: service:alerting/channel/gchat, service:alerting/channel/slack, service:alerting/channel/teams, service:alerting/channel/email

## service:alerting/content/template
알림 템플릿 처리기. HandlebarsNotificationTemplateProcessor 가 템플릿을 process, validate 하고 HandlebarsProvider 가 커스텀 헬퍼가 등록된 Handlebars 인스턴스를 제공한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(HandlebarsNotificationTemplateProcessor.java, HandlebarsProvider.java); 없어진 이름: createInstance
- 이어진 모듈: service:alerting/content/template/handlebars/helpers, schema:api/events, service:alerting/content/template/sandbox, service:alerting

## service:alerting/content/template/handlebars
Handlebars 헬퍼의 공통 인터페이스 HandlebarsHelper. 알림 템플릿 헬퍼가 이 인터페이스로 이름과 등록 방식, 메타데이터를 정의한다.
- 파일 1개
- 이어진 모듈: service:alerting/content/template/handlebars/helpers, service:alerting/content/template, service:alerting/content/template/sandbox

## service:alerting/content/template/handlebars/helpers
알림 템플릿용 Handlebars 헬퍼 모음. 논리·비교(AndHelper, EqHelper), 문자열·배열 처리, BuildEntityUrlHelper, GroupEventChangesHelper, TextDiffHelper, RenderTableSampleHelper 등이 있다.
- 파일 24개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 23개 바뀜(AndHelper.java, BuildEntityUrlHelper.java, CamelCaseToTitleHelper.java, EndsWithHelper.java, EqHelper.java, FilterHelper.java 외 17개); 새 이름: buildDataContractFeedUrl, resolveContractAsset, loadContractAssetRef, ContractAsset
- 이어진 모듈: service:alerting/content/template, service:alerting/content/template/handlebars, schema:api, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:alerting/content/template/sandbox
알림 템플릿을 렌더링하는 Handlebars 샌드박스. TemplateSandbox 가 사용자 템플릿을 컴파일하고, TemplateConstructScanner 와 SandboxHelperRegistry 가 허용하지 않는 구문과 헬퍼를 막는다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TemplateConstructScanner.java, TemplateSandbox.java); 새 이름: unsupportedConstruct, skipOne, compileSupported
- 이어진 모듈: service:alerting/content/template, service:alerting/content, service:alerting/content/template/handlebars, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:alerting/definition
알림 정의와 조건 구성. AlertCatalog 가 감시 대상·필터·트리거를 읽고 AlertConditions, AlertDefinition 이 사용자 선택을 저장 규칙으로 만들며 SeveralSources 가 다중 소스를 합친다.
- 파일 11개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 8개 바뀜(AlertCatalog.java, AlertConditions.java, AlertDefinition.java, AlertDefinitionPolicy.java, EventsSubscriptionRegistry.java, SeveralSources.java 외 2개); 새 이름: entityHolds, definition, labelledForAll
- 이어진 모듈: schema:events, common/src/main/java/org/openmetadata/common/utils, schema:events/api, service:resources/events/subscription

## service:alerting/delivery
알림 한 번의 채널 전송 처리. TickChannels, ChannelDispatch 가 이벤트를 채널로 보내고 TargetResolver 가 목적지를 대상으로 바꾸며 TickHealth 가 목적지별 건강 상태를 집계한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ChannelDispatch.java); 이름은 그대로
- 이어진 모듈: service:alerting/channel, schema:events, service:alerting/audience, service:events/consumer

## service:alerting/matching
알림 규칙 일치 판정. AlertMatching 이 이벤트가 알림 소스·조건·워터마크에 맞는지 정하고 AlertsRuleEvaluator 가 소유자, FQN, 이벤트 유형, 테스트 결과를 SpEL 로 비교한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:alerting/audience, schema:entity/feed, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:events
변경 이벤트와 감사 로그 처리. ChangeEventHandler 가 쓰기 결과를 ChangeEvent 로 저장하고, ChangeEventMasking 이 민감 값을 가리며, AuditEventHandler 가 감사를 기록한다.
- 파일 10개
- 이어진 모듈: service:jdbi3, service:, service:util, schema:type

## service:events/consumer
알림 소비자 실행 틀. AbstractEventConsumer 가 한 틱마다 이벤트를 읽고 커밋하며 ConsumerJob, ConsumerLoader, Consumers 가 소비자를 찾고 AlertTick, TickStopSignal 이 틱 시간을 제어한다.
- 파일 16개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AbstractEventConsumer.java, AlertingSettings.java); 새 이름: forgetUnfinishedBatch
- 이어진 모듈: service:events/consumer/schedule, service:alerting, service:events/consumer/ledger, service:alerting/delivery

## service:events/consumer/ledger
알림 처리 이력 원장. AlertLedger, AlertProgress, AlertRecord, DestinationOutcome, HealthStreak 로 알림이 읽은 위치와 대상별 전송 결과, 대기 건수를 기록한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(AlertProgress.java, AlertRecord.java); 새 이름: readerOf, countedFromRows, ReadsNothing, healthOf, destinationsOf, isScheduled
- 이어진 모듈: schema:events, service:events/consumer, service:alerting, service:jdbi3

## service:events/consumer/schedule
알림 작업 스케줄링. AlertJobs 가 Quartz 알림 작업을 만들고 지우며 EventSubscriptionScheduler 가 스케줄러를 초기화하고 AlertReconciler 가 어긋난 작업을 복구한다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EventSubscriptionScheduler.java); 이름은 그대로
- 이어진 모듈: service:events/consumer, service:util, schema:events, service:

## service:events/lifecycle
엔티티 생명주기 이벤트 디스패처. EntityLifecycleEventDispatcher 가 생성, 수정, 삭제 이벤트를 핸들러에 전달하고, OrderedLaneExecutor 가 엔티티별 순서를 지키며 비동기로 실행한다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(EntityLifecycleEventDispatcher.java, OrderedLaneBatchTask.java, OrderedLaneExecutor.java); 새 이름: runPart, shed, tellShed, shed
- 이어진 모듈: service:jdbi3, schema:type, service:search/vector, service:events/lifecycle/handlers

## service:events/lifecycle/handlers
엔티티 생명주기 핸들러. SearchIndexHandler 가 검색 문서를 갱신하고 DomainSyncHandler 가 도메인을 동기화하며 IncidentTcrsSyncHandler 가 인시던트 상태를 옮긴다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(DomainSyncHandler.java, IncidentTcrsSyncHandler.java, SearchIndexHandler.java); 새 이름: syncConversationDomains, hasDomainsChange, containsDomainsChange, firstAssignee; 없어진 이름: findDomainsChange, findDomainsInChanges, hasDomainsRemoved
- 이어진 모듈: schema:type, service:jdbi3, service:, service:events/lifecycle

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, Metric, ContextMemory 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡는다.
- 이 영역의 파일 5개 (폴더 전체 224개): ChangeEventRepository.java, ChangeSummarizer.java, EventSubscriptionDAOs.java, EventSubscriptionRepository.java, NotificationTemplateRepository.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:

## service:resources/events
이벤트와 알림 템플릿 REST API. EventResource 가 변경 이벤트를 조회하고 NotificationTemplateResource 가 템플릿의 목록·생성·수정과 미리보기 권한을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(EventResource.java, NotificationTemplateResource.java); 이름은 그대로
- 이어진 모듈: schema:api/events, schema:type, service:jdbi3, service:security

## service:resources/events/subscription
알림 구독(EventSubscription) REST 리소스. EventSubscriptionResource 가 알림 조회, 생성, 수정과 테스트 전송을 맡고 DestinationTestSecrets 가 테스트 목적지의 비밀값을 처리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EventSubscriptionResource.java); 새 이름: eventView, shownEvent, shownChangeEvents, shownFailures, shownDiagnostics
- 이어진 모듈: schema:events, schema:events/api, service:alerting/channel, service:jdbi3

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 이 영역의 파일 2개 (폴더 전체 104개): ChangeEventJsonUtils.java, WebsocketNotificationHandler.java
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: schema:type, service:jdbi3, schema:entity/feed, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util/branding
알림 메시지의 브랜딩 값을 제공하는 모듈. MessageBrandingResolver 가 ServiceLoader 로 MessageBrandingProvider 를 찾고 DefaultMessageBrandingProvider 가 제품 이름과 로고 URL 을 돌려준다.
- 파일 3개
- 이어진 모듈: service:alerting/channel, service:alerting/channel/webhook

## service:util/email
이메일 발송. EmailUtil 이 계정 상태, 비밀번호 재설정, 초대, 알림 메일을 만들고 DefaultEmailSender 가 SMTP 로 보내며 DefaultTemplateProvider 가 템플릿을 읽고 MailQueues 가 종류별 큐를 둔다.
- 파일 7개
- 이어진 모듈: service:alerting/channel/email, schema:email, service:jdbi3, service:security/auth

## service:util/resourcepath
SPI 방식 리소스 경로 해석. ResourcePathResolver의 getResourcePath가 ResourcePathProvider 구현체 중 우선순위가 높은 것으로 리소스 경로를 정한다.
- 파일 2개
- 이어진 모듈: service:util/resourcepath/providers, service:alerting/channel/email, service:jdbi3, service:seeding

## service:util/resourcepath/providers
이메일 봉투와 알림 템플릿의 기본 리소스 경로 제공자. DefaultEmailEnvelopeResourcePathProvider, DefaultNotificationTemplateResourcePathProvider가 getResourcePath를 구현한다.
- 파일 4개
- 이어진 모듈: service:util/resourcepath, service:alerting/channel/email, service:jdbi3, service:seeding
