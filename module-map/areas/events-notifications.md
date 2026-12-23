# 영역: events-notifications

Change events, event subscriptions, alerts, notification templates and channels, email.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:events
(설명 없음)
- 파일 8개
- 이어진 모듈: service:, service:util, schema:type, common/src/main/java/org/openmetadata/common/utils

## service:events/errors
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/changeEvent, service:apps/bundles/changeEvent/email, service:apps/bundles/changeEvent/feed, service:apps/bundles/changeEvent/gchat

## service:events/lifecycle
(설명 없음)
- 파일 5개
- 이어진 모듈: service:jdbi3, schema:type, service:events/lifecycle/handlers, service:search/vector

## service:events/lifecycle/handlers
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:type, service:jdbi3, service:, service:events/lifecycle

## service:events/scheduled
(설명 없음)
- 파일 4개
- 이어진 모듈: service:, service:jdbi3, schema:events, schema:events/api

## service:events/scheduled/template
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:util/email

## service:events/subscription
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:events, schema:type, service:notifications/recipients/downstream/impl, service:notifications/recipients/strategy/impl

## service:jdbi3
(설명 없음)
- 이 영역의 파일 4개 (폴더 전체 142개): ChangeEventRepository.java, ChangeSummarizer.java, EventSubscriptionRepository.java, NotificationTemplateRepository.java
- 이어진 모듈: schema:type, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:api/events

## service:resources/events
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:api/events, schema:type, service:jdbi3, service:security

## service:resources/events/subscription
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:events, schema:events/api, service:apps/bundles/changeEvent, service:jdbi3

## service:util
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 85개): WebsocketNotificationHandler.java
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/teams, service:

## service:util/branding
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/changeEvent/generic, service:formatter/decorators

## service:util/email
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, schema:email, service:formatter/decorators, service:security/auth

## service:util/resourcepath
(설명 없음)
- 파일 2개
- 이어진 모듈: service:util/resourcepath/providers, service:jdbi3, service:notifications/channels/email, service:seeding

## service:util/resourcepath/providers
(설명 없음)
- 파일 4개
- 이어진 모듈: service:util/resourcepath, service:jdbi3, service:notifications/channels/email, service:seeding
