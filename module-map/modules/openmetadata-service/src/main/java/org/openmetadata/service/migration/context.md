# openmetadata-service/src/main/java/org/openmetadata/service/migration/context

마이그레이션 전후의 데이터 상태를 계산하는 모듈. MigrationWorkflowContext 가 초기와 단계별 컨텍스트를 구하고 MigrationContext, MigrationOps, CommonMigrationOps 가 compute 로 값을 만든다.

## CommonMigrationOps.java
- 이 파일을 씀 (1): service:migration/context/ MigrationContext.java
- 이 파일이 씀 (1): service:migration/context/ MigrationOps.java

## MigrationContext.java
- 이 파일을 씀 (3): service:migration/api/ MigrationProcessImpl.java, MigrationWorkflow.java; service:migration/context/ MigrationWorkflowContext.java
- 이 파일이 씀 (2): service:migration/context/ CommonMigrationOps.java, MigrationOps.java

## MigrationOps.java
- 이 파일을 씀 (5): service:migration/api/ MigrationProcess.java, MigrationProcessImpl.java; service:migration/context/ CommonMigrationOps.java, MigrationContext.java; service:migration/mysql/v120/ Migration.java

## MigrationWorkflowContext.java
- 이 파일을 씀 (1): service:migration/api/ MigrationWorkflow.java
- 이 파일이 씀 (2): service:migration/api/ MigrationProcess.java; service:migration/context/ MigrationContext.java
