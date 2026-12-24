# 영역: shared-utilities

Helpers with no area of their own. The ITs that name them, their callers' areas and the smoke set cover a change.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:
서버 핵심 모듈. OpenMetadataApplication 이 서비스를 기동하고, Entity 가 저장소를 등록하며, TypeRegistry 가 사용자 정의 속성 스키마를, ResourceRegistry 가 리소스 권한을 관리한다.
- 이 영역의 파일 1개 (폴더 전체 10개): FunctionList.java
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 7개 바뀜(Entity.java, JsonPatchMessageBodyReader.java, JsonPatchProvider.java, OpenMetadataApplication.java, OpenMetadataApplicationConfig.java, OpenMetadataServerHealthCheck.java 외 1개); 새 이름: getEntityRepositories, inheritedParentTerms, setFieldTags, getEntityTypesWithLifecycleStage, startCredentialVerifier, createAssetServlet, getDao, registerSamlServlets, isSamlServletRegistered, reconcileDeploymentSettings, settingsChangeWatcher, initialize 외 26개; 없어진 이름: registerMCPServer, registerHealthCheckJobs, registerAuthServlets, registerUserMetricsServlet, isHttps, registerDistributedRdfJobParticipant
- 이어진 모듈: service:resources/policies, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 엔티티 관계 정리, 파티션 관리, CSV 내보내기와 가져오기 메시지 모델이 있다.
- 파일 104개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:jdbi3, schema:type, service:, service:ontology

## service:util/branding
알림 메시지의 브랜딩 값을 제공하는 모듈. MessageBrandingResolver 가 ServiceLoader 로 MessageBrandingProvider 를 찾고 DefaultMessageBrandingProvider 가 제품 이름과 로고 URL 을 돌려준다.
- 파일 3개
- 이어진 모듈: service:alerting/channel, service:alerting/channel/webhook

## service:util/dbtune
MySQL·Postgres DB 튜닝 도구. MysqlAutoTuner, PostgresAutoTuner가 테이블별 옵션 ALTER 문을 만들고, 각 Diagnostic이 진단하며 DbTuneReport가 보고서를 출력한다.
- 파일 18개
- 이어진 모듈: service:util

## service:util/email
이메일 발송. EmailUtil 이 계정 상태, 비밀번호 재설정, 초대, 알림 메일을 만들고 DefaultEmailSender 가 SMTP 로 보내며 DefaultTemplateProvider 가 템플릿을 읽고 MailQueues 가 종류별 큐를 둔다.
- 파일 7개
- 이어진 모듈: service:alerting/channel/email, schema:email, service:jdbi3, service:security/auth

## service:util/http
사용자가 설정한 URL 로 나가는 HTTP 요청. OutboundHttpClients 가 클라이언트를 만들고 DeadlineConnector 가 한 번의 요청 전체에 시간 제한을 둔다.
- 파일 2개
- 이어진 모듈: service:util, service:alerting/channel/webhook, service:governance/workflows/elements/nodes/automatedTask/sink/providers

## service:util/incidentSeverityClassifier
인시던트 심각도 분류기. IncidentSeverityClassifierInterface가 구현체를 만들고 LogisticRegressionIncidentSeverityClassifier가 softmax로 심각도를 예측한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(IncidentSeverityClassifierInterface.java, LogisticRegressionIncidentSeverityClassifier.java); 이름은 그대로
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema, schema:tests, common/src/main/java/org/openmetadata/common/utils, service:

## service:util/jdbi
JDBI 설정과 DB 접근 보조. JdbiUtils 초기화, BindFQN, BindJson, BindUUID 등 바인더, AWS RDS·Azure 데이터베이스 인증 제공자, 느린 쿼리 로거 OMSqlLogger를 둔다.
- 파일 16개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OMSqlLogger.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:util, service:resources/dqtests, common/src/main/java/org/openmetadata/common/utils

## service:util/relationshipcleanup
관계 정리(orphan 제거) 검증. RelationshipValidator 구현체가 관계의 고아 여부를 판단하고 BatchEntityExistenceResolver가 엔티티 존재를 일괄 조회한다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(BatchEntityExistenceResolver.java); 새 이름: existsInConversationRepository; 없어진 이름: existsInFeedRepository
- 이어진 모듈: service:jdbi3, service:util, schema:type, service:

## service:util/resourcepath
SPI 방식 리소스 경로 해석. ResourcePathResolver의 getResourcePath가 ResourcePathProvider 구현체 중 우선순위가 높은 것으로 리소스 경로를 정한다.
- 파일 2개
- 이어진 모듈: service:util/resourcepath/providers, service:alerting/channel/email, service:jdbi3, service:seeding

## service:util/resourcepath/providers
이메일 봉투와 알림 템플릿의 기본 리소스 경로 제공자. DefaultEmailEnvelopeResourcePathProvider, DefaultNotificationTemplateResourcePathProvider가 getResourcePath를 구현한다.
- 파일 4개
- 이어진 모듈: service:util/resourcepath, service:alerting/channel/email, service:jdbi3, service:seeding
