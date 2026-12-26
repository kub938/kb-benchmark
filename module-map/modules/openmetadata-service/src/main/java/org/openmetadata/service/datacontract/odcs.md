# openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs

ODCS 데이터 계약 가져오기와 내보내기. ODCSImportService, ODCSExportService, ODCSSlaMapper, ODCSQualityRuleMapper 가 계약, SLA, 품질 규칙을 테스트 케이스로 변환한다.

## ODCSExportContext.java
- 이 파일을 씀 (6): service:datacontract/odcs/ ODCSExportService.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java, ODCSVersionAdapter.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
- 쓰는 스키마 (1): schema:type/ entityReference.json

## ODCSExportModelWriter.java
- 이 파일을 씀 (8): service:datacontract/odcs/ ODCSImportCompatibility.java, ODCSImportQuality.java, ODCSLegacyQuality.java, ODCSLegacyQualityValidator.java, ODCSQualityMetadata.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSVersionMetadata.java

## ODCSExportService.java
- 이 파일을 씀 (6): service:datacontract/odcs/ ODCSImportCompatibility.java, ODCSProfiles.java, ODCSQualityMetadata.java, ODCSVersionMetadata.java; service:resources/data/ DataContractResource.java; service:util/ ODCSConverter.java
- 이 파일이 씀 (6): service:datacontract/odcs/ ODCSExportContext.java, ODCSMetadataOverlay.java, ODCSProfiles.java, ODCSV31Mapper.java, ODCSVersionAdapter.java, ODCSVersionMetadata.java
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSFieldCoverage.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSImportAnalyzer.java, ODCSPreservedFields.java, ODCSVersionMetadata.java
- 이 파일이 씀 (2): service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java

## ODCSFreshness.java
- 설명: freshness 규칙을 RefreshFrequency 로 바꾸는 refreshFrequency, 두 빈도를 비교하는 isSameFrequency, 문자열로 만드는 describe 를 가진다. describe 는 getUnit().value() 를 바로 호출해 unit 이 null 이면 NPE 가 난다. ODCSQualityRuleImporter 가 호출한다.
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSQualityRuleImporter.java, ODCSTestCaseBuilder.java
- 이 파일이 씀 (2): service:datacontract/odcs/ ODCSRuleOperators.java, ODCSTimeUnits.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSImportAnalyzer.java
- 이 파일을 씀 (1): service:resources/data/ DataContractResource.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSImportIssues.java, ODCSImportReportBuilder.java, ODCSImportService.java, ODCSNativeCustomProperties.java, ODCSQualityRuleImporter.java, ODCSRuleOutcome.java; service:exception/ EntityNotFoundException.java; service:util/ ODCSConverter.java
- 쓰는 스키마 (6): schema:entity/data/ dataContract.json; schema:entity/datacontract/ contractValidation.json; schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json; schema:tests/ testCase.json; schema:type/ entityReference.json

## ODCSImportCompatibility.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java
- 이 파일이 씀 (8): service:datacontract/odcs/ ODCSExportModelWriter.java, ODCSExportService.java, ODCSImportQuality.java, ODCSLegacyQualityValidator.java, ODCSNormalizationResult.java, ODCSProfiles.java, ODCSShapeNormalizer.java; service:util/ FullyQualifiedName.java

## ODCSImportIssues.java
- 이 파일을 씀 (12): service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSImportAnalyzer.java, ODCSImportQuality.java, ODCSImportReportBuilder.java, ODCSImportService.java, ODCSLenientReader.java, ODCSNativeContractConverter.java, ODCSNativeCustomProperties.java, ODCSShapeNormalizer.java, ODCSSlaMapper.java; service:resources/data/ DataContractResource.java; service:util/ ODCSConverter.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSImportQuality.java
- 이 파일을 씀 (7): service:datacontract/odcs/ ODCSImportCompatibility.java, ODCSLegacyQuality.java, ODCSNativeContractConverter.java, ODCSQualityMetadata.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java
- 이 파일이 씀 (3): service:datacontract/odcs/ ODCSExportModelWriter.java, ODCSImportIssues.java, ODCSLegacyQuality.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSImportReportBuilder.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSImportAnalyzer.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSImportIssues.java, ODCSRuleOutcome.java; service:jdbi3/ DataContractRepository.java
- 쓰는 스키마 (3): schema:entity/datacontract/ contractValidation.json, schemaValidation.json; schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSImportService.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSImportAnalyzer.java, ODCSNativeContractConverter.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (5): service:datacontract/odcs/ ODCSImportIssues.java, ODCSNativeContractConverter.java, ODCSNormalizationResult.java, ODCSProfiles.java, ODCSVersionAdapter.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json

## ODCSLegacyQuality.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSImportQuality.java, ODCSV22Mapper.java, ODCSV30Mapper.java
- 이 파일이 씀 (9): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSExportModelWriter.java, ODCSImportQuality.java, ODCSOpenMetadataRules.java, ODCSQualityMetadata.java, ODCSQualityRuleMapper.java, ODCSRuleOutcome.java, ODCSTableTarget.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (3): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSLegacyQualityValidator.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSImportCompatibility.java
- 이 파일이 씀 (1): service:datacontract/odcs/ ODCSExportModelWriter.java

## ODCSLenientReader.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSNativeContractConverter.java
- 이 파일이 씀 (3): service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java, ODCSShapeNormalizer.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json

## ODCSMetadataOverlay.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSExportService.java
- 이 파일이 씀 (3): service:datacontract/odcs/ ODCSPreservedFields.java, ODCSVersionMetadata.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:entity/data/ dataContract.json

## ODCSNativeContractConverter.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSImportService.java
- 이 파일이 씀 (5): service:datacontract/odcs/ ODCSImportIssues.java, ODCSImportQuality.java, ODCSImportService.java, ODCSLenientReader.java, ODCSVersionAdapter.java

## ODCSNativeCustomProperties.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSImportAnalyzer.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (3): service:datacontract/odcs/ ODCSImportIssues.java, ODCSPreservedFields.java, ODCSShapeNormalizer.java
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSNormalizationResult.java
- 이 파일을 씀 (6): service:datacontract/odcs/ ODCSImportCompatibility.java, ODCSImportService.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java, ODCSVersionAdapter.java

## ODCSOpenMetadataRules.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSLegacyQuality.java, ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOutcome.java, ODCSTestCaseBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/exception/ JsonParsingException.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json

## ODCSPaths.java
- 이 파일을 씀 (4): service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSLenientReader.java, ODCSShapeNormalizer.java, ODCSSlaMapper.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSPreservedFields.java
- 이 파일을 씀 (6): service:datacontract/odcs/ ODCSMetadataOverlay.java, ODCSNativeCustomProperties.java, ODCSQualityRuleExporter.java, ODCSVersionMetadata.java; service:jdbi3/ DataContractRepository.java; service:util/ ODCSConverter.java
- 이 파일이 씀 (5): service:datacontract/odcs/ ODCSFieldCoverage.java, ODCSProfiles.java, ODCSQualityMetadata.java, ODCSShapeNormalizer.java, ODCSVersionAdapter.java

## ODCSProfiles.java
- 이 파일을 씀 (5): service:datacontract/odcs/ ODCSExportService.java, ODCSImportCompatibility.java, ODCSImportService.java, ODCSPreservedFields.java, ODCSVersionMetadata.java
- 이 파일이 씀 (6): service:datacontract/odcs/ ODCSExportService.java, ODCSPublishedSchemaValidator.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java, ODCSVersionAdapter.java

## ODCSPublishedSchemaValidator.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSProfiles.java

## ODCSQualityMetadata.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSLegacyQuality.java, ODCSPreservedFields.java
- 이 파일이 씀 (3): service:datacontract/odcs/ ODCSExportModelWriter.java, ODCSExportService.java, ODCSImportQuality.java

## ODCSQualityRuleExporter.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSV31Mapper.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (11): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSPreservedFields.java, ODCSQualityRuleMapper.java, ODCSRuleOutcome.java, ODCSTableTarget.java, ODCSTestCaseExporter.java; service:resources/feeds/ MessageParser.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ EntityInterfaceUtil.java, JsonUtils.java
- 쓰는 스키마 (6): schema:api/tests/ createTestCase.json; schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json; schema:type/ entityReference.json

## ODCSQualityRuleImporter.java
- 설명: ODCS 품질 규칙을 테스트 케이스로 만들고 freshness 규칙은 계약 SLA 의 refreshFrequency 로 반영한다. applyToSla 가 SLA 와 규칙이 다르면 conflictWithTheSla 로 UnsupportedOutcome 을 만든다. DataContractResource 가 apply, ODCSImportAnalyzer 가 preview 를 호출하며 ODCSFreshness 를 쓴다.
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSImportAnalyzer.java; service:resources/data/ DataContractResource.java
- 이 파일이 씀 (8): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:/ Entity.java; service:datacontract/odcs/ ODCSFreshness.java, ODCSQualityRuleMapper.java, ODCSRuleOutcome.java, ODCSSlaColumn.java, ODCSTableTarget.java, ODCSTestCaseMaterializer.java
- 쓰는 스키마 (4): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:type/ entityReference.json

## ODCSQualityRuleMapper.java
- 이 파일을 씀 (3): service:datacontract/odcs/ ODCSLegacyQuality.java, ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java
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
- 이 파일을 씀 (12): service:datacontract/odcs/ ODCSImportAnalyzer.java, ODCSImportReportBuilder.java, ODCSLegacyQuality.java, ODCSOpenMetadataRules.java, ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java, ODCSQualityRuleMapper.java, ODCSSqlRuleBuilder.java, ODCSTestCaseBuilder.java, ODCSTestCaseMaterializer.java, ODCSTestCaseNames.java; service:resources/data/ DataContractResource.java
- 쓰는 스키마 (2): schema:api/tests/ createTestCase.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSShapeNormalizer.java
- 이 파일을 씀 (5): service:datacontract/odcs/ ODCSImportCompatibility.java, ODCSLenientReader.java, ODCSNativeCustomProperties.java, ODCSPreservedFields.java; service:util/ ODCSConverter.java
- 이 파일이 씀 (3): service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (1): schema:entity/datacontract/odcs/ odcsImportReport.json

## ODCSSlaColumn.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSQualityRuleImporter.java, ODCSSlaMapper.java
- 이 파일이 씀 (3): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSTableTarget.java; service:util/ FullyQualifiedName.java

## ODCSSlaMapper.java
- 설명: ODCS slaProperties 와 ContractSLA 를 서로 변환한다. applyFreshness 는 unit 이 없으면 unit 이 null 인 RefreshFrequency 를 경고 없이 만든다. latency, retention 도 같은 방식이다. 지원하지 않는 값은 ODCSImportIssues 경고로 보고한다.
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSV31Mapper.java; service:util/ ODCSConverter.java
- 이 파일이 씀 (5): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSImportIssues.java, ODCSPaths.java, ODCSSlaColumn.java, ODCSTimeUnits.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json, odcsImportReport.json

## ODCSSqlQuote.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSTableTarget.java

## ODCSSqlRuleBuilder.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSTestCaseBuilder.java, ODCSTestCaseExporter.java
- 이 파일이 씀 (6): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOperators.java, ODCSRuleOutcome.java, ODCSTestCaseBuilder.java, ODCSTestDefinitions.java, ODCSTableTarget.java
- 쓰는 스키마 (2): schema:entity/datacontract/odcs/ odcsDataContract.json; schema:tests/ testCase.json

## ODCSTableTarget.java
- 이 파일을 씀 (8): service:datacontract/odcs/ ODCSLegacyQuality.java, ODCSQualityRuleExporter.java, ODCSQualityRuleImporter.java, ODCSQualityRuleMapper.java, ODCSSlaColumn.java, ODCSTestCaseBuilder.java, ODCSSqlRuleBuilder.java; service:datacontract/sla/ ContractSlaValidator.java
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
- 이 파일이 씀 (12): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSRuleOutcome.java, ODCSTestCaseNames.java; service:exception/ BadRequestException.java, EntityLockedException.java, EntityNotFoundException.java, PreconditionFailedException.java; service:jdbi3/ EntityRepository.java, TestCaseRepository.java; service:resources/dqtests/ TestCaseMapper.java; service:security/ ImpersonationContext.java; service:util/ EntityUtil.java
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

## ODCSV22Mapper.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSProfiles.java
- 이 파일이 씀 (9): service:datacontract/odcs/ ODCSExportContext.java, ODCSExportModelWriter.java, ODCSImportCompatibility.java, ODCSImportQuality.java, ODCSLegacyQuality.java, ODCSNormalizationResult.java, ODCSV31Mapper.java, ODCSVersionAdapter.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSV30Mapper.java
- 이 파일을 씀 (1): service:datacontract/odcs/ ODCSProfiles.java
- 이 파일이 씀 (9): service:datacontract/odcs/ ODCSExportContext.java, ODCSExportModelWriter.java, ODCSImportCompatibility.java, ODCSImportQuality.java, ODCSLegacyQuality.java, ODCSNormalizationResult.java, ODCSV31Mapper.java, ODCSVersionAdapter.java; service:util/ FullyQualifiedName.java
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSV31Mapper.java
- 이 파일을 씀 (4): service:datacontract/odcs/ ODCSExportService.java, ODCSProfiles.java, ODCSV22Mapper.java, ODCSV30Mapper.java
- 이 파일이 씀 (10): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java; service:datacontract/odcs/ ODCSExportContext.java, ODCSImportCompatibility.java, ODCSImportQuality.java, ODCSNormalizationResult.java, ODCSQualityRuleExporter.java, ODCSSlaMapper.java, ODCSVersionAdapter.java; service:util/ FullyQualifiedName.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (5): schema:entity/data/ dataContract.json, table.json; schema:entity/datacontract/odcs/ odcsDataContract.json; schema:type/ entityReference.json, status.json

## ODCSVersionAdapter.java
- 이 파일을 씀 (8): service:datacontract/odcs/ ODCSExportService.java, ODCSImportService.java, ODCSNativeContractConverter.java, ODCSProfiles.java, ODCSV22Mapper.java, ODCSV30Mapper.java, ODCSV31Mapper.java, ODCSPreservedFields.java
- 이 파일이 씀 (2): service:datacontract/odcs/ ODCSExportContext.java, ODCSNormalizationResult.java
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/datacontract/odcs/ odcsDataContract.json

## ODCSVersionMetadata.java
- 이 파일을 씀 (2): service:datacontract/odcs/ ODCSExportService.java, ODCSMetadataOverlay.java
- 이 파일이 씀 (5): service:datacontract/odcs/ ODCSExportModelWriter.java, ODCSExportService.java, ODCSFieldCoverage.java, ODCSPreservedFields.java, ODCSProfiles.java
