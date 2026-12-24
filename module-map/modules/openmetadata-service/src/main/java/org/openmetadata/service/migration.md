# openmetadata-service/src/main/java/org/openmetadata/service/migration

서버 시작 시 DB 마이그레이션 상태를 검증하는 모듈. MigrationValidationClient 가 현재 적용된 버전과 기대 목록 및 Flyway 버전을 비교하고 실패는 MigrationValidationClientException 으로 알린다.

## MigrationConfiguration.java
- 이 파일을 씀 (1): service:/ OpenMetadataApplicationConfig.java

## MigrationValidationClient.java
- 이 파일을 씀 (3): service:/ OpenMetadataApplication.java; service:jdbi3/ SystemRepository.java; service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (2): service:/ OpenMetadataApplicationConfig.java; service:jdbi3/ MigrationDAO.java

## MigrationValidationClientException.java
- 이 파일이 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/sdk/exception/ WebServiceException.java

## QueryStatus.java
- 이 파일을 씀 (15): service:migration/api/ MigrationProcess.java, MigrationProcessImpl.java, MigrationWorkflow.java; service:migration/mysql/v110/ Migration.java; service:migration/mysql/v1110/ Migration.java; service:migration/mysql/v1120/ Migration.java; service:migration/mysql/v1122/ Migration.java; service:migration/postgres/v110/ Migration.java; service:migration/postgres/v1110/ Migration.java; service:migration/postgres/v1120/ Migration.java; service:migration/postgres/v1122/ Migration.java; service:migration/utils/ LongStatementsUtil.java; service:migration/utils/v1110/ MigrationUtil.java; service:migration/utils/v1120/ MigrationUtil.java; service:migration/utils/v1122/ MigrationUtil.java
