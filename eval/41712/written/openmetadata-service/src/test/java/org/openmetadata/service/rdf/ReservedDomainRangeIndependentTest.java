package org.openmetadata.service.rdf;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.net.URI;
import java.util.Arrays;
import java.util.List;
import java.util.Set;
import java.util.UUID;
import java.util.stream.Collectors;
import org.apache.jena.rdf.model.Model;
import org.apache.jena.rdf.model.ModelFactory;
import org.apache.jena.rdf.model.Resource;
import org.apache.jena.vocabulary.OWL2;
import org.apache.jena.vocabulary.RDF;
import org.apache.jena.vocabulary.RDFS;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.openmetadata.schema.entity.data.RelationshipType;
import org.openmetadata.schema.type.SemanticReference;

/** Built-in vocabulary never becomes a class of the export, and the rest of the export stays. */
class ReservedDomainRangeIndependentTest {
  private static final String PREDICATE = "https://example.org/independent/worksFor";
  private static final String PERSON = "https://example.org/cls/Person";
  private static final String COMPANY = "https://example.org/cls/Company";
  private static final String INTEGER = "http://www.w3.org/2001/XMLSchema#integer";

  @ParameterizedTest
  @ValueSource(
      strings = {
        "http://www.w3.org/2001/XMLSchema#string",
        "http://www.w3.org/2001/XMLSchema#dateTime",
        "http://www.w3.org/2000/01/rdf-schema#Literal",
        "http://www.w3.org/1999/02/22-rdf-syntax-ns#Property",
        "http://www.w3.org/2002/07/owl#Class"
      })
  void aReservedIriIsLeftOutOfDomainAndRange(String reserved) {
    Model model = export(refs(reserved), refs(reserved));

    assertFalse(model.contains(property(model), RDFS.domain));
    assertFalse(model.contains(property(model), RDFS.range));
    assertFalse(model.contains(model.createResource(reserved), RDF.type, OWL2.Class));
    assertEquals(List.of(), OwlApiProjection.dlViolations(OwlApiProjection.parse(model)));
  }

  @Test
  void theOtherReferencesOfTheSameTypeAreKept() {
    Model model = export(refs(INTEGER, PERSON), refs(COMPANY, INTEGER));

    assertTrue(model.contains(property(model), RDFS.domain, model.createResource(PERSON)));
    assertTrue(model.contains(property(model), RDFS.range, model.createResource(COMPANY)));
    assertEquals(1, model.listObjectsOfProperty(property(model), RDFS.domain).toList().size());
    assertEquals(1, model.listObjectsOfProperty(property(model), RDFS.range).toList().size());
  }

  @Test
  void anExportWithoutReservedIrisIsUnchanged() {
    Model model = export(refs(PERSON), refs(COMPANY));

    assertTrue(model.contains(property(model), RDF.type, OWL2.ObjectProperty));
    assertTrue(model.contains(property(model), RDFS.label));
    assertTrue(model.contains(model.createResource(PERSON), RDF.type, OWL2.Class));
    assertTrue(model.contains(property(model), RDFS.range, model.createResource(COMPANY)));
  }

  private static Model export(Set<SemanticReference> domain, Set<SemanticReference> range) {
    RelationshipType type =
        new RelationshipType()
            .withId(UUID.randomUUID())
            .withName("worksFor")
            .withFullyQualifiedName("worksFor")
            .withDisplayName("works for")
            .withRdfPredicate(URI.create(PREDICATE))
            .withIri(URI.create(PREDICATE))
            .withDomain(domain)
            .withRange(range)
            .withCharacteristics(Set.of());
    Model model = ModelFactory.createDefaultModel();
    new RelationshipTypeRdfWriter(List.of(type)).write(model, type);
    return model;
  }

  private static Resource property(Model model) {
    return model.createResource(PREDICATE);
  }

  private static Set<SemanticReference> refs(String... iris) {
    return Arrays.stream(iris)
        .map(iri -> new SemanticReference().withIri(URI.create(iri)))
        .collect(Collectors.toSet());
  }
}
