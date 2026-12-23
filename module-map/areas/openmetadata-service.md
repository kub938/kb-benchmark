# 영역: openmetadata-service

서버의 엔티티 Repository 와 REST 리소스, 알림 메시지 포매터, 수신자 결정, 템플릿 처리를 담은 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:formatter/decorators
알림 메시지를 대상별 형식으로 바꾸는 MessageDecorator 구현체. Slack, MS Teams, Google Chat, 이메일, 피드용 메시지를 만든다.
- 파일 7개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MessageDecorator.java); 없어진 이름: buildThreadUrl, getThreadAssetsUrl
- 이어진 모듈: schema:type, service:formatter/field, service:formatter/entity, service:util

## service:formatter/entity
엔티티 유형별 변경 메시지 포매터. Ingestion pipeline, Pipeline, KPI, Query 의 변경과 결과를 사람이 읽을 문구로 바꾸는 format 이 있다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(DefaultEntityFormatter.java, EntityFormatter.java, IngestionPipelineFormatter.java, KpiFormatter.java, PipelineFormatter.java, QueryFormatter.java); 이름은 그대로
- 이어진 모듈: service:formatter/util, schema:type, service:formatter/decorators, service:formatter/factory

## service:formatter/factory
ParserFactory 가 엔티티 유형에 맞는 EntityFormatter 와 필드 포매터를 골라 돌려준다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ParserFactory.java); 이름은 그대로
- 이어진 모듈: service:formatter/field, service:formatter/entity, service:formatter/util, service:

## service:formatter/field
변경된 필드별 메시지 포매터. 설명, 소유자, 태그, 도메인, 팔로워, 커스텀 속성, 자산, 테스트 결과 변경을 추가, 수정, 삭제 문구로 바꾼다.
- 파일 10개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 9개 바뀜(AssetsFieldFormatter.java, CustomPropertiesFormatter.java, DefaultFieldFormatter.java, DescriptionFormatter.java, DomainFormatter.java, FollowersFormatter.java 외 3개); 이름은 그대로
- 이어진 모듈: schema:entity/feed, schema:type, service:formatter/decorators, service:formatter/util

## service:formatter/util
엔티티 변경 알림 메시지 서식. FormatterUtil 이 ChangeEvent 를 만들고 ActivityMessageFormatter, FormattedMessage 가 피드와 알림용 문구로 바꾼다.
- 파일 4개
- 이어진 모듈: service:formatter/entity, service:formatter/field, schema:type, service:formatter/decorators

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 3개 (폴더 전체 175개): IntakeFormRepository.java, ReportRepository.java, SessionRepository.java
- 이어진 모듈: service:util, service:, service:security/session, schema:type

## service:notifications
알림 메시지 생성의 진입점. HandlebarsNotificationMessageEngine 이 ChangeEvent 로 컨텍스트를 만들고 템플릿을 찾아 채널별 렌더러로 메시지를 만든다.
- 파일 2개
- 이어진 모듈: schema:type, service:jdbi3, service:notifications/channels, schema:entity/events

## service:notifications/channels
알림 채널 렌더러의 공통 기반. ChannelRenderer, BaseMarkdownChannelRenderer 가 HTML 을 마크다운으로 바꾸는 HtmlToMarkdownAdapter, HtmlSanitizer, MarkdownParser 와 함께 메시지를 만든다.
- 파일 7개
- 이어진 모듈: service:notifications/channels/gchat, service:notifications/channels/email, service:notifications/channels/slack, service:notifications/channels/teams

## service:notifications/channels/email
이메일 알림 렌더러. EmailHtmlRenderer 가 템플릿 결과에 이메일 봉투(envelope) HTML 을 입혀 EmailMessage 로 만든다.
- 파일 2개
- 이어진 모듈: service:notifications/channels, common/src/main/java/org/openmetadata/common/utils, service:apps/bundles/changeEvent/email, service:jdbi3

## service:notifications/channels/gchat
Google Chat 알림 렌더러. GChatCardRenderer 가 마크다운을 GChatCardAssembler 로 GChatMessageV2 카드(섹션, 위젯)로 바꾸고 표와 목록을 변환한다.
- 파일 4개
- 이어진 모듈: service:notifications/channels, service:apps/bundles/changeEvent/gchat, service:notifications

## service:notifications/channels/slack
Slack 알림 렌더러. SlackBlockKitRenderer 가 SlackBlockAssembler 로 Block Kit 블록을 만들고, 표는 SlackTableAttachment 로 보내며 SlackMarkdownFormatter 가 mrkdwn 을 이스케이프한다.
- 파일 4개
- 이어진 모듈: service:notifications/channels, service:apps/bundles/changeEvent/slack, service:notifications

## service:notifications/channels/teams
Microsoft Teams 알림 렌더러. TeamsAdaptiveCardRenderer 가 TeamsCardAssembler 로 Adaptive Card 를 만들고 TeamsMarkdownLinks 가 링크 URL 을 검사한다.
- 파일 4개
- 이어진 모듈: service:notifications/channels, service:apps/bundles/changeEvent/msteams, service:notifications

## service:notifications/recipients
알림 수신자 결정의 진입점. RecipientResolver 가 구독 대상 유형에 따라 전략을 골라 이벤트의 수신자를 이메일과 웹훅 수신자로 풀어낸다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(RecipientResolver.java); 이름은 그대로
- 이어진 모듈: service:notifications/recipients/strategy/impl, service:notifications/recipients/downstream/impl, service:apps/bundles/changeEvent, schema:events

## service:notifications/recipients/context
알림 수신자를 나타내는 모델. Recipient 를 EmailRecipient 와 WebhookRecipient 가 구체화하고 fromUser, fromTeam 으로 사용자와 팀에서 만든다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WebhookRecipient.java); 없어진 이름: prepareWebhookHeaders
- 이어진 모듈: service:notifications/recipients/strategy/impl, schema:entity/teams, service:util, service:apps/bundles/changeEvent

## service:notifications/recipients/downstream
리니지 기반 하위(downstream) 수신자 결정의 인터페이스. DownstreamHandler 와 엔티티를 리니지 가능한 부모로 바꾸는 EntityLineageResolver 가 있다.
- 파일 2개
- 이어진 모듈: service:notifications/recipients/downstream/impl, schema:type, service:notifications/recipients, service:notifications/recipients/context

## service:notifications/recipients/downstream/impl
알림 수신자의 리니지 기반 하위 탐색. LineageBasedDownstreamHandler 가 엔티티 유형별 리졸버(테스트 케이스, 데이터 계약, 대화)로 하위 수신자를 찾는다.
- 파일 6개
- 이어진 모듈: schema:type, service:notifications/recipients/downstream, service:notifications/recipients, service:

## service:notifications/recipients/strategy
수신자 결정 전략의 인터페이스. RecipientResolutionStrategy 가 대상 범주별로 수신자를 풀어내는 resolve 규약을 정한다.
- 파일 1개
- 이어진 모듈: service:notifications/recipients/strategy/impl, service:notifications/recipients, service:notifications/recipients/context, service:notifications/recipients/downstream/impl

## service:notifications/recipients/strategy/impl
수신자 범주별 결정 구현. 관리자, 담당자(Assignee), 외부, 팔로워, 멘션, 소유자, 팀, 사용자 Resolver 가 각자 수신자를 찾는다. 소유자는 상속 소유권도 처리한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(AssigneeRecipientResolver.java, ExternalRecipientResolver.java, FollowerRecipientResolver.java, MentionRecipientResolver.java, OwnerRecipientResolver.java); 새 이름: resolveEmailRecipients, resolveWebhookRecipients, configuredEndpoint, webhookForReceiver, copyOf, resolveConversationMentions; 없어진 이름: resolveAssigneesFromThread, resolveMentions
- 이어진 모듈: schema:type, service:notifications/recipients/context, openmetadata-spec/src/main/java/org/openmetadata/schema, service:notifications/recipients

## service:notifications/template
알림 템플릿 엔진을 추상화한 NotificationTemplateProcessor 인터페이스. 템플릿 처리와 검증 규약을 정한다.
- 파일 1개
- 이어진 모듈: schema:api/events, service:jdbi3, service:notifications, service:notifications/channels/email

## service:notifications/template/handlebars
Handlebars 알림 템플릿 처리기. HandlebarsNotificationTemplateProcessor 가 템플릿을 처리하고 검증하며, HandlebarsProvider 가 모든 사용자 정의 헬퍼를 등록한 인스턴스를 제공한다.
- 파일 3개
- 이어진 모듈: service:notifications/template/handlebars/helpers, schema:api/events, service:jdbi3, service:notifications

## service:notifications/template/handlebars/helpers
알림 템플릿용 Handlebars 헬퍼 모음. eq, and, 날짜 형식, 엔티티 URL 생성 BuildEntityUrlHelper, 변경 그룹화 GroupEventChangesHelper, 텍스트 비교 TextDiffHelper, 멘션 처리 등이 있다.
- 파일 24개
- 이어진 모듈: service:notifications/template/handlebars, schema:api, service:, schema:type

## service:notifications/template/testing
알림 템플릿 테스트용 모의 데이터. EntityFixtureLoader 가 엔티티 픽스처를 읽고 MockChangeEventFactory 와 MockChangeEventRegistry 가 시나리오별 ChangeEvent 를 만든다.
- 파일 3개
- 이어진 모듈: schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources
REST 리소스의 공통 기반. CollectionRegistry 가 리소스를 등록하고, EntityResource 가 목록·조회·버전 처리를 맡으며 ChangeSummaryResource 가 변경 요약을 조회한다.
- 이 영역의 파일 1개 (폴더 전체 5개): ChangeSummaryResource.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(CollectionRegistry.java, EntityResource.java); 새 이름: addCollectionDescriptor, addFollowerInternal, deleteFollowerInternal, authorizeFollowerMutation, addPermissions, isPermissionsRequested, CursorPage, listCursorPaged, authorizeBulkAssetsPermission
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3

## service:resources/reports
ReportResource 가 Report 엔티티 REST API 를 제공한다. 보고서의 목록·조회·생성·수정과 투표(updateVote), 보고서에 항목 추가를 처리한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:resources, schema:type, common/src/main/java/org/openmetadata/common/utils
