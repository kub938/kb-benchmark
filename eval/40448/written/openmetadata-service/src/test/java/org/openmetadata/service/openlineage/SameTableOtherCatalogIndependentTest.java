package org.openmetadata.service.openlineage;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;

import java.net.URI;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.regex.Pattern;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.openmetadata.schema.api.lineage.openlineage.EventType;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageInputDataset;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageJob;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageOutputDataset;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageRun;
import org.openmetadata.schema.api.lineage.openlineage.OpenLineageRunEvent;
import org.openmetadata.schema.entity.data.Container;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.service.Entity;
import org.openmetadata.service.exception.EntityNotFoundException;
import org.openmetadata.service.jdbi3.EntityRepository;
import org.openmetadata.service.jdbi3.ListFilter;
import org.openmetadata.service.openlineage.OpenLineageEntityCreator.TableLocation;
import org.openmetadata.service.util.EntityUtil.Fields;

/** A whole event goes through the mapper and the resolver over a small table store. */
@SuppressWarnings("unchecked")
class SameTableOtherCatalogIndependentTest {
  private static final String NAMESPACE = "trino://trino:8080";
  private final List<String> tables = new ArrayList<>();

  @Test
  void theMissingOutputIsCreatedInItsOwnCatalog() {
    tables.add("trino.catalog_a.first_schema.table");

    assertEquals(
        List.of("trino.catalog_a.first_schema.table -> trino.catalog_b.first_schema.table"),
        edges("catalog_a.first_schema.table", "catalog_b.first_schema.table"));
  }

  @Test
  void bothTablesAreCreatedWhenNeitherExists() {
    assertEquals(
        List.of("trino.catalog_a.first_schema.table -> trino.catalog_b.first_schema.table"),
        edges("catalog_a.first_schema.table", "catalog_b.first_schema.table"));
  }

  @Test
  void otherCatalogAndTableNamesWorkTheSameWay() {
    tables.add("trino.raw.sales.orders");

    assertEquals(
        List.of("trino.raw.sales.orders -> trino.curated.sales.orders"),
        edges("raw.sales.orders", "curated.sales.orders"));
  }

  @Test
  void anExistingOutputInItsOwnCatalogIsUsed() {
    tables.add("trino.catalog_a.first_schema.table");
    tables.add("trino.catalog_b.first_schema.table");

    assertEquals(
        List.of("trino.catalog_a.first_schema.table -> trino.catalog_b.first_schema.table"),
        edges("catalog_a.first_schema.table", "catalog_b.first_schema.table"));
    assertEquals(2, tables.size(), "nothing is created");
  }

  private List<String> edges(String input, String output) {
    OpenLineageEntityCreator creator = mock(OpenLineageEntityCreator.class);
    when(creator.createTable(any(), any(), any()))
        .thenAnswer(
            call -> {
              TableLocation at = call.getArgument(0);
              String fqn =
                  String.join(".", at.service(), at.database(), at.schema(), at.table());
              tables.add(fqn);
              return OpenLineageResolution.resolved(reference(fqn));
            });
    OpenLineageEntityResolver resolver =
        new OpenLineageEntityResolver(true, "openlineage", Map.of(NAMESPACE, "trino"), creator);
    EntityRepository<Table> tableStore = mock(EntityRepository.class);
    when(tableStore.getFields(anyString())).thenReturn(mock(Fields.class));
    when(tableStore.listAll(any(Fields.class), any())).thenAnswer(c -> search(c.getArgument(1)));
    EntityRepository<Container> containerStore = mock(EntityRepository.class);
    when(containerStore.getFields(anyString())).thenReturn(mock(Fields.class));
    when(containerStore.listAll(any(Fields.class), any())).thenReturn(List.of());

    try (MockedStatic<Entity> entity = mockStatic(Entity.class)) {
      entity.when(() -> Entity.getEntityRepository(Entity.TABLE)).thenReturn(tableStore);
      entity.when(() -> Entity.getEntityRepository(Entity.CONTAINER)).thenReturn(containerStore);
      entity
          .when(() -> Entity.getEntityReferenceByName(eq(Entity.TABLE), anyString(), any()))
          .thenAnswer(
              call -> {
                String fqn = call.getArgument(1);
                if (!tables.contains(fqn)) {
                  throw EntityNotFoundException.byName(fqn);
                }
                return reference(fqn);
              });
      return new OpenLineageMapper(resolver)
          .mapRunEvent(event(input, output), "admin").lineageRequests().stream()
              .map(
                  request ->
                      request.getEdge().getFromEntity().getFullyQualifiedName()
                          + " -> "
                          + request.getEdge().getToEntity().getFullyQualifiedName())
              .toList();
    }
  }

  private List<Table> search(ListFilter filter) {
    String pattern =
        filter.getQueryParam("fqnPattern") == null
            ? filter.getQueryParam("fqnSuffix")
            : filter.getQueryParam("fqnPattern");
    if (pattern == null) {
      return List.of();
    }
    String regex =
        Arrays.stream(pattern.replace("!", "").replace("\\", "").split("%", -1))
            .map(Pattern::quote)
            .reduce((left, right) -> left + ".*" + right)
            .orElse("");
    return tables.stream()
        .filter(fqn -> fqn.matches(regex))
        .map(
            fqn ->
                new Table()
                    .withId(UUID.nameUUIDFromBytes(fqn.getBytes()))
                    .withName(fqn.substring(fqn.lastIndexOf('.') + 1))
                    .withFullyQualifiedName(fqn))
        .toList();
  }

  private static OpenLineageRunEvent event(String input, String output) {
    return new OpenLineageRunEvent()
        .withEventTime(Instant.now().toString())
        .withProducer(URI.create("https://example.org/producer"))
        .withSchemaURL(URI.create("https://openlineage.io/spec/1-0-5/OpenLineage.json"))
        .withEventType(EventType.COMPLETE)
        .withRun(new OpenLineageRun().withRunId(UUID.randomUUID()))
        .withJob(new OpenLineageJob().withNamespace("jobs").withName("copy"))
        .withInputs(
            List.of(new OpenLineageInputDataset().withNamespace(NAMESPACE).withName(input)))
        .withOutputs(
            List.of(new OpenLineageOutputDataset().withNamespace(NAMESPACE).withName(output)));
  }

  private static EntityReference reference(String fqn) {
    return new EntityReference()
        .withId(UUID.nameUUIDFromBytes(fqn.getBytes()))
        .withType(Entity.TABLE)
        .withFullyQualifiedName(fqn);
  }
}
