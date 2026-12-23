# 영역: shared-utilities

Helpers with no area of their own. The ITs that name them, their callers' areas and the smoke set cover a change.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:
(설명 없음)
- 이 영역의 파일 1개 (폴더 전체 10개): FunctionList.java
- 이어진 모듈: service:resources/policies, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:util
(설명 없음)
- 파일 85개
- 이어진 모듈: service:jdbi3, schema:type, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util/branding
(설명 없음)
- 파일 3개
- 이어진 모듈: service:apps/bundles/changeEvent/generic, service:formatter/decorators

## service:util/dbtune
(설명 없음)
- 파일 18개
- 이어진 모듈: service:util

## service:util/email
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, schema:email, service:formatter/decorators, service:security/auth

## service:util/incidentSeverityClassifier
(설명 없음)
- 파일 2개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/jdbi
(설명 없음)
- 파일 14개
- 이어진 모듈: service:jdbi3, service:util, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/relationshipcleanup
(설명 없음)
- 파일 4개
- 이어진 모듈: service:jdbi3, service:util, schema:type, service:

## service:util/resourcepath
(설명 없음)
- 파일 2개
- 이어진 모듈: service:util/resourcepath/providers, service:jdbi3, service:notifications/channels/email, service:seeding

## service:util/resourcepath/providers
(설명 없음)
- 파일 4개
- 이어진 모듈: service:util/resourcepath, service:jdbi3, service:notifications/channels/email, service:seeding
