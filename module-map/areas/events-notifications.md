# 영역: events-notifications

Change events, event subscriptions, alerts, notification templates and channels, email.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:events
엔티티 변경 요청을 ChangeEvent 로 만들고 감사 로그를 남기는 이벤트 필터. EventFilter, ChangeEventHandler, AuditEventHandler, 감사 제외와 포함 필터가 있다.
- 파일 8개
- 이어진 모듈: service:, service:util, schema:type, common/src/main/java/org/openmetadata/common/utils

## service:events/errors
이벤트 발행 실패를 나타내는 EventPublisherException 과, 재시도할 수 있는 일시적 오류를 뜻하는 RetriableException.
- 파일 2개
- 이어진 모듈: service:apps/bundles/changeEvent, service:apps/bundles/changeEvent/email, service:apps/bundles/changeEvent/feed, service:apps/bundles/changeEvent/gchat

## service:events/lifecycle
엔티티 생성, 수정, 삭제 이벤트를 핸들러에 전달한다. EntityLifecycleEventDispatcher 가 분배하고 OrderedLaneExecutor 가 엔티티별 순서를 지키며 비동기로 실행한다.
- 파일 5개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EntityLifecycleEventDispatcher.java); 새 이름: replaceHandler, publishSorted, clearHandlers, executeHandlerAfterCommit
- 이어진 모듈: service:jdbi3, schema:type, service:events/lifecycle/handlers, service:search/vector

## service:events/lifecycle/handlers
엔티티 생명주기 핸들러. SearchIndexHandler 가 검색 문서를 갱신하고 DomainSyncHandler 가 도메인을 동기화하며 IncidentTcrsSyncHandler 가 인시던트 상태를 옮긴다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DomainSyncHandler.java); 새 이름: syncConversationDomains, hasDomainsChange, containsDomainsChange; 없어진 이름: findDomainsChange, findDomainsInChanges, hasDomainsRemoved
- 이어진 모듈: schema:type, service:jdbi3, service:, service:events/lifecycle

## service:events/scheduled
주기 실행 작업. EventSubscriptionScheduler 가 알림 구독 발행을 예약하고 DatabseAndSearchServiceStatusJob 이 DB 와 검색 서비스 상태를 점검한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EventSubscriptionScheduler.java); 새 이름: syncScheduledState, isSettled, applyScheduledState, shouldBeScheduled, versionOf, readCommitted, newPublisher, setDestinationStatuses, removeAlertJob
- 이어진 모듈: service:jdbi3, service:, service:util, schema:events

## service:events/scheduled/template
Data Insight 이메일 보고서 템플릿 모델. 전체 자산 수 변화를 담는 DataInsightTotalAssetTemplate 과 설명, 소유자 KPI 를 담는 DataInsightDescriptionAndOwnerTemplate.
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:util/email

## service:events/subscription
알림(구독) 규칙을 평가하는 서버 모듈. AlertUtil 이 조건식을 검증하고 shouldTriggerAlert 로 발송 여부를 정하며, AlertsRuleEvaluator 가 소스·소유자·FQN·이벤트 유형 조건을 판정한다. EventsSubscriptionRegistry 와 ResourceEventTypes 는 리소스별 알림 필터 설명자와 지원 이벤트 유형을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AlertUtil.java, AlertsRuleEvaluator.java, ResourceEventTypes.java); 새 이름: shouldTriggerAlertForConversation, isChangeEventAllowed, reportEvaluationError, alertingWatermark, isStalePipelineExecution, effectiveExecutionTime, maxTaskTime, supports, getConversationMentions, getConversation, feedSubject, isFeedEvent 외 8개; 없어진 이름: resolveParentTableFqn, getThreadEntity, getThreadMentions, threadSubject, threadSubjectMatchesType, threadSubjectMatchesFqn, threadSubjectMatchesId, threadSubjectMatchesOwner, threadSubjectMatchesDomain
- 이어진 모듈: schema:type, schema:events, schema:entity/feed, service:notifications/recipients/downstream/impl

## service:jdbi3
JDBI 기반 저장소 계층. EntityRepository 를 상속한 엔티티별 Repository 와 CollectionDAO 및 도메인별 DAO 가 DB 저장, 관계, 필드 채우기를 맡는다.
- 이 영역의 파일 5개 (폴더 전체 175개): ChangeEventRepository.java, ChangeSummarizer.java, EventSubscriptionDAOs.java, EventSubscriptionRepository.java, NotificationTemplateRepository.java
- 이어진 모듈: schema:type, service:util, schema:events, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources/events
이벤트와 알림 템플릿 REST API. EventResource 가 변경 이벤트를 조회하고 NotificationTemplateResource 가 템플릿의 목록·생성·수정과 미리보기 권한을 처리한다.
- 파일 3개
- 이어진 모듈: schema:api/events, schema:type, service:jdbi3, service:security

## service:resources/events/subscription
이벤트 구독(알림) REST API. EventSubscriptionResource 가 구독의 목록·생성·수정·버전 이력을 처리하고 EventSubscriptionMapper 가 소비자 클래스를 검증한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EventSubscriptionResource.java); 이름은 그대로
- 이어진 모듈: schema:events, schema:events/api, service:apps/bundles/changeEvent, service:events/subscription

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 이 영역의 파일 2개 (폴더 전체 90개): ChangeEventJsonUtils.java, WebsocketNotificationHandler.java
- 이어진 모듈: schema:type, service:jdbi3, schema:entity/feed, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util/branding
알림 메시지의 브랜딩 값을 제공하는 모듈. MessageBrandingResolver 가 ServiceLoader 로 MessageBrandingProvider 를 찾고 DefaultMessageBrandingProvider 가 제품 이름과 로고 URL 을 돌려준다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/changeEvent/generic, service:formatter/decorators

## service:util/email
이메일 발송 유틸리티. EmailUtil이 계정 상태, 인증, 비밀번호 재설정, 작업 할당, 변경 이벤트 메일을 보내고 DefaultTemplateProvider가 템플릿을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmailUtil.java); 없어진 이름: sendTaskAssignmentNotificationToUser
- 이어진 모듈: service:jdbi3, schema:email, service:formatter/decorators, service:security/auth

## service:util/resourcepath
SPI 방식 리소스 경로 해석. ResourcePathResolver의 getResourcePath가 ResourcePathProvider 구현체 중 우선순위가 높은 것으로 리소스 경로를 정한다.
- 파일 2개
- 이어진 모듈: service:util/resourcepath/providers, service:jdbi3, service:notifications/channels/email, service:seeding

## service:util/resourcepath/providers
이메일 봉투와 알림 템플릿의 기본 리소스 경로 제공자. DefaultEmailEnvelopeResourcePathProvider, DefaultNotificationTemplateResourcePathProvider가 getResourcePath를 구현한다.
- 파일 4개
- 이어진 모듈: service:util/resourcepath, service:jdbi3, service:notifications/channels/email, service:seeding
