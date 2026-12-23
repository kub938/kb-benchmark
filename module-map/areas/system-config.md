# 영역: system-config

Configuration, settings, system and health endpoints, limits, monitoring, logging.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## openmetadata-service/src/main/java/org/openmetadata
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:configuration, service:, schema:email

## service:
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 10개): OpenMetadataServerHealthCheck.java

## service:config
(설명 없음)
- 파일 12개
- 이어진 모듈: service:, service:config/web, service:attachments, service:jdbi3

## service:config/web
(설명 없음)
- 파일 11개
- 이어진 모듈: service:config, service:exception, service:security, service:socket

## service:jdbi3
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 142개): SystemRepository.java
- 이어진 모듈: schema:configuration, service:security/auth/validator, service:util, service:

## service:limits
(설명 없음)
- 파일 3개
- 이어진 모듈: openmetadata-mcp/src/main/java/org/openmetadata/mcp/tools, service:resources/ai, service:security/policyevaluator, service:

## service:logging
(설명 없음)
- 파일 3개
- 이어진 모듈: service:util

## service:monitoring
(설명 없음)
- 파일 17개
- 이어진 모듈: service:jdbi3, service:, schema:entity/services/ingestionPipelines, service:resources/services/ingestionpipelines

## service:resources/limits
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:limits, service:resources, schema:system

## service:resources/settings
(설명 없음)
- 파일 1개
- 이어진 모듈: schema:configuration, service:jdbi3, service:, service:resources/system

## service:resources/system
(설명 없음)
- 파일 5개
- 이어진 모듈: schema:configuration, ui:rest, service:, service:jdbi3

## service:resources/version
(설명 없음)
- 파일 1개
- 이어진 모듈: service:, service:monitoring, service:resources, service:resources/system

## service:swagger
(설명 없음)
- 파일 3개
- 이어진 모듈: service:

## service:util
(설명 없음)
- 이 영역의 파일 2개 (폴더 전체 85개): OMMicroMeterBundler.java, StartupTimer.java
- 이어진 모듈: service:

## service:util/dbtune
(설명 없음)
- 파일 18개
- 이어진 모듈: service:util
