# 영역: shared-utilities

Helpers with no area of their own. The ITs that name them, their callers' areas and the smoke set cover a change.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:
서버 핵심 모듈. OpenMetadataApplication 이 서비스를 기동하고, Entity 가 저장소를 등록하며, TypeRegistry 가 사용자 정의 속성 스키마를, ResourceRegistry 가 리소스 권한을 관리한다.
- 이 영역의 파일 1개 (폴더 전체 10개): FunctionList.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(Entity.java, OpenMetadataApplication.java); 없어진 이름: registerDistributedRdfJobParticipant
- 이어진 모듈: service:resources/policies, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:util
서버 공용 유틸리티 모음. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, 고아 관계 정리, CSV 가져오기·내보내기 메시지, 외부 URL 정책 등이 있다.
- 파일 90개
- 이어진 모듈: service:jdbi3, schema:type, service:, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:util/branding
알림 메시지의 브랜딩 값을 제공하는 모듈. MessageBrandingResolver 가 ServiceLoader 로 MessageBrandingProvider 를 찾고 DefaultMessageBrandingProvider 가 제품 이름과 로고 URL 을 돌려준다.
- 파일 3개
- 이어진 모듈: service:apps/bundles/changeEvent/generic, service:formatter/decorators

## service:util/dbtune
MySQL·Postgres DB 튜닝 도구. MysqlAutoTuner, PostgresAutoTuner가 테이블별 옵션 ALTER 문을 만들고, 각 Diagnostic이 진단하며 DbTuneReport가 보고서를 출력한다.
- 파일 18개
- 이어진 모듈: service:util

## service:util/email
이메일 발송 유틸리티. EmailUtil이 계정 상태, 인증, 비밀번호 재설정, 작업 할당, 변경 이벤트 메일을 보내고 DefaultTemplateProvider가 템플릿을 제공한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(EmailUtil.java); 없어진 이름: sendTaskAssignmentNotificationToUser
- 이어진 모듈: service:jdbi3, schema:email, service:formatter/decorators, service:security/auth

## service:util/incidentSeverityClassifier
인시던트 심각도 분류기. IncidentSeverityClassifierInterface가 구현체를 만들고 LogisticRegressionIncidentSeverityClassifier가 softmax로 심각도를 예측한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(LogisticRegressionIncidentSeverityClassifier.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/jdbi
JDBI 설정과 DB 접근 보조. JdbiUtils가 JDBI를 구성하고 Bind* 어노테이션이 FQN, UUID, JSON 파라미터를 바인딩하며 AWS RDS, Azure 인증 제공자와 OMSqlLogger가 있다.
- 파일 14개
- 이어진 모듈: service:jdbi3, service:util, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/relationshipcleanup
관계 정리(orphan 제거) 검증. RelationshipValidator 구현체가 관계의 고아 여부를 판단하고 BatchEntityExistenceResolver가 엔티티 존재를 일괄 조회한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BatchEntityExistenceResolver.java); 새 이름: existsInConversationRepository; 없어진 이름: existsInFeedRepository
- 이어진 모듈: service:jdbi3, service:util, schema:type, service:

## service:util/resourcepath
SPI 방식 리소스 경로 해석. ResourcePathResolver의 getResourcePath가 ResourcePathProvider 구현체 중 우선순위가 높은 것으로 리소스 경로를 정한다.
- 파일 2개
- 이어진 모듈: service:util/resourcepath/providers, service:jdbi3, service:notifications/channels/email, service:seeding

## service:util/resourcepath/providers
이메일 봉투와 알림 템플릿의 기본 리소스 경로 제공자. DefaultEmailEnvelopeResourcePathProvider, DefaultNotificationTemplateResourcePathProvider가 getResourcePath를 구현한다.
- 파일 4개
- 이어진 모듈: service:util/resourcepath, service:jdbi3, service:notifications/channels/email, service:seeding
