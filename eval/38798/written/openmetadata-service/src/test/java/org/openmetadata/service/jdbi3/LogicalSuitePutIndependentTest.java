package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.util.List;
import java.util.UUID;
import java.util.stream.Stream;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.openmetadata.schema.tests.TestSuite;
import org.openmetadata.schema.type.ChangeDescription;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.FieldChange;
import org.openmetadata.service.Entity;

/** A PUT of a logical suite carries no test list, so it says nothing about the tests. */
class LogicalSuitePutIndependentTest {
  private static final UUID SUITE = UUID.randomUUID();
  private TestSuiteRepository repository;

  @BeforeEach
  void setUp() {
    CollectionDAO dao = mock(CollectionDAO.class);
    when(dao.testSuiteDAO()).thenReturn(mock(CollectionDAO.TestSuiteDAO.class));
    Entity.setCollectionDAO(dao);
    repository = new TestSuiteRepository();
  }

  @AfterEach
  void tearDown() {
    Entity.cleanup();
  }

  @Test
  void aPutOfASuiteWithTestsRecordsNoChangeOfTests() {
    assertEquals(
        List.of(), changed(suite().withTests(tests(1)), suite(), EntityRepository.Operation.PUT));
  }

  @Test
  void aPutOfALargeSuiteRecordsNoChangeOfTests() {
    assertEquals(
        List.of(), changed(suite().withTests(tests(300)), suite(), EntityRepository.Operation.PUT));
  }

  @Test
  void aPutThatChangesTheDescriptionRecordsNoChangeOfTests() {
    assertTrue(
        !changed(
                suite().withTests(tests(3)),
                suite().withDescription("new"),
                EntityRepository.Operation.PUT)
            .contains("tests"));
  }

  @Test
  void aPatchThatRemovesATestIsStillRecorded() {
    List<EntityReference> tests = tests(2);

    assertEquals(
        List.of("tests"),
        changed(
            suite().withTests(tests),
            suite().withTests(tests.subList(0, 1)),
            EntityRepository.Operation.PATCH));
  }

  private List<String> changed(
      TestSuite original, TestSuite updated, EntityRepository.Operation operation) {
    TestSuiteRepository.TestSuiteUpdater updater =
        repository.new TestSuiteUpdater(original, updated, operation);
    updater.changeDescription = new ChangeDescription();
    updater.entitySpecificUpdate(false);
    ChangeDescription change = updater.changeDescription;
    return Stream.of(change.getFieldsAdded(), change.getFieldsUpdated(), change.getFieldsDeleted())
        .flatMap(List::stream)
        .map(FieldChange::getName)
        .distinct()
        .toList();
  }

  private static List<EntityReference> tests(int count) {
    return Stream.generate(
            () -> new EntityReference().withId(UUID.randomUUID()).withType(Entity.TEST_CASE))
        .limit(count)
        .toList();
  }

  private static TestSuite suite() {
    return new TestSuite().withId(SUITE).withName("logical").withUpdatedBy("admin");
  }
}
