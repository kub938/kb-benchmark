# openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs

ODCS 데이터 계약 가져오기·내보내기. 품질 규칙을 테스트 케이스로 바꾸고(ODCSQualityRuleMapper) SLA 를 변환하며 ODCSImportAnalyzer 가 가져오기 결과를 미리 보여준다.

## ODCSFieldCoverage.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSImportAnalyzer.java
- 이 파일이 씀 (2): service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java

## ODCSFreshness.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSQualityRuleImporter.java, ODCSTestCaseBuilder.java
- 이 파일이 씀 (2): service:datacontract/odcs/ ODCSRuleOperators.java, ODCSTimeUnits.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSImportAnalyzer.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSImportIssues.java, ODCSImportReportBuilder.java, ODCSLenientReader.java, ODCSQualityRuleImporter.java, ODCSRuleOutcome.java; service:exception/ EntityNotFoundException.java; service:util/ ODCSConverter.java
- 쓰는 스키마 (6): schema:entity/data/ dataContract.json; schema:entity/datacontract/ contractValidation.json; schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json; schema:tests/ testCase.json; schema:type/ entityReference.json

## ODCSImportIssues.java
- 이 파일을 씀 (7): service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSImportAnalyzer.java, ODCSImportReportBuilder.java, ODCSLenientReader.java, ODCSShapeNormalizer.java, ODCSSlaMapper.java; service:util/ ODCSConverter.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSImportReportBuilder.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSImportAnalyzer.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSImportIssues.java, ODCSRuleOutcome.java; service:jdbi3/ DataContractRepository.java
- 쓰는 스키마 (3): schema:entity/datacontract/ contractValidation.json, schemaValidation.json; schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSLenientReader.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSImportAnalyzer.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (4): service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java, ODCSShapeNormalizer.java; service:util/ ODCSConverter.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json

## ODCSOpenMetadataRules.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOutcome.java, ODCSTestCaseBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json

## ODCSPaths.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSLenientReader.java, ODCSSlaMapper.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSQualityRuleExporter.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSQualityRuleMapper.java, ODCSRuleOutcome.java, ODCSTableTarget.java, ODCSTestCaseExporter.java; service:resources/feeds/ MessageParser.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java
- 쓰는 스키마 (6): schema:api/tests/ createTestCase.json; schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json; schema:type/ entityReference.json

## ODCSQualityRuleImporter.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSImportAnalyzer.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSFreshness.java, ODCSQualityRuleMapper.java, ODCSRuleOutcome.java, ODCSSlaColumn.java, ODCSTableTarget.java, ODCSTestCaseMaterializer.java
- 쓰는 스키마 (4): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:type/ entityReference.json

## ODCSQualityRuleMapper.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOutcome.java, ODCSTableTarget.java, ODCSTestCaseBuilder.java, ODCSTestCaseNames.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSRuleArguments.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSRuleKind.java, ODCSTestCaseBuilder.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSRuleKind.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java, ODCSTestCaseNames.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleArguments.java, ODCSRuleOperators.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSRuleOperators.java
- 이 파일을 씀 (5): service:datacontract/odcs/ ODCSFreshness.java, ODCSRuleKind.java, ODCSSqlRuleBuilder.java, ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java
- 이 파일이 씀 (2): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSTestDefinitions.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSRuleOutcome.java
- 이 파일을 씀 (10): service:datacontract/odcs/ ODCSImportAnalyzer.java, ODCSImportReportBuilder.java, ODCSOpenMetadataRules.java, ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java, ODCSQualityRuleMapper.java, ODCSSqlRuleBuilder.java, ODCSTestCaseBuilder.java, ODCSTestCaseMaterializer.java, ODCSTestCaseNames.java
- 쓰는 스키마 (2): schema:api/tests/ createTestCase.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSShapeNormalizer.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSLenientReader.java
- 이 파일이 씀 (1): service:datacontract/odcs/ ODCSImportIssues.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSSlaColumn.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSQualityRuleImporter.java, ODCSSlaMapper.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSTableTarget.java; service:util/ FullyQualifiedName.java

## ODCSSlaMapper.java
- 이 파일을 씀 (1): service:util/ ODCSConverter.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java, ODCSSlaColumn.java, ODCSTimeUnits.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json

## ODCSSqlQuote.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSTableTarget.java

## ODCSSqlRuleBuilder.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOperators.java, ODCSRuleOutcome.java, ODCSTestCaseBuilder.java, ODCSTestDefinitions.java, ODCSTableTarget.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json

## ODCSTableTarget.java
- 이 파일을 씀 (7): service:datacontract/odcs/ ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java, ODCSQualityRuleMapper.java, ODCSSlaColumn.java, ODCSTestCaseBuilder.java, ODCSSqlRuleBuilder.java; service:datacontract/sla/ ContractSlaValidator.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSSqlQuote.java; service:resources/feeds/ MessageParser.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:entity/data/ table.json

## ODCSTestCaseBuilder.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSOpenMetadataRules.java, ODCSQualityRuleMapper.java, ODCSSqlRuleBuilder.java
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSFreshness.java, ODCSOpenMetadataRules.java, ODCSRuleArguments.java, ODCSRuleKind.java, ODCSRuleOperators.java, ODCSRuleOutcome.java, ODCSSqlRuleBuilder.java, ODCSTableTarget.java, ODCSTestDefinitions.java, ODCSTimeUnits.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (3): schema:api/tests/ createTestCase.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json

## ODCSTestCaseExporter.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSQualityRuleExporter.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSOpenMetadataRules.java, ODCSRuleKind.java, ODCSRuleOperators.java, ODCSSqlRuleBuilder.java, ODCSTestDefinitions.java; service:resources/feeds/ MessageParser.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json

## ODCSTestCaseMaterializer.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSQualityRuleImporter.java; service:resources/data/ DataContractResource.java, ODCSTestCaseWriteGuard.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOutcome.java, ODCSTestCaseNames.java; service:exception/ BadRequestException.java, EntityNotFoundException.java; service:jdbi3/ TestCaseRepository.java, EntityRepository.java; service:resources/dqtests/ TestCaseMapper.java
- 쓰는 스키마 (3): schema:tests/ testCase.json; schema:type/ entityReference.json, include.json

## ODCSTestCaseNames.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSQualityRuleMapper.java, ODCSTestCaseMaterializer.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleKind.java, ODCSRuleOutcome.java
- 쓰는 스키마 (2): schema:api/tests/ createTestCase.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSTestDefinitions.java
- 이 파일을 씀 (4): service:datacontract/odcs/ ODCSRuleOperators.java, ODCSSqlRuleBuilder.java, ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java
- 쓰는 스키마 (1): schema:tests/ testCase.json

## ODCSTimeUnits.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSFreshness.java, ODCSSlaMapper.java, ODCSTestCaseBuilder.java
