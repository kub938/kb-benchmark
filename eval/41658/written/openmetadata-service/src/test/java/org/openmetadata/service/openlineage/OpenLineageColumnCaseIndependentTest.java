package org.openmetadata.service.openlineage;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.net.URI;
import java.time.Instant;
import java.util.Arrays;
import java.util.List;
import java.util.UUID;
import java.util.stream.Stream;
import org.junit.jupiter.api.Test;
import org.openmetadata.schema.api.lineage.openlineage.ColumnLineageFacet;
import org.openmetadata.schema.api.lineage.openlineage.ColumnLineageField;
import org.openmetadata.schema.api.lineage.openlineage.EventType;
import org.openmetadata.schema.api.lineage.openlineage.Fields;
import org.openmetadata.schema.api.lineage.openlineage.InputField;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageInputDataset;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageJob;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageOutputDataset;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageRun;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageRunEvent;
import org.openmetadata.schema.api.lineage.openlineage.OutputDatasetFacets;
import org.openmetadata.schema.api.lineage.openlineage.UnresolvedReason;
import org.openmetadata.schema.type.Column;
import org.openmetadata.schema.type.ColumnLineage;
import org.openmetadata.schema.type.EntityReference;

/** Which stored column a reported field is linked to when only the letter case differs. */
class OpenLineageColumnCaseIndependentTest {
  private static final String SOURCE = "athena.db.schema.events";
  private static final String TARGET = "athena.db.schema.users";

  @Test
  void aMixedCaseFieldReachesTheLowerCaseColumnOnBothSides() {
    List<ColumnLineage> lineage =
        map(columns(SOURCE, "useruuid"), columns(TARGET, "id"), "ID", "UserUUID");

    assertLinked(lineage, TARGET + ".id", SOURCE + ".useruuid");
  }

  @Test
  void aLowerCaseFieldReachesTheUpperCaseColumn() {
    List<ColumnLineage> lineage =
        map(columns(SOURCE, "CREATED_AT"), columns(TARGET, "CREATED"), "created", "created_at");

    assertLinked(lineage, TARGET + ".CREATED", SOURCE + ".CREATED_AT");
  }

  @Test
  void aNestedFieldReachesTheStoredChild() {
    Column payload = column(SOURCE, "payload").withChildren(columns(SOURCE + ".payload", "userid"));

    List<ColumnLineage> lineage =
        map(List.of(payload), columns(TARGET, "id"), "id", "Payload.UserId");

    assertLinked(lineage, TARGET + ".id", SOURCE + ".payload.userid");
  }

  @Test
  void everyInputOfOneOutputIsMatched() {
    List<ColumnLineage> lineage =
        map(
            columns(SOURCE, "firstname", "lastname"),
            columns(TARGET, "fullname"),
            "FullName",
            "FirstName",
            "LastName");

    assertEquals(
        List.of(SOURCE + ".firstname", SOURCE + ".lastname"),
        lineage.stream().flatMap(l -> l.getFromColumns().stream()).sorted().toList());
    assertTrue(lineage.stream().allMatch(l -> (TARGET + ".fullname").equals(l.getToColumn())));
  }

  @Test
  void anExactMatchWinsOverAnotherCase() {
    for (String field : List.of("id", "Id")) {
      List<ColumnLineage> lineage =
          map(columns(SOURCE, "id", "Id"), columns(TARGET, "id"), "id", field);

      assertLinked(lineage, TARGET + ".id", SOURCE + "." + field);
    }
  }

  @Test
  void aFieldThatFitsTwoColumnsIsLinkedToNeither() {
    List<ColumnLineage> lineage =
        map(columns(SOURCE, "id", "Id"), columns(TARGET, "key"), "key", "ID");

    List<String> sources = lineage.stream().flatMap(l -> l.getFromColumns().stream()).toList();
    assertTrue(
        sources.stream().noneMatch(List.of(SOURCE + ".id", SOURCE + ".Id")::contains),
        "ambiguous field must not be linked: " + sources);
  }

  @Test
  void anOutputFieldThatFitsTwoColumnsIsLinkedToNeither() {
    List<ColumnLineage> lineage =
        map(columns(SOURCE, "key"), columns(TARGET, "id", "Id"), "ID", "key");

    List<String> targets = lineage.stream().map(ColumnLineage::getToColumn).toList();
    assertTrue(
        targets.stream().noneMatch(List.of(TARGET + ".id", TARGET + ".Id")::contains),
        "ambiguous field must not be linked: " + targets);
  }

  private static void assertLinked(List<ColumnLineage> lineage, String to, String from) {
    assertEquals(1, lineage.size(), lineage.toString());
    assertEquals(to, lineage.getFirst().getToColumn());
    assertEquals(List.of(from), lineage.getFirst().getFromColumns());
  }

  private static List<ColumnLineage> map(
      List<Column> sourceColumns,
      List<Column> targetColumns,
      String outputField,
      String... inputFields) {
    OpenLineageInputDataset input =
        new OpenLineageInputDataset().withNamespace("ns").withName("schema.events");
    Fields fields = new Fields();
    fields.setAdditionalProperty(
        outputField,
        new ColumnLineageField()
            .withInputFields(
                Arrays.stream(inputFields)
                    .map(
                        field ->
                            new InputField()
                                .withNamespace("ns")
                                .withName("schema.events")
                                .withField(field))
                    .toList()));
    OpenLineageOutputDataset output =
        new OpenLineageOutputDataset().withNamespace("ns").withName("schema.users");
    output.setOutputFacets(
        new OutputDatasetFacets().withColumnLineage(new ColumnLineageFacet().withFields(fields)));
    OpenLineageRunEvent event =
        new OpenLineageRunEvent()
            .withEventType(EventType.COMPLETE)
            .withEventTime(Instant.now().toString())
            .withProducer(URI.create("https://example.com/producer"))
            .withRun(new OpenLineageRun().withRunId(UUID.randomUUID()))
            .withJob(new OpenLineageJob().withNamespace("ns").withName("job"))
            .withInputs(List.of(input))
            .withOutputs(List.of(output));

    OpenLineageEntityResolver resolver = mock(OpenLineageEntityResolver.class);
    EntityReference source = table(SOURCE);
    EntityReference target = table(TARGET);
    when(resolver.resolveDataset(eq(input), any()))
        .thenReturn(OpenLineageResolution.resolved(source));
    when(resolver.resolveDataset(eq(output), any()))
        .thenReturn(OpenLineageResolution.resolved(target));
    when(resolver.resolvePipeline(anyString(), anyString()))
        .thenReturn(
            OpenLineageResolution.unresolved(UnresolvedReason.PIPELINE_NOT_FOUND, "no pipeline"));
    when(resolver.storedColumns(source)).thenReturn(sourceColumns);
    when(resolver.storedColumns(target)).thenReturn(targetColumns);

    List<ColumnLineage> lineage =
        new OpenLineageMapper(resolver)
            .mapRunEvent(event, "tester")
            .lineageRequests()
            .getFirst()
            .getEdge()
            .getLineageDetails()
            .getColumnsLineage();
    return lineage == null ? List.of() : lineage;
  }

  private static List<Column> columns(String parent, String... names) {
    return Stream.of(names).map(name -> column(parent, name)).toList();
  }

  private static Column column(String parent, String name) {
    return new Column().withName(name).withFullyQualifiedName(parent + "." + name);
  }

  private static EntityReference table(String fqn) {
    return new EntityReference()
        .withId(UUID.randomUUID())
        .withType("table")
        .withFullyQualifiedName(fqn);
  }
}
