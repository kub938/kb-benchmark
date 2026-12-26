# 영역: migrations-seed-data

Schema migrations, seed data and the operations CLI.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## service:jdbi3
JDBI3 기반 저장소 계층. EntityRepository 와 도메인별 Repository(Table, Glossary, DataContractRepository 등), CollectionDAO, ListFilter 가 엔터티 저장과 조회를 맡고 DataContractInheritedResultsCleanup 이 상속된 계약 결과를 정리한다.
- 이 영역의 파일 1개 (폴더 전체 224개): MigrationDAO.java
- 이어진 모듈: service:migration/utils, service:jdbi3/locator, service:migration/api, service:

## service:migration
서버 시작 시 DB 마이그레이션 상태를 검증하는 모듈. MigrationValidationClient 가 현재 적용된 버전과 기대 목록 및 Flyway 버전을 비교하고 실패는 MigrationValidationClientException 으로 알린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(QueryStatus.java); 이름은 그대로
- 이어진 모듈: service:, service:migration/api, service:jdbi3, service:migration/mysql/v110

## service:migration/api
마이그레이션 실행 틀을 정의하는 모듈. MigrationProcess 인터페이스와 MigrationProcessImpl 이 스키마 변경 SQL과 데이터 이전을 실행하고, MigrationWorkflow 가 실행할 버전을 골라 순서대로 돌린다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(MigrationProcess.java, MigrationProcessImpl.java, MigrationWorkflow.java); 새 이름: getDataMigrationIdentity, executeUnlessAlreadyRun, ranInVersion, recordExecution, truncateToLoggedLength, getDataMigrationIdentity, overridesDataMigration, loadMigration, selectPendingMigrations, hasPendingWork, recordDataMigration; 없어진 이름: filterAndGetMigrationsToRun, processNativeMigrations, processExtensionMigrations
- 이어진 모듈: service:migration/context, service:migration/utils, service:util, service:

## service:migration/context
마이그레이션 전후의 데이터 상태를 계산하는 모듈. MigrationWorkflowContext 가 초기와 단계별 컨텍스트를 구하고 MigrationContext, MigrationOps, CommonMigrationOps 가 compute 로 값을 만든다.
- 파일 4개
- 이어진 모듈: service:migration/api, service:migration/mysql/v120

## service:migration/mysql/v110
MySQL 용 v110 버전 마이그레이션. Migration 클래스의 runDataMigration 과 runPostDDLScripts 가 해당 버전의 데이터 이전과 DDL 후처리를 수행한다.
- 파일 1개
- 이어진 모듈: service:migration, service:migration/api, service:migration/utils, service:migration/utils/v110

## service:migration/mysql/v1100
MySQL 용 v1100 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1100

## service:migration/mysql/v1102
MySQL 용 v1102 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1102

## service:migration/mysql/v1104
MySQL 용 v1104 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1104

## service:migration/mysql/v1105
MySQL 용 v1105 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1105

## service:migration/mysql/v111
MySQL 용 v111 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v111

## service:migration/mysql/v1110
MySQL 용 v1110 버전 마이그레이션. Migration 클래스의 runDataMigration 과 runPostDDLScripts 가 데이터 이전과 DDL 후처리를 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration, service:migration/api, service:migration/utils

## service:migration/mysql/v1112
MySQL 용 v1112 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1112

## service:migration/mysql/v1114
MySQL 용 v1114 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1114

## service:migration/mysql/v1115
MySQL 용 v1115 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1115

## service:migration/mysql/v1116
MySQL 용 v1116 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils

## service:migration/mysql/v112
MySQL 용 v112 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/V112

## service:migration/mysql/v1120
MySQL 용 v1120 버전 마이그레이션. Migration 클래스의 runDataMigration 과 runPostDDLScripts 가 데이터 이전과 DDL 후처리를 수행한다.
- 파일 1개
- 이어진 모듈: service:migration, service:migration/api, service:migration/utils, service:migration/utils/v1120

## service:migration/mysql/v11210
MySQL 용 v11210 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v11210

## service:migration/mysql/v11212
MySQL 용 v11212 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v11212

## service:migration/mysql/v1122
MySQL 용 v1122 버전 마이그레이션. Migration 클래스의 runDataMigration 과 runPostDDLScripts 가 데이터 이전과 DDL 후처리를 수행한다.
- 파일 1개
- 이어진 모듈: service:migration, service:migration/api, service:migration/utils, service:migration/utils/v1122

## service:migration/mysql/v1125
MySQL 용 v1125 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1125

## service:migration/mysql/v1126
MySQL 용 v1126 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1126

## service:migration/mysql/v1129
MySQL 용 v1129 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1129

## service:migration/mysql/v1130
MySQL 용 v1130 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v1130, service:jdbi3/locator, service:migration/api, service:migration/utils

## service:migration/mysql/v1131
MySQL 용 v1131 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1131

## service:migration/mysql/v1132
MySQL 용 v1132 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1132

## service:migration/mysql/v1133
MySQL 용 v1133 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1133

## service:migration/mysql/v116
MySQL 용 v116 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/V112, service:migration/utils/V114

## service:migration/mysql/v117
MySQL 용 v117 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/V114, service:migration/utils/V117

## service:migration/mysql/v120
MySQL 용 v120 버전 마이그레이션. Migration 클래스의 runDataMigration 이 데이터 이전을 하고 getMigrationOps 로 마이그레이션 연산 객체를 돌려준다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/context, service:migration/utils, service:migration/utils/v120

## service:migration/mysql/v130
MySQL 용 v130 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v130

## service:migration/mysql/v132
MySQL 용 v132 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v132

## service:migration/mysql/v133
MySQL 용 v133 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v131

## service:migration/mysql/v140
MySQL 용 v140 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v140

## service:migration/mysql/v141
MySQL 용 v141 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v141

## service:migration/mysql/v150
MySQL 용 v150 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v150

## service:migration/mysql/v153
MySQL 용 v153 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v153

## service:migration/mysql/v155
MySQL 용 v155 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v155

## service:migration/mysql/v157
MySQL 용 v157 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v157

## service:migration/mysql/v159
MySQL 용 v159 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v159

## service:migration/mysql/v160
MySQL 용 v160 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v160

## service:migration/mysql/v170
MySQL 용 v170 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v170

## service:migration/mysql/v171
MySQL 용 v171 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v171

## service:migration/mysql/v172
MySQL 용 v172 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v172

## service:migration/mysql/v180
MySQL 용 v180 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v180

## service:migration/mysql/v184
MySQL 용 v184 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v184

## service:migration/mysql/v190
MySQL 용 v190 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v190

## service:migration/mysql/v1910
MySQL 용 v1910 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1910

## service:migration/mysql/v1911
MySQL 용 v1911 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1911

## service:migration/mysql/v196
MySQL 용 v196 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v196

## service:migration/mysql/v199
MySQL 용 v199 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v199

## service:migration/mysql/v200
MySQL 용 v200 버전 마이그레이션. Migration 클래스의 runDataMigration 이 해당 버전에 필요한 데이터 이전을 수행한다.
- 파일 1개
- 이어진 모듈: service:migration/utils/v200, service:jdbi3/locator, service:migration/api, service:migration/utils

## service:migration/mysql/v201
MySQL 2.0.1 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v201

## service:migration/mysql/v2010
MySQL 2.0.10 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, service:jdbi3/locator, service:migration/api, service:migration/utils/v2010

## service:migration/mysql/v202
MySQL 2.0.2 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/utils/v202, service:migration/api, service:migration/utils

## service:migration/mysql/v203
MySQL 2.0.3 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v203, service:migration/api, service:migration/utils

## service:migration/mysql/v204
MySQL 2.0.4 버전의 Java 데이터 마이그레이션. Migration 클래스의 runDataMigration 이 실행된다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v204

## service:migration/mysql/v205
MySQL 2.0.5 버전의 Java 데이터 마이그레이션. Migration 클래스의 runDataMigration 이 실행된다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v205

## service:migration/mysql/v206
MySQL 2.0.6 버전 데이터 마이그레이션. Migration.runDataMigration 이 해당 버전의 데이터 변경을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v206

## service:migration/mysql/v207
MySQL 2.0.7 버전 데이터 마이그레이션. Migration.runDataMigration 이 해당 버전의 데이터 변경을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v207

## service:migration/mysql/v208
MySQL 2.0.8 버전 데이터 마이그레이션. Migration.runDataMigration 이 해당 버전의 데이터 변경을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v208, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/mysql/v209
MySQL 2.0.9 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, service:migration/utils/v209, service:jdbi3/locator, service:migration/api

## service:migration/mysql/v210
MySQL 2.1.0 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v210, service:migration/utils/v208, service:migration/utils, service:jdbi3/locator

## service:migration/mysql/v211
MySQL 2.1.1 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, service:migration/utils/v211, service:jdbi3/locator, service:migration/api

## service:migration/mysql/v212
MySQL 2.1.2 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v212, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/mysql/v213
(설명 없음)
- 파일 1개
- 이어진 모듈: service:migration/utils, service:migration/utils/v213, service:jdbi3/locator, service:migration/api

## service:migration/mysql/v220
MySQL 용 v220 버전 마이그레이션. Migration.runDataMigration 이 v220 데이터 마이그레이션 단계를 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v220, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v110
PostgreSQL 용 v110 버전 마이그레이션. Migration 클래스의 runDataMigration 과 runPostDDLScripts 가 데이터 이전과 DDL 후처리를 수행한다.
- 파일 1개
- 이어진 모듈: service:migration, service:migration/api, service:migration/utils, service:migration/utils/v110

## service:migration/postgres/v1100
PostgreSQL 용 v1100 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1100

## service:migration/postgres/v1102
PostgreSQL 용 v1102 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1102

## service:migration/postgres/v1104
PostgreSQL 용 v1104 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1104

## service:migration/postgres/v1105
PostgreSQL 용 v1105 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1105

## service:migration/postgres/v111
PostgreSQL 용 v111 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v111

## service:migration/postgres/v1110
PostgreSQL 용 v1110 버전 마이그레이션 단계. Migration 클래스가 runPostDDLScripts 와 runDataMigration 으로 DDL 후처리와 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration, service:migration/api, service:migration/utils

## service:migration/postgres/v1112
PostgreSQL 용 v1112 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1112

## service:migration/postgres/v1114
PostgreSQL 용 v1114 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1114

## service:migration/postgres/v1115
PostgreSQL 용 v1115 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1115

## service:migration/postgres/v1116
PostgreSQL 용 v1116 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils

## service:migration/postgres/v112
PostgreSQL 용 v112 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/V112

## service:migration/postgres/v1120
PostgreSQL 용 v1120 버전 마이그레이션 단계. Migration 클래스가 runDataMigration 과 runPostDDLScripts 로 데이터 변환과 DDL 후처리를 실행한다.
- 파일 1개
- 이어진 모듈: service:migration, service:migration/api, service:migration/utils, service:migration/utils/v1120

## service:migration/postgres/v11210
PostgreSQL 용 v11210 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v11210

## service:migration/postgres/v11212
PostgreSQL 용 v11212 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v11212

## service:migration/postgres/v1122
PostgreSQL 용 v1122 버전 마이그레이션 단계. Migration 클래스가 runDataMigration 과 runPostDDLScripts 로 데이터 변환과 DDL 후처리를 실행한다.
- 파일 1개
- 이어진 모듈: service:migration, service:migration/api, service:migration/utils, service:migration/utils/v1122

## service:migration/postgres/v1125
PostgreSQL 용 v1125 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1125

## service:migration/postgres/v1126
PostgreSQL 용 v1126 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1126

## service:migration/postgres/v1129
PostgreSQL 용 v1129 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1129

## service:migration/postgres/v1130
PostgreSQL 용 v1130 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v1130, service:jdbi3/locator, service:migration/api, service:migration/utils

## service:migration/postgres/v1131
PostgreSQL 용 v1131 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1131

## service:migration/postgres/v1132
PostgreSQL 용 v1132 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1132

## service:migration/postgres/v1133
PostgreSQL 용 v1133 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v1133

## service:migration/postgres/v116
PostgreSQL 용 v116 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/V112, service:migration/utils/V114

## service:migration/postgres/v120
PostgreSQL 용 v120 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v120

## service:migration/postgres/v130
PostgreSQL 용 v130 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v130

## service:migration/postgres/v132
PostgreSQL 용 v132 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v132

## service:migration/postgres/v133
PostgreSQL 용 v133 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v131

## service:migration/postgres/v140
PostgreSQL 용 v140 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v140

## service:migration/postgres/v141
PostgreSQL 용 v141 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v141

## service:migration/postgres/v150
PostgreSQL 용 v150 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v150

## service:migration/postgres/v153
PostgreSQL 용 v153 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v153

## service:migration/postgres/v155
PostgreSQL 용 v155 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v155

## service:migration/postgres/v157
PostgreSQL 용 v157 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v157

## service:migration/postgres/v159
PostgreSQL 용 v159 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v159

## service:migration/postgres/v160
PostgreSQL 용 v160 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v160

## service:migration/postgres/v170
PostgreSQL 용 v170 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v170

## service:migration/postgres/v171
PostgreSQL 용 v171 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v171

## service:migration/postgres/v172
PostgreSQL 용 v172 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v172

## service:migration/postgres/v180
PostgreSQL 용 v180 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v180

## service:migration/postgres/v184
PostgreSQL 용 v184 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v184

## service:migration/postgres/v190
PostgreSQL 용 v190 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v190

## service:migration/postgres/v1910
PostgreSQL 용 v1910 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1910

## service:migration/postgres/v1911
PostgreSQL 용 v1911 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v1911

## service:migration/postgres/v196
PostgreSQL 용 v196 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v196

## service:migration/postgres/v199
PostgreSQL 용 v199 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/api, service:migration/utils, service:migration/utils/v199

## service:migration/postgres/v200
PostgreSQL 용 v200 버전 마이그레이션 단계. Migration 클래스의 runDataMigration 이 이 버전의 데이터 변환을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/utils/v200, service:jdbi3/locator, service:migration/api, service:migration/utils

## service:migration/postgres/v201
PostgreSQL 2.0.1 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v201

## service:migration/postgres/v2010
Postgres 2.0.10 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, service:jdbi3/locator, service:migration/api, service:migration/utils/v2010

## service:migration/postgres/v202
PostgreSQL 2.0.2 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/utils/v202, service:migration/api, service:migration/utils

## service:migration/postgres/v203
PostgreSQL 2.0.3 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v203, service:migration/api, service:migration/utils

## service:migration/postgres/v204
PostgreSQL 2.0.4 버전의 Java 데이터 마이그레이션. Migration 클래스의 runDataMigration 이 실행된다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v204

## service:migration/postgres/v205
PostgreSQL 2.0.5 버전의 Java 데이터 마이그레이션. Migration 클래스의 runDataMigration 이 실행된다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v205

## service:migration/postgres/v206
PostgreSQL 2.0.6 버전 데이터 마이그레이션. Migration.runDataMigration 이 해당 버전의 데이터 변경을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v206

## service:migration/postgres/v207
PostgreSQL 2.0.7 버전 데이터 마이그레이션. Migration.runDataMigration 이 해당 버전의 데이터 변경을 실행한다.
- 파일 1개
- 이어진 모듈: service:migration/api, service:migration/utils, service:migration/utils/v207

## service:migration/postgres/v208
PostgreSQL 2.0.8 버전 데이터 마이그레이션. Migration.runDataMigration 이 해당 버전의 데이터 변경을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v208, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v209
Postgres 2.0.9 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, service:migration/utils/v209, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v210
PostgreSQL 2.1.0 버전 마이그레이션 클래스. Migration.runDataMigration 이 해당 버전의 데이터 마이그레이션을 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v210, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v211
Postgres 2.1.1 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, service:migration/utils/v211, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v212
Postgres 2.1.2 버전의 Java 데이터 마이그레이션 진입점. Migration 클래스의 runDataMigration 이 해당 버전 유틸리티를 호출한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v212, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v213
(설명 없음)
- 파일 1개
- 이어진 모듈: service:migration/utils, service:migration/utils/v213, service:jdbi3/locator, service:migration/api

## service:migration/postgres/v220
Postgres 용 v220 버전 마이그레이션. Migration.runDataMigration 이 v220 데이터 마이그레이션 단계를 실행한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(Migration.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v220, service:migration/utils, service:jdbi3/locator, service:migration/api

## service:migration/utils
마이그레이션 실행 공통 유틸리티. MigrationFile 이 SQL 파일을 읽고 SqlUnit 으로 묶고, DataMigrationStep 이 한 번만 실행하며, SearchSettingsMergeUtil 이 검색 설정을 병합한다.
- 파일 12개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(DataMigrationStep.java); 이름은 그대로
- 이어진 모듈: service:migration/utils/v210, service:jdbi3, service:migration/api, service:util

## service:migration/utils/V112
v112 마이그레이션 유틸. fixExecutableTestSuiteFQN 으로 실행형 테스트 스위트 FQN 을 고치고 lowerCaseUserNameAndEmail 로 사용자 이름과 이메일을 소문자로 바꾼다.
- 파일 1개
- 이어진 모듈: service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:, service:migration/mysql/v112

## service:migration/utils/V114
v114 마이그레이션 유틸. fixTestSuites 와 getOrCreateExecutableTestSuite 로 테스트 스위트를 정리하고 실행형 테스트 스위트를 가져오거나 만든다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:util, schema:tests, schema:type

## service:migration/utils/V117
v117 마이그레이션 유틸. MigrationUtil 의 fixTestCases 가 기존 테스트 케이스 데이터를 고친다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:migration/mysql/v117, service:resources/databases

## service:migration/utils/v110
v110 마이그레이션 유틸. updateFQNHashForEntity 등으로 엔티티, 관계, 태그 사용 정보의 FQN 해시를 다시 만들고 testSuitesMigration 으로 테스트 스위트를 옮긴다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: schema:entity/data, service:jdbi3, schema:entity/services, schema:entity/teams

## service:migration/utils/v1100
v1100 마이그레이션 유틸. 용어집 용어와 데이터 계약의 엔티티 상태를 Postgres/MySQL 배치로 옮기고(migrateEntityStatusForExistingEntities) 고아 데이터 계약을 정리한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:exception, service:jdbi3/locator

## service:migration/utils/v1102
v1102 마이그레이션 유틸. updateSearchSettingsNlqConfiguration 이 기본 검색 설정 파일을 읽어 검색 설정의 NLQ 구성을 갱신한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, common/src/main/java/org/openmetadata/common/utils, service:, service:migration/mysql/v1102

## service:migration/utils/v1104
v1104 마이그레이션 유틸. migrateEntityExtensionStatus 가 용어집 용어와 데이터 계약의 엔티티 확장(extension) 상태 값을 Postgres/MySQL 배치로 옮긴다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/mysql/v1104, service:migration/postgres/v1104

## service:migration/utils/v1105
v1105 마이그레이션 유틸. updateGlossaryTermApprovalWorkflow 가 용어집 용어 승인 워크플로의 노드, 엣지, 버전 라우팅, 임계값 설정을 갱신한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:migration/mysql/v1105, service:migration/postgres/v1105

## service:migration/utils/v111
v111 마이그레이션 유틸 MigrationUtilV111. removeDuplicateTestCases 로 중복 테스트 케이스를 지우고 runTestSuiteMigration 과 updateTestSuite 로 테스트 스위트를 옮긴다.
- 파일 1개
- 이어진 모듈: schema:type, service:jdbi3, service:, service:migration/mysql/v111

## service:migration/utils/v1110
v1110 마이그레이션 유틸. setRecognizersForSensitiveTags 와 updateTagRecognizers 로 민감 태그에 인식기(recognizer)를 설정하고 checkTableExists 로 테이블을 확인한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:api/classification, service:, service:jdbi3/locator

## service:migration/utils/v1112
v1112 마이그레이션 유틸. 서비스 이름에 점이 든 경우 데이터베이스, 스키마, 테이블, 저장 프로시저, 대시보드 데이터 모델, API 엔티티의 FQN 과 해시를 고친다.
- 파일 1개
- 이어진 모듈: schema:entity/data, service:jdbi3, service:, service:migration/mysql/v1112

## service:migration/utils/v1114
v1114 마이그레이션 유틸. 검색 설정 boost 구성을 갱신하고, 봇-사용자, 사용자-역할, 역할-정책 관계가 없으면 복원하며 데이터 유실 징후를 점검한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 새 이름: hasAnyUserRoleRelationship; 없어진 이름: hasUserRoleRelationship
- 이어진 모듈: service:jdbi3, service:, service:jdbi3/locator, service:migration/mysql/v1114

## service:migration/utils/v1115
v1115 마이그레이션 유틸. removeDeprecatedSamlAuthorityUrl 이 SAML 인증 설정에서 더 이상 쓰지 않는 authority URL 값을 제거한다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/mysql/v1115, service:migration/postgres/v1115

## service:migration/utils/v1120
서비스 이름에 점이 들어 있는 엔티티의 FQN 과 FQN 해시를 고치는 마이그레이션. fixDatabaseFqnHash, fixTableFqnHash 등이 데이터베이스, 테이블, 대시보드 모델을 다시 계산한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, service:jdbi3, schema:api/classification, service:

## service:migration/utils/v11210
검색 설정에서 쓰지 않는 필드, 하이라이트, 집계, 파일 확장자 설정을 제거하고 테이블의 certification 값을 복구하는 마이그레이션. healCertificationBatch 와 removeStale* 함수가 맡는다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:jdbi3/locator, service:migration/mysql/v11210, service:migration/postgres/v11210

## service:migration/utils/v11212
이동하거나 이름이 바뀐 용어집 용어의 RequestApproval 태스크가 가리키는 옛 FQN 을 고치는 마이그레이션. repairStaleGlossaryApprovalFqns 가 스레드와 실행 중인 워크플로 인스턴스를 다시 연결한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: service:governance/workflows, schema:type, common/src/main/java/org/openmetadata/common/utils, service:

## service:migration/utils/v1122
거버넌스 워크플로 정의를 새 구조로 바꾸는 마이그레이션. migrateAssigneesNode 와 migrateExcludeFields 로 노드를 고치고 민감 태그에 인식기(recognizer)를 설정한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:api/classification, service:, service:migration

## service:migration/utils/v1125
워크플로 정의에 includeFields 설정을 추가하고, 테이블의 certification 값을 태그 사용(tag usage) 데이터로 옮기는 마이그레이션. migrateCertificationToTagUsage 가 배치로 처리한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:util, service:, service:jdbi3/locator

## service:migration/utils/v1126
파이프라인 서비스 사이의 서비스 리니지 엣지를 만들어 넣는 마이그레이션. migratePipelineServiceEdges 가 엣지를 모으고, 웹훅 인증 방식을 secretKey 로 되돌리는 revertWebhookAuthTypeToSecretKey 도 있다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: schema:type, service:jdbi3, service:, service:migration/mysql/v1126

## service:migration/utils/v1129
태스크와 스레드에 도메인 정보를 채워 넣는 마이그레이션. migrateTaskDomains 가 스레드와 Task 엔티티의 domains 를 MySQL/Postgres 용 SQL 로 배치 삽입하여 도메인 사용자가 태스크를 보게 한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/policies/accessControl, common/src/main/java/org/openmetadata/common/utils

## service:migration/utils/v1130
1.13.0 마이그레이션. MigrationUtil 이 용어 관계와 검색 설정, 웹훅 설정을 바꾸고, QuartzTablePurge 가 Quartz 테이블을 비워 앱 스케줄을 다시 만든다.
- 파일 2개
- 이어진 모듈: service:util, service:jdbi3, service:jdbi3/locator, service:migration/mysql/v1130

## service:migration/utils/v1131
큰따옴표 이스케이프를 지원하기 전에 저장된 하위 엔티티의 FQN 을 고치는 마이그레이션. repairChildFqns 가 테이블, 컨테이너, 토픽, ML 모델 등을 고치고 거버넌스 워크플로를 다시 배포한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: schema:entity/data, service:jdbi3, schema:type, service:governance/workflows

## service:migration/utils/v1132
소유자 표시 이름 집계를 새 필드로 다시 지정하는 검색 설정 마이그레이션. fixOwnerDisplayNameAggregation 과 retargetAggregations 를 쓰고 PII 컨텍스트 키워드도 정리한다.
- 파일 1개
- 이어진 모듈: service:migration/utils, common/src/main/java/org/openmetadata/common/utils, service:migration/mysql/v1132, service:migration/postgres/v1132

## service:migration/utils/v1133
데이터 계약(DataContract)의 테스트 스위트 관계를 채워 넣고, 워크플로 트리거 필터에서 잘못된 값을 걸러 내는 마이그레이션. sanitizePoisonedTriggerFilters 가 필터 JSON 을 정리한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, common/src/main/java/org/openmetadata/common/utils, service:, service:jdbi3/locator

## service:migration/utils/v120
Query 서비스(addQueryService)를 추가하고 용어집과 용어집 용어의 관계 데이터를 갱신하는 마이그레이션. updateGlossaryAndGlossaryTermRelations 가 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/data, service:

## service:migration/utils/v130
MongoDB 연결 정보를 연결 문자열 방식으로 옮기는 마이그레이션. extractConnectionURIDetails 가 URI 를 분해하고 migrateMongoDBConnStr 가 서비스 연결 설정을 바꾼다.
- 파일 1개
- 이어진 모듈: service:migration/mysql/v130, service:migration/postgres/v130, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/services

## service:migration/utils/v131
저장된 스케줄의 cron 표현식을 새 형식으로 바꾸는 마이그레이션. migrateCronExpression 이 파이프라인과 애플리케이션 스케줄 값을 변환한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:migration/mysql/v133, service:migration/postgres/v133, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:migration/utils/v132
dbt 설정에 dbtConfigType 값을 추가하는 마이그레이션. migrateDbtConfigType 과 addDbtConfigType 이 메타데이터 수집 파이프라인의 dbt 소스 설정을 고친다.
- 파일 1개
- 이어진 모듈: schema:metadataIngestion/dbtconfig, service:migration/mysql/v132, service:migration/postgres/v132, openmetadata-spec/src/main/java/org/openmetadata/schema/exception

## service:migration/utils/v140
일반 알림 대상을 웹훅 형식으로 옮기고, 테스트 케이스 해결 상태와 테이블 파티션 정의를 새 구조로 바꾸는 마이그레이션. migrateGenericToWebhook, migrateTablePartition 이 있다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:migration/mysql/v140, service:migration/postgres/v140

## service:migration/utils/v141
공지(announcement) 스레드의 시작·종료 시간을 초 단위에서 밀리초로 바꾸는 마이그레이션. migrateAnnouncementsTimeFormat 이 MySQL 과 Postgres 에서 스레드를 갱신한다.
- 파일 1개
- 이어진 모듈: service:migration/mysql/v141, service:migration/postgres/v141, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:entity/feed

## service:migration/utils/v150
Automator 소유자와 정책을 옮기고, 옛 데이터 인사이트 파이프라인을 지우고 시스템 데이터 인사이트 차트를 만드는 마이그레이션. migrateTestCaseDimension 도 포함한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:dataInsight/custom, service:, service:exception

## service:migration/utils/v153
저장된 이메일 템플릿을 새 내용으로 갱신하는 마이그레이션. updateEmailTemplates 가 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:migration/mysql/v153, service:migration/postgres/v153

## service:migration/utils/v155
LDAP 인증을 쓰는 사용자의 이름을 이메일 앞부분으로 바꾸고 사용자 이름 해시를 다시 계산하는 마이그레이션. updateUserNameToEmailPrefixForLdapAuthProvider 와 updateUserEntityNameHash 가 맡는다.
- 파일 1개
- 이어진 모듈: openmetadata-spec/src/main/java/org/openmetadata/schema/utils, service:jdbi3, service:migration/mysql/v155, service:migration/postgres/v155

## service:migration/utils/v157
테이블 비교(table diff) 테스트 정의의 파라미터를 새 형식으로 바꾸는 마이그레이션. migrateTableDiffParams 가 caseSensitiveColumns 파라미터 유무를 확인해 테스트 케이스를 고친다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:tests, service:, service:migration/mysql/v157

## service:migration/utils/v159
애플리케이션 실행 기록(app extension)에 확장 이름을 채우는 마이그레이션. addAppExtensionName 과 updateAppExtension 이 저장된 행을 갱신한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:entity/applications, service:, service:exception

## service:migration/utils/v160
조직 정책에 ViewAll 규칙을 넣고 DataConsumer 정책에 용어 편집 권한을 추가하는 마이그레이션. 테이블 제약 관계와 API 서비스 유형, 커스텀 속성 displayName 도 처리한다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:type, schema:entity/policies/accessControl, common/src/main/java/org/openmetadata/common/utils

## service:migration/utils/v170
리니지 데이터를 새 구조로 옮기는 마이그레이션. 컬럼 리니지, 도메인·데이터 프로덕트 리니지, 서비스 리니지를 만들고 데이터 인사이트 차트와 거버넌스 워크플로 정의도 갱신한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, schema:type, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema

## service:migration/utils/v171
데이터 인사이트 차트와 서비스 차트의 정의를 갱신하고 워크플로 정의를 고치는 마이그레이션. updateChart, updateServiceCharts, updateWorkflowDefinitions 가 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:dataInsight/custom, service:, service:migration/mysql/v171

## service:migration/utils/v172
옛 데이터 인사이트 검색 인덱스 객체를 지우는 마이그레이션. removeOldDataInsightsObjects 가 데이터 스트림, ILM 정책, 인덱스·컴포넌트 템플릿을 삭제한다.
- 파일 1개
- 이어진 모듈: service:search, common/src/main/java/org/openmetadata/common/utils, service:migration/mysql/v172, service:migration/postgres/v172

## service:migration/utils/v180
정책에 인증(certification) 관련 작업 권한을 추가하고 봇 정책에 displayName 거부 규칙을 넣는 마이그레이션. addCertificationOperationsToPolicy 와 addDenyDisplayNameRuleToBotPolicies 가 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, schema:entity/policies/accessControl, service:, service:exception

## service:migration/utils/v184
검색 설정에 허용 필드 패치를 적용하는 마이그레이션. updateSearchSettings 가 addAllowedFieldPatch 와 하위 항목 설명 허용 필드 패치를 JSON 패치 방식으로 넣는다.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:migration/mysql/v184, service:migration/postgres/v184

## service:migration/utils/v190
데이터 인사이트 차트를 갱신하고 용어집 용어 승인 워크플로를 고치는 마이그레이션. 트리거 필터와 updatedBy 출력을 추가하고 Automator 도메인 액션을 domains 로 바꾼다.
- 파일 1개
- 이어진 모듈: service:jdbi3, openmetadata-spec/src/main/java/org/openmetadata/schema/governance/workflows/elements, schema:dataInsight/custom, service:

## service:migration/utils/v1910
정책에 중복으로 들어간 ViewAll 규칙을 제거하는 마이그레이션. removeDuplicateViewAllRules 가 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:, service:exception, service:migration/mysql/v1910

## service:migration/utils/v1911
검색 설정에서 entityType 키워드 필드 이름을 갱신하는 마이그레이션. updateSearchSettingsEntityTypeKeyword 가 맡는다.
- 파일 1개
- 이어진 모듈: service:, service:jdbi3, service:migration/mysql/v1911, service:migration/postgres/v1911

## service:migration/utils/v196
Automator 의 태그·용어 추가 액션 설정을 새 형식으로 옮기는 마이그레이션. migrateAutomatorTagsAndTerms 와 processTagsAction 이 맡는다.
- 파일 1개
- 이어진 모듈: service:jdbi3, service:migration/mysql/v196, service:migration/postgres/v196, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:migration/utils/v199
사용자 테이블에 활동 추적용 컬럼을 추가하는 스키마 마이그레이션. addUserActivityColumns 가 MySQL 과 Postgres 별로 컬럼과 인덱스 존재 여부를 확인해 만든다.
- 파일 1개
- 이어진 모듈: service:jdbi3/locator, service:migration/mysql/v199, service:migration/postgres/v199

## service:migration/utils/v200
2.0.0 버전 마이그레이션 유틸리티. MigrationUtil 이 검색 순위 설정, 데이터 소비자 정책, 제안의 태스크 변환을 처리하고 SearchIndexSettingsRepair 가 searchIndex 검색 설정을 복구한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 새 이름: seedDefaultTaskWorkflow, applyMigratedIncidentState, isWorkflowManaged
- 이어진 모듈: service:jdbi3, schema:type, service:governance/workflows, service:migration/utils

## service:migration/utils/v201
2.0.1 버전 데이터 마이그레이션 유틸. MigrationUtil 이 AutoPilot 워크플로를 불러와 다시 배포한다.
- 파일 1개
- 이어진 모듈: service:governance/workflows, service:jdbi3, service:, service:exception

## service:migration/utils/v2010
2.0.10 마이그레이션. SamlIdpCertificateMigration 과 IdpCertificatePem 이 저장된 SAML 인증서를 표준 PEM 형식으로 다시 쓴다.
- 파일 2개
- 이어진 모듈: service:jdbi3/locator, service:migration/mysql/v2010, service:migration/postgres/v2010, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:migration/utils/v202
2.0.2 검색 설정 복구 마이그레이션. SearchAllowedFieldsRepair 가 allowedFields 목록을, SearchNameKeywordRepair 가 name.keyword 검색 필드를 복원한다.
- 파일 2개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:migration/mysql/v202, service:migration/postgres/v202, service:migration/utils

## service:migration/utils/v203
2.0.3 버전 마이그레이션 유틸리티. MigrationUtil 이 용어 관계 cardinality 와 태스크 정책을 채우고 ServiceLineagePipelineRoutingMigration 이 파이프라인 서비스를 거치는 서비스 리니지를 고친다.
- 파일 2개
- 이어진 모듈: service:jdbi3, schema:type, service:, service:exception

## service:migration/utils/v204
2.0.4 버전 마이그레이션. TableAliasesSearchSettingsMigration 이 table 자산 검색 설정에 aliases, aliases.keyword 검색 필드와 하이라이트 필드를 채운다.
- 파일 1개
- 이어진 모듈: common/src/main/java/org/openmetadata/common/utils, service:migration/mysql/v204, service:migration/postgres/v204, service:migration/utils

## service:migration/utils/v205
2.0.5 버전 마이그레이션. OverrideMetadataRestore 와 RemovedMetadata 가 엔티티 버전 이력에서 인제스천 봇이 지운 설명, 태그, 제약을 찾아 되돌린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(OverrideMetadataRestore.java); 이름은 그대로
- 이어진 모듈: service:jdbi3, service:util, openmetadata-spec/src/main/java/org/openmetadata/schema/utils, schema:type

## service:migration/utils/v206
2.0.6 데이터 마이그레이션 유틸. MigrationUtil.addContractAndStatusToActivityFeedAlert 가 데이터 계약과 엔티티 상태 변경을 활동 피드 알림에 추가한다.
- 파일 1개
- 이어진 모듈: service:, service:migration/mysql/v206, service:migration/mysql/v210, service:migration/postgres/v206

## service:migration/utils/v207
2.0.7 데이터 마이그레이션 유틸. MigrationUtil 이 워크플로 실행 entityLink 인덱스와 MCP 동의 컬럼을 MySQL·PostgreSQL 에 추가한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(MigrationUtil.java); 없어진 이름: addMcpConsentColumnsOnMySql
- 이어진 모듈: service:migration/mysql/v207, service:migration/postgres/v207

## service:migration/utils/v208
2.0.8 마이그레이션. MigrationUtil 이 워크플로와 데이터 계약의 JSON Logic 규칙을 고치고, 연결 비밀값 암호화, 데이터 제품 도메인 포함 관계 복구, MySQL 인덱스와 콜레이션 정리를 한다.
- 파일 7개
- 이어진 모듈: service:jdbi3, service:migration/mysql/v208, service:migration/postgres/v208, schema:type

## service:migration/utils/v209
2.0.9 마이그레이션. ServiceVersionSecretsMasking 이 서비스 버전 이력의 평문 비밀값을 가리고 WorkflowEventTypeRedeployMigration 이 워크플로를 다시 배포한다.
- 파일 3개
- 이어진 모듈: service:migration/mysql/v209, service:migration/postgres/v209, service:jdbi3/locator, service:migration/mysql/v210

## service:migration/utils/v210
2.1.0 마이그레이션. Conversation V2 전환, 작업 필드 경로 변환, 웹훅 비밀값 암호화, 알림 목적지 id 부여, 사용자 첫 접속 플래그, 사용자 정의 속성 참조와 서비스 FQN 복구 등을 처리한다.
- 파일 40개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(ConversationMigration.java, DeltaLakeRetirementMigration.java, OntologyMigration.java, ServiceLineagePipelineHopRepairMigration.java); 새 이름: connectPipelineServiceClient, convertOnce, convert, hasRelationshipTypes, repairUnresolvedInverses, dropDuplicateNames, isSystemDefined, resolveUnresolvedInverses, resolveInverse, pointAtResolvedType, addInverse, copyDirectionalConstraints 외 18개; 없어진 이름: upsert, upsertSql
- 이어진 모듈: service:jdbi3, schema:type, service:migration/mysql/v210, service:migration/postgres/v210

## service:migration/utils/v211
2.1.1 마이그레이션. IncidentOpenIntervalMigration 이 인시던트 열린 구간을 복원하고 SuggestionTaskOwnerFallbackMigration 이 소유자 없는 제안 작업의 담당자 대체를 저장 워크플로에 추가한다.
- 파일 2개
- 이어진 모듈: service:migration/mysql/v211, service:migration/postgres/v211, service:jdbi3/locator, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:migration/utils/v212
v2.1.2 마이그레이션 유틸. DashboardChartLineageBackfill, DataProductLineageRebuild, DomainLineageRebuild 가 리니지 엣지를 다시 만들고 RelationshipTypeRepair 가 관계 타입을 고친다.
- 파일 11개
- 이어진 모듈: service:migration/mysql/v212, service:migration/postgres/v212, schema:type, service:jdbi3/locator

## service:migration/utils/v213
(설명 없음)
- 파일 2개
- 이어진 모듈: service:jdbi3/locator, service:migration/mysql/v213, service:migration/postgres/v213, service:migration/utils

## service:migration/utils/v220
v2.2.0 마이그레이션 유틸. RbacPreferencesMigration 이 검색 접근 제어 설정을 옮기고, PersonalDateRecognizerMigration, FileColumnSearchSettingsMigration 이 저장 설정을 갱신한다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 파일 구성이 달라짐
- 이어진 모듈: service:migration/mysql/v220, service:migration/postgres/v220, service:jdbi3/locator, openmetadata-spec/src/main/java/org/openmetadata/schema/utils

## service:seeding
시스템 필수 시드 데이터 관리. EssentialSeeds가 봇과 에이전트를 등록·점검하고 SeedDataGate가 시드 실행 여부와 지문을 정하며 EssentialSeedsStatus가 상태 점검 단계를 만든다.
- 파일 5개
- 이어진 모듈: service:jdbi3, service:, service:resources/ai, service:util

## service:util
서버 공용 유틸리티. EntityUtil, FullyQualifiedName, EntityETag, DescriptionSanitizer, AsyncService, EmailUtil 외에 ODCSConverter, ODPSConverter 같은 데이터 계약 형식 변환기와 엔티티 관계 정리, 파티션 관리, CSV 메시지 모델이 있다.
- 이 영역의 파일 1개 (폴더 전체 104개): OpenMetadataOperations.java
- 이어진 모듈: service:jdbi3, service:util/dbtune, service:search, service:secrets
