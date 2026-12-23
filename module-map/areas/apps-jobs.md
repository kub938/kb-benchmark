# 영역: apps-jobs

Applications, the app scheduler and marketplace, background jobs.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:apps
(설명 없음)
- 파일 8개
- 이어진 모듈: service:jdbi3, service:, schema:entity/applications, service:apps/scheduler

## service:apps/bundles/autoPilot
(설명 없음)
- 파일 1개
- 이어진 모듈: service:governance/workflows, service:jdbi3, service:exception, schema:type

## service:apps/bundles/cache
(설명 없음)
- 파일 1개
- 이어진 모듈: service:cache, service:jdbi3, service:apps/scheduler, schema:entity/applications

## service:apps/bundles/changeEvent
(설명 없음)
- 파일 6개
- 이어진 모듈: schema:events, service:events/errors, service:resources/events/subscription, service:util

## service:apps/bundles/changeEvent/email
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:events, service:apps/bundles/changeEvent, service:notifications/recipients/context, service:util/email

## service:apps/bundles/changeEvent/feed
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/changeEvent, schema:type, service:, service:events/errors

## service:apps/bundles/changeEvent/gchat
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/changeEvent, service:formatter/decorators, service:notifications/recipients/context, service:

## service:apps/bundles/changeEvent/generic
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/changeEvent, service:notifications/recipients/context, service:util, service:events/errors

## service:apps/bundles/changeEvent/msteams
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/changeEvent, service:formatter/decorators, service:notifications/channels, service:notifications/channels/teams

## service:apps/bundles/changeEvent/slack
(설명 없음)
- 파일 4개
- 이어진 모듈: service:apps/bundles/changeEvent, service:formatter/decorators, service:notifications/channels, service:notifications/channels/slack

## service:apps/bundles/dataContracts
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:system, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/dataRetention
(설명 없음)
- 파일 1개
- 이어진 모듈: service:util, service:jdbi3, schema:entity/applications, schema:system

## service:apps/bundles/insights
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3, service:apps/scheduler, service:exception, service:search

## service:apps/bundles/insights/processors
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:system, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics, service:exception

## service:apps/bundles/insights/search
(설명 없음)
- 파일 5개
- 이어진 모듈: service:apps/bundles/insights/search/opensearch, service:apps/bundles/insights/search/elasticsearch, service:apps/bundles/insights/workflows/dataAssets, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/search/elasticsearch
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/opensearch, openmetadata-spec/src/main/java/org/openmetadata/search

## service:apps/bundles/insights/search/opensearch
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/search, service:apps/bundles/insights, service:apps/bundles/insights/search/elasticsearch, service:search/opensearch

## service:apps/bundles/insights/sinks
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:system, service:, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/webAnalytics

## service:apps/bundles/insights/utils
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/costAnalysis/processors

## service:apps/bundles/insights/workflows
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/bundles/insights, service:apps/bundles/insights/workflows/costAnalysis, service:apps/bundles/insights/workflows/dataAssets, service:apps/bundles/insights/workflows/webAnalytics

## service:apps/bundles/insights/workflows/costAnalysis
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis/processors, service:jdbi3, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/costAnalysis/processors
(설명 없음)
- 파일 4개
- 이어진 모듈: service:apps/bundles/insights/workflows/costAnalysis, schema:system, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:exception

## service:apps/bundles/insights/workflows/dataAssets
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors, service:workflows/interfaces, service:, service:apps/bundles/insights

## service:apps/bundles/insights/workflows/dataAssets/processors
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors/enricher, schema:system, service:apps/bundles/insights/workflows/dataAssets

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher
(설명 없음)
- 파일 10개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps, service:apps/bundles/insights/workflows/dataAssets/processors, service:apps/bundles/insights/utils, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:apps/bundles/insights/workflows/dataAssets/processors/enricher/steps
(설명 없음)
- 파일 9개
- 이어진 모듈: service:apps/bundles/insights/workflows/dataAssets/processors/enricher, service:apps/bundles/insights/workflows/dataAssets/processors, service:search, schema:type

## service:apps/bundles/insights/workflows/webAnalytics
(설명 없음)
- 파일 1개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics/processors, schema:analytics, service:apps/bundles/insights, service:apps/bundles/insights/workflows

## service:apps/bundles/insights/workflows/webAnalytics/processors
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/insights/workflows/webAnalytics, schema:system, service:exception, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:apps/bundles/insights/workflows/webAnalytics/sources
(설명 없음)
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:analytics, schema:system, service:

## service:apps/bundles/mcp
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp, openmetadata-mcp/src/main/java/org/openmetadata/mcp/usage, service:apps, service:jdbi3

## service:apps/bundles/rdf
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/rdf/distributed, service:rdf, service:jdbi3, schema:type

## service:apps/bundles/rdf/distributed
(설명 없음)
- 파일 10개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:jdbi3, service:apps/bundles/rdf, schema:system

## service:apps/bundles/searchIndex
(설명 없음)
- 파일 35개
- 이어진 모듈: service:apps/bundles/searchIndex/distributed, service:search, schema:system, service:apps/bundles/searchIndex/listeners

## service:apps/bundles/searchIndex/distributed
(설명 없음)
- 파일 18개
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/rdf/distributed, service:

## service:apps/bundles/searchIndex/listeners
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex, schema:system, schema:entity/applications, service:apps/bundles/searchIndex/distributed

## service:apps/bundles/searchIndex/promotion
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/searchIndex

## service:apps/bundles/searchIndex/stats
(설명 없음)
- 파일 5개
- 이어진 모듈: service:apps/bundles/searchIndex, service:jdbi3, service:apps/bundles/searchIndex/distributed

## service:apps/logging
(설명 없음)
- 파일 2개
- 이어진 모듈: service:apps/scheduler

## service:apps/scheduler
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps, schema:entity/applications, service:apps/bundles/insights, service:jdbi3

## service:jdbi3
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 142개): AppMarketPlaceRepository.java, AppRepository.java
- 이어진 모듈: service:util, service:resources/apps, schema:type, service:apps

## service:jobs
(설명 없음)
- 파일 8개
- 이어진 모듈: service:, schema:jobs, service:csv, service:jdbi3

## service:resources/apps
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, service:util, schema:entity/applications, schema:type

## service:util
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 85개): AppMarketPlaceUtil.java
- 이어진 모듈: service:jdbi3, service:resources/apps, schema:entity/applications/marketplace, schema:type
