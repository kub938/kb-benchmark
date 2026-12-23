# 영역: openmetadata-service



경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:drive
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/data, service:attachments, service:jdbi3, service:exception

## service:formatter/decorators
(설명 없음)
- 파일 7개
- 이어진 모듈: schema:type, service:formatter/field, service:util, service:formatter/entity

## service:formatter/entity
(설명 없음)
- 파일 6개
- 이어진 모듈: schema:type, service:formatter/decorators, service:formatter/factory, service:formatter/util

## service:formatter/factory
(설명 없음)
- 파일 1개
- 이어진 모듈: service:formatter/field, service:formatter/entity, service:, service:formatter/decorators

## service:formatter/field
(설명 없음)
- 파일 10개
- 이어진 모듈: schema:entity/feed, schema:type, service:formatter/decorators, service:formatter/factory

## service:formatter/util
(설명 없음)
- 파일 2개
- 이어진 모듈: service:formatter/entity, schema:type, service:jdbi3, service:util

## service:jdbi3
(설명 없음)
- 이 영역의 파일 3개 (폴더 전체 142개): IntakeFormRepository.java, ReportRepository.java, SessionRepository.java
- 이어진 모듈: service:util, service:, service:security/session, schema:type

## service:notifications
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, service:notifications/channels, service:jdbi3, schema:entity/events

## service:notifications/channels
(설명 없음)
- 파일 7개
- 이어진 모듈: service:notifications/channels/gchat, service:notifications/channels/email, service:notifications/channels/slack, service:notifications/channels/teams

## service:notifications/channels/email
(설명 없음)
- 파일 2개
- 이어진 모듈: service:notifications/channels, common/src/main/java/org/openmetadata/common/utils, service:apps/bundles/changeEvent/email, service:jdbi3

## service:notifications/channels/gchat
(설명 없음)
- 파일 4개
- 이어진 모듈: service:notifications/channels, service:apps/bundles/changeEvent/gchat, service:notifications

## service:notifications/channels/slack
(설명 없음)
- 파일 4개
- 이어진 모듈: service:notifications/channels, service:apps/bundles/changeEvent/slack, service:notifications

## service:notifications/channels/teams
(설명 없음)
- 파일 4개
- 이어진 모듈: service:notifications/channels, service:apps/bundles/changeEvent/msteams, service:notifications

## service:notifications/recipients
(설명 없음)
- 파일 1개
- 이어진 모듈: service:notifications/recipients/strategy/impl, service:notifications/recipients/downstream/impl, service:apps/bundles/changeEvent, schema:events

## service:notifications/recipients/context
(설명 없음)
- 파일 3개
- 이어진 모듈: service:notifications/recipients/strategy/impl, schema:entity/teams, service:apps/bundles/changeEvent, service:util

## service:notifications/recipients/downstream
(설명 없음)
- 파일 2개
- 이어진 모듈: service:notifications/recipients/downstream/impl, schema:type, service:notifications/recipients, service:notifications/recipients/context

## service:notifications/recipients/downstream/impl
(설명 없음)
- 파일 6개
- 이어진 모듈: schema:type, service:notifications/recipients/downstream, service:notifications/recipients, service:

## service:notifications/recipients/strategy
(설명 없음)
- 파일 1개
- 이어진 모듈: service:notifications/recipients/strategy/impl, service:notifications/recipients, service:notifications/recipients/context, service:notifications/recipients/downstream/impl

## service:notifications/recipients/strategy/impl
(설명 없음)
- 파일 8개
- 이어진 모듈: schema:type, service:notifications/recipients/context, openmetadata-spec/src/main/java/org/openmetadata/schema, service:notifications/recipients

## service:notifications/template
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:api/events, service:jdbi3, service:notifications, service:notifications/channels/email

## service:notifications/template/handlebars
(설명 없음)
- 파일 3개
- 이어진 모듈: service:notifications/template/handlebars/helpers, schema:api/events, service:jdbi3, service:notifications

## service:notifications/template/handlebars/helpers
(설명 없음)
- 파일 24개
- 이어진 모듈: service:notifications/template/handlebars, schema:api, service:, schema:type

## service:notifications/template/testing
(설명 없음)
- 파일 3개
- 이어진 모듈: schema:type, service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:resources
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 5개): ChangeSummaryResource.java
- 이어진 모듈: service:security/policyevaluator, schema:type, service:, service:jdbi3

## service:resources/reports
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, service:resources, schema:type, common/src/main/java/org/openmetadata/common/utils
