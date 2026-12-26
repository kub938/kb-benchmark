package org.openmetadata.service.datacontract.odcs;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyBoolean;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doAnswer;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.dataformat.yaml.YAMLFactory;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.entity.datacontract.ContractValidation;
import org.openmetadata.schema.entity.datacontract.odcs.ODCSImportReport;
import org.openmetadata.schema.entity.datacontract.odcs.ODCSQualityRuleOutcome;
import org.openmetadata.schema.tests.TestCase;
import org.openmetadata.schema.type.Column;
import org.openmetadata.schema.type.ColumnDataType;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.service.jdbi3.TestCaseRepository;

/** An ODCS document whose freshness SLA has no unit is valid and must be analyzed, not crash. */
class OdcsUnitlessFreshnessIndependentTest {
  private static final ObjectMapper YAML = new ObjectMapper(new YAMLFactory());

  @Test
  void aConflictWithAUnitlessSlaIsReportedOnTheRule() throws Exception {
    ODCSQualityRuleOutcome fresh = rule(analyze("value: 24", 6), "Fresh");

    assertEquals(ODCSQualityRuleOutcome.Outcome.NOT_EXECUTED, fresh.getOutcome());
    assertNotNull(fresh.getReason());
    assertTrue(fresh.getReason().contains("24"), fresh.getReason());
  }

  @Test
  void anotherIntervalIsReportedTheSameWay() throws Exception {
    ODCSQualityRuleOutcome fresh = rule(analyze("value: 90", 12), "Fresh");

    assertEquals(ODCSQualityRuleOutcome.Outcome.NOT_EXECUTED, fresh.getOutcome());
    assertTrue(fresh.getReason().contains("90"), fresh.getReason());
  }

  @Test
  void theRestOfTheDocumentIsStillProcessed() throws Exception {
    ODCSImportReport report = analyze("value: 24", 6);

    assertTrue(report.getCanImport());
    assertEquals(
        ODCSQualityRuleOutcome.Outcome.TEST_CASE, rule(report, "Not empty").getOutcome());
  }

  @Test
  void aConflictWithAUnitIsReportedAsBefore() throws Exception {
    ODCSQualityRuleOutcome fresh = rule(analyze("value: 2\n    unit: hours", 6), "Fresh");

    assertEquals(ODCSQualityRuleOutcome.Outcome.NOT_EXECUTED, fresh.getOutcome());
    assertTrue(fresh.getReason().contains("2 hour(s)"), fresh.getReason());
    assertTrue(fresh.getReason().contains("6 hour(s)"), fresh.getReason());
  }

  private static ODCSQualityRuleOutcome rule(ODCSImportReport report, String name) {
    return report.getQualityRules().stream()
        .filter(rule -> name.equals(rule.getName()))
        .findFirst()
        .orElseThrow();
  }

  private static ODCSImportReport analyze(String slaValue, int hours) throws Exception {
    String document =
        """
        apiVersion: v3.1.0
        kind: DataContract
        id: 4f5b0c52-9f1e-4e89-a6a4-0e0b7a3a1c11
        name: accounts
        version: 1.0.0
        status: active
        schema:
          - name: accounts
            logicalType: object
            quality:
              - name: Fresh
                metric: freshness
                mustBeLessOrEqualTo: HOURS
                unit: hours
              - name: Not empty
                metric: rowCount
                mustBeGreaterThan: 0
            properties:
              - name: region
                logicalType: string
        slaProperties:
          - property: freshness
            SLA
        """
            .replace("HOURS", String.valueOf(hours))
            .replace("SLA\n", slaValue + "\n");
    ODCSImportAnalyzer analyzer =
        new ODCSImportAnalyzer(importer(), contract -> new ContractValidation().withValid(true));
    return analyzer
        .analyze(
            new ODCSImportAnalyzer.Request(
                YAML,
                YAML.readTree(document),
                new EntityReference().withId(UUID.randomUUID()).withType("table"),
                null,
                new ODCSImportAnalyzer.QualityRuleOptions(true, true, Set.of(), "admin")))
        .getOdcsImportReport();
  }

  private static ODCSQualityRuleImporter importer() {
    Table table =
        new Table()
            .withFullyQualifiedName("svc.db.sch.accounts")
            .withColumns(
                List.of(new Column().withName("region").withDataType(ColumnDataType.STRING)));
    TestCaseRepository repository = mock(TestCaseRepository.class);
    when(repository.getByNameOrNull(any(), anyString(), any(), any(), anyBoolean()))
        .thenReturn(Optional.empty());
    doAnswer(
            invocation -> {
              TestCase testCase = invocation.getArgument(0);
              testCase.setFullyQualifiedName(testCase.getEntityFQN() + "." + testCase.getName());
              return null;
            })
        .when(repository)
        .setFullyQualifiedName(any(TestCase.class));
    return new ODCSQualityRuleImporter(new ODCSTestCaseMaterializer(repository), ref -> table);
  }
}
