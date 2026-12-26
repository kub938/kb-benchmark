package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyInt;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.CALLS_REAL_METHODS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.UUID;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.type.ChangeDescription;
import org.openmetadata.schema.type.Column;
import org.openmetadata.schema.type.ColumnDataType;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.TableConstraint;
import org.openmetadata.schema.type.TableConstraint.RelationshipType;
import org.openmetadata.service.Entity;

/** A change of only the relationship type of a foreign key is a change of the table. */
class ForeignKeyRelationshipTypeIndependentTest {
  private static final UUID CHILD = UUID.randomUUID();
  private CollectionDAO.EntityRelationshipDAO relationships;
  private TableRepository repository;

  @BeforeEach
  void setUp() {
    CollectionDAO dao = mock(CollectionDAO.class);
    relationships = mock(CollectionDAO.EntityRelationshipDAO.class);
    when(dao.tableDAO()).thenReturn(mock(CollectionDAO.TableDAO.class));
    when(dao.relationshipDAO()).thenReturn(relationships);
    Entity.setCollectionDAO(dao);
    repository = new TableRepository();
  }

  @AfterEach
  void tearDown() {
    Entity.cleanup();
  }

  @Test
  void changingOnlyTheRelationshipTypeIsRecorded() {
    ChangeDescription change =
        update(
            List.of(foreignKey("parent_id", "parent", RelationshipType.MANY_TO_ONE)),
            List.of(foreignKey("parent_id", "parent", RelationshipType.ONE_TO_ONE)));

    assertTrue(changes(change) > 0, "the new relationship type must be stored as a change");
  }

  @Test
  void changingTheSecondOfTwoForeignKeysIsRecorded() {
    ChangeDescription change =
        update(
            List.of(
                foreignKey("parent_id", "parent", RelationshipType.MANY_TO_ONE),
                foreignKey("region_id", "region", RelationshipType.MANY_TO_ONE)),
            List.of(
                foreignKey("parent_id", "parent", RelationshipType.MANY_TO_ONE),
                foreignKey("region_id", "region", RelationshipType.MANY_TO_MANY)));

    assertTrue(changes(change) > 0);
  }

  @Test
  void theLinkToTheReferredTableIsKept() {
    update(
        List.of(foreignKey("parent_id", "parent", RelationshipType.MANY_TO_ONE)),
        List.of(foreignKey("parent_id", "parent", RelationshipType.ONE_TO_ONE)));

    verify(relationships, never()).delete(any(), anyString(), any(), anyString(), anyInt());
  }

  @Test
  void theSameConstraintIsNoChange() {
    ChangeDescription change =
        update(
            List.of(foreignKey("parent_id", "parent", RelationshipType.MANY_TO_ONE)),
            List.of(foreignKey("parent_id", "parent", RelationshipType.MANY_TO_ONE)));

    assertEquals(0, changes(change));
  }

  private ChangeDescription update(List<TableConstraint> before, List<TableConstraint> after) {
    try (MockedStatic<Entity> entity = mockStatic(Entity.class, CALLS_REAL_METHODS)) {
      entity
          .when(() -> Entity.getEntityReferenceByName(eq(Entity.TABLE), anyString(), any()))
          .thenAnswer(
              call ->
                  new EntityReference()
                      .withId(UUID.nameUUIDFromBytes(call.getArgument(1, String.class).getBytes()))
                      .withType(Entity.TABLE)
                      .withFullyQualifiedName(call.getArgument(1)));
      TableRepository.TableUpdater updater =
          repository
          .new TableUpdater(table(before), table(after), EntityRepository.Operation.PUT, null);
      updater.setPatchedFields(Set.of("tableConstraints"));
      updater.changeDescription = new ChangeDescription();
      updater.entitySpecificUpdate(false);
      return updater.changeDescription;
    }
  }

  private static int changes(ChangeDescription change) {
    return change.getFieldsAdded().size()
        + change.getFieldsUpdated().size()
        + change.getFieldsDeleted().size();
  }

  private static Table table(List<TableConstraint> constraints) {
    return new Table()
        .withId(CHILD)
        .withName("child")
        .withFullyQualifiedName("svc.db.sch.child")
        .withUpdatedBy("admin")
        .withColumns(
            new ArrayList<>(
                List.of(
                    new Column().withName("parent_id").withDataType(ColumnDataType.BIGINT),
                    new Column().withName("region_id").withDataType(ColumnDataType.BIGINT))))
        .withTableConstraints(new ArrayList<>(constraints));
  }

  private static TableConstraint foreignKey(String column, String table, RelationshipType type) {
    return new TableConstraint()
        .withConstraintType(TableConstraint.ConstraintType.FOREIGN_KEY)
        .withColumns(new ArrayList<>(List.of(column)))
        .withReferredColumns(new ArrayList<>(List.of("svc.db.sch." + table + ".id")))
        .withRelationshipType(type);
  }
}
