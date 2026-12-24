# openmetadata-service/src/main/java/org/openmetadata/service/util/dbtune

MySQL·Postgres DB 튜닝 도구. MysqlAutoTuner, PostgresAutoTuner가 테이블별 옵션 ALTER 문을 만들고, 각 Diagnostic이 진단하며 DbTuneReport가 보고서를 출력한다.

## Action.java
- 이 파일을 씀 (4): service:util/dbtune/ DbTuneReport.java, MysqlAutoTuner.java, PostgresAutoTuner.java, TableRecommendation.java

## AutoTuner.java
- 이 파일을 씀 (4): service:util/ OpenMetadataOperations.java; service:util/dbtune/ DbTuneReport.java, MysqlAutoTuner.java, PostgresAutoTuner.java
- 이 파일이 씀 (3): service:util/dbtune/ DbTuneResult.java, TableRecommendation.java, TableStats.java

## DbTuneDiagnosis.java
- 이 파일을 씀 (5): service:util/ OpenMetadataOperations.java; service:util/dbtune/ DbTuneReport.java, Diagnostic.java, MysqlDiagnostic.java, PostgresDiagnostic.java
- 이 파일이 씀 (2): service:util/dbtune/ DiagnosticCategory.java, Finding.java

## DbTuneReport.java
- 이 파일을 씀 (2): service:util/ OpenMetadataOperations.java; service:util/dbtune/ PostgresDiagnostic.java
- 이 파일이 씀 (10): service:util/ AsciiTable.java; service:util/dbtune/ Action.java, AutoTuner.java, DbTuneDiagnosis.java, DbTuneResult.java, Diagnostic.java, DiagnosticCategory.java, Finding.java, ServerParamCheck.java, TableRecommendation.java

## DbTuneResult.java
- 이 파일을 씀 (5): service:util/ OpenMetadataOperations.java; service:util/dbtune/ AutoTuner.java, DbTuneReport.java, MysqlAutoTuner.java, PostgresAutoTuner.java
- 이 파일이 씀 (2): service:util/dbtune/ ServerParamCheck.java, TableRecommendation.java

## Diagnostic.java
- 이 파일을 씀 (4): service:util/ OpenMetadataOperations.java; service:util/dbtune/ DbTuneReport.java, MysqlDiagnostic.java, PostgresDiagnostic.java
- 이 파일이 씀 (1): service:util/dbtune/ DbTuneDiagnosis.java

## DiagnosticCategory.java
- 이 파일을 씀 (5): service:util/dbtune/ DbTuneDiagnosis.java, DbTuneReport.java, Finding.java, MysqlDiagnostic.java, PostgresDiagnostic.java

## Finding.java
- 이 파일을 씀 (4): service:util/dbtune/ DbTuneDiagnosis.java, DbTuneReport.java, MysqlDiagnostic.java, PostgresDiagnostic.java
- 이 파일이 씀 (2): service:util/dbtune/ DiagnosticCategory.java, Severity.java

## MysqlAutoTuner.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (7): service:util/dbtune/ Action.java, AutoTuner.java, DbTuneResult.java, MysqlTuningCatalog.java, ServerParamCheck.java, TableRecommendation.java, TableStats.java

## MysqlDiagnostic.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (5): service:util/dbtune/ DbTuneDiagnosis.java, Diagnostic.java, DiagnosticCategory.java, Finding.java, Severity.java

## MysqlTuningCatalog.java
- 이 파일을 씀 (1): service:util/dbtune/ MysqlAutoTuner.java

## PostgresAutoTuner.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (7): service:util/dbtune/ Action.java, AutoTuner.java, DbTuneResult.java, PostgresTuningCatalog.java, ServerParamCheck.java, TableRecommendation.java, TableStats.java

## PostgresDiagnostic.java
- 이 파일을 씀 (1): service:util/ OpenMetadataOperations.java
- 이 파일이 씀 (6): service:util/dbtune/ DbTuneDiagnosis.java, DbTuneReport.java, Diagnostic.java, DiagnosticCategory.java, Finding.java, Severity.java

## PostgresTuningCatalog.java
- 이 파일을 씀 (1): service:util/dbtune/ PostgresAutoTuner.java

## ServerParamCheck.java
- 이 파일을 씀 (4): service:util/dbtune/ DbTuneReport.java, DbTuneResult.java, MysqlAutoTuner.java, PostgresAutoTuner.java

## Severity.java
- 이 파일을 씀 (3): service:util/dbtune/ Finding.java, MysqlDiagnostic.java, PostgresDiagnostic.java

## TableRecommendation.java
- 이 파일을 씀 (6): service:util/ OpenMetadataOperations.java; service:util/dbtune/ AutoTuner.java, DbTuneReport.java, DbTuneResult.java, MysqlAutoTuner.java, PostgresAutoTuner.java
- 이 파일이 씀 (1): service:util/dbtune/ Action.java

## TableStats.java
- 이 파일을 씀 (3): service:util/dbtune/ AutoTuner.java, MysqlAutoTuner.java, PostgresAutoTuner.java
