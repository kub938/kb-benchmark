/*
 *  Copyright 2026 Collate
 *  Licensed under the Apache License, Version 2.0 (the "License");
 *  you may not use this file except in compliance with the License.
 *  You may obtain a copy of the License at
 *  http://www.apache.org/licenses/LICENSE-2.0
 *
 *  Unless required by applicable law or agreed to in writing, software
 *  distributed under the License is distributed on an "AS IS" BASIS,
 *  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 *  See the License for the specific language governing permissions and
 *  limitations under the License.
 */
package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.RETURNS_DEEP_STUBS;
import static org.mockito.Mockito.doAnswer;
import static org.mockito.Mockito.doReturn;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.spy;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.UUID;
import java.util.stream.Stream;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.type.ChangeDescription;
import org.openmetadata.schema.type.Column;
import org.openmetadata.schema.type.ColumnDataType;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.FieldChange;
import org.openmetadata.schema.type.Include;
import org.openmetadata.schema.type.Relationship;
import org.openmetadata.schema.type.TableConstraint;
import org.openmetadata.schema.type.TableConstraint.ConstraintType;
import org.openmetadata.schema.type.TableConstraint.RelationshipType;
import org.openmetadata.service.Entity;
import org.openmetadata.service.exception.EntityNotFoundException;
import org.openmetadata.service.search.SearchRepository;

class TableConstraintRelationshipTypeUpdateTest {
  private static final String ORDERS = "svc.db.schema.orders";
  private static final String CUSTOMERS = "svc.db.schema.customers";
  private static final String PRODUCTS = "svc.db.schema.products";
  private static final String GHOSTS = "svc.db.schema.ghosts";

  private final UUID ordersId = UUID.randomUUID();
  private final UUID customersId = UUID.randomUUID();
  private final UUID productsId = UUID.randomUUID();

  private CollectionDAO.EntityRelationshipDAO relationshipDao;
  private SearchRepository searchRepository;
  private TableRepository repository;

  @BeforeEach
  void setUp() {
    CollectionDAO collectionDao = mock(CollectionDAO.class, RETURNS_DEEP_STUBS);
    CollectionDAO.TableDAO tableDao = mock(CollectionDAO.TableDAO.class);
    relationshipDao = mock(CollectionDAO.EntityRelationshipDAO.class);
    when(collectionDao.tableDAO()).thenReturn(tableDao);
    when(collectionDao.relationshipDAO()).thenReturn(relationshipDao);
    doAnswer(
            invocation -> {
              List<String> fqns = invocation.getArgument(0);
              return fqns.stream().flatMap(this::reference).toList();
            })
        .when(tableDao)
        .findReferencesByFqns(anyList(), any());
    searchRepository = mock(SearchRepository.class);
    Entity.setCollectionDAO(collectionDao);
    Entity.setSearchRepository(searchRepository);
    repository = spy(new TableRepository());
    stored(table(ORDERS, ordersId, "order_id", "customer_id", "product_id"));
    stored(table(CUSTOMERS, customersId, "id"));
    stored(table(PRODUCTS, productsId, "id"));
    doThrow(EntityNotFoundException.byName(GHOSTS))
        .when(repository)
        .findByName(eq(GHOSTS), any(Include.class));
  }

  @AfterEach
  void tearDown() {
    Entity.cleanup();
  }

  @Test
  void changingOnlyTheRelationshipTypeCreatesANewVersion() {
    TableRepository.TableUpdater updater =
        put(
            List.of(
                primaryKey(),
                foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE)),
            List.of(
                primaryKey(),
                foreignKey("customer_id", CUSTOMERS, RelationshipType.ONE_TO_ONE)));

    assertTrue(updater.isVersionChanged());
    assertTrue(changedFields(updater).contains("tableConstraints"));
    assertEquals(
        RelationshipType.ONE_TO_ONE, relationshipTypeOf(updater.getUpdated(), "customer_id"));
  }

  @Test
  void changingTheRelationshipTypeOfTheSecondForeignKeyCreatesANewVersion() {
    TableRepository.TableUpdater updater =
        put(
            List.of(
                foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
                foreignKey("product_id", PRODUCTS, RelationshipType.MANY_TO_ONE)),
            List.of(
                foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
                foreignKey("product_id", PRODUCTS, RelationshipType.ONE_TO_ONE)));

    assertTrue(updater.isVersionChanged());
    assertTrue(changedFields(updater).contains("tableConstraints"));
    assertEquals(
        RelationshipType.MANY_TO_ONE, relationshipTypeOf(updater.getUpdated(), "customer_id"));
    assertEquals(
        RelationshipType.ONE_TO_ONE, relationshipTypeOf(updater.getUpdated(), "product_id"));
  }

  @Test
  void puttingTheSameConstraintsKeepsTheVersion() {
    TableRepository.TableUpdater updater =
        put(
            List.of(
                primaryKey(),
                foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
                foreignKey("product_id", PRODUCTS, null)),
            List.of(
                primaryKey(),
                foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
                foreignKey("product_id", PRODUCTS, null)));

    assertFalse(updater.isVersionChanged());
    assertFalse(changedFields(updater).contains("tableConstraints"));
  }

  @Test
  void changingTheRelationshipTypeKeepsTheLinkToTheReferredTable() {
    put(
        List.of(
            foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
            foreignKey("product_id", PRODUCTS, RelationshipType.MANY_TO_ONE)),
        List.of(
            foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
            foreignKey("product_id", PRODUCTS, RelationshipType.ONE_TO_ONE)));

    assertNoLinkRemoved();
  }

  @Test
  void changingTheRelationshipTypeOfASelfReferenceKeepsTheLink() {
    put(
        List.of(foreignKey("customer_id", ORDERS, "order_id", RelationshipType.MANY_TO_ONE)),
        List.of(foreignKey("customer_id", ORDERS, "order_id", RelationshipType.ONE_TO_ONE)));

    assertNoLinkRemoved();
  }

  @Test
  void changingTheRelationshipTypeOfAKeyToAMissingTableIsStored() {
    TableRepository.TableUpdater updater =
        assertDoesNotThrow(
            () ->
                put(
                    List.of(
                        foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
                        foreignKey("product_id", GHOSTS, RelationshipType.MANY_TO_ONE)),
                    List.of(
                        foreignKey("customer_id", CUSTOMERS, RelationshipType.MANY_TO_ONE),
                        foreignKey("product_id", GHOSTS, RelationshipType.ONE_TO_ONE))));

    assertTrue(updater.isVersionChanged());
    assertEquals(
        RelationshipType.ONE_TO_ONE, relationshipTypeOf(updater.getUpdated(), "product_id"));
  }

  private TableRepository.TableUpdater put(
      List<TableConstraint> storedConstraints, List<TableConstraint> requestedConstraints) {
    TableRepository.TableUpdater updater =
        repository
        .new TableUpdater(
            ordersWith(storedConstraints),
            ordersWith(requestedConstraints),
            EntityRepository.Operation.PUT,
            null);
    updater.updateWithDeferredStore();
    return updater;
  }

  private Table ordersWith(List<TableConstraint> constraints) {
    return table(ORDERS, ordersId, "order_id", "customer_id", "product_id")
        .withTableConstraints(new ArrayList<>(constraints));
  }

  private void assertNoLinkRemoved() {
    verify(relationshipDao, never())
        .delete(
            eq(ordersId),
            eq(Entity.TABLE),
            any(UUID.class),
            eq(Entity.TABLE),
            eq(Relationship.RELATED_TO.ordinal()));
    verify(searchRepository, never()).deleteRelationshipFromSearch(any(), any());
  }

  private void stored(Table table) {
    doReturn(table)
        .when(repository)
        .findByName(eq(table.getFullyQualifiedName()), any(Include.class));
  }

  private Stream<EntityReference> reference(String fqn) {
    UUID id = null;
    if (ORDERS.equals(fqn)) {
      id = ordersId;
    } else if (CUSTOMERS.equals(fqn)) {
      id = customersId;
    } else if (PRODUCTS.equals(fqn)) {
      id = productsId;
    }
    return id == null
        ? Stream.empty()
        : Stream.of(
            new EntityReference().withId(id).withType(Entity.TABLE).withFullyQualifiedName(fqn));
  }

  private static Table table(String fqn, UUID id, String... columnNames) {
    List<Column> columns =
        new ArrayList<>(
            Arrays.stream(columnNames)
                .map(
                    name ->
                        new Column()
                            .withName(name)
                            .withDataType(ColumnDataType.INT)
                            .withFullyQualifiedName(fqn + "." + name))
                .toList());
    return new Table()
        .withId(id)
        .withName(fqn.substring(fqn.lastIndexOf('.') + 1))
        .withFullyQualifiedName(fqn)
        .withColumns(columns)
        .withVersion(0.1)
        .withUpdatedBy("admin")
        .withUpdatedAt(System.currentTimeMillis());
  }

  private static TableConstraint primaryKey() {
    return new TableConstraint()
        .withConstraintType(ConstraintType.PRIMARY_KEY)
        .withColumns(new ArrayList<>(List.of("order_id")));
  }

  private static TableConstraint foreignKey(
      String column, String referredTable, RelationshipType relationshipType) {
    return foreignKey(column, referredTable, "id", relationshipType);
  }

  private static TableConstraint foreignKey(
      String column,
      String referredTable,
      String referredColumn,
      RelationshipType relationshipType) {
    return new TableConstraint()
        .withConstraintType(ConstraintType.FOREIGN_KEY)
        .withColumns(new ArrayList<>(List.of(column)))
        .withReferredColumns(new ArrayList<>(List.of(referredTable + "." + referredColumn)))
        .withRelationshipType(relationshipType);
  }

  private static RelationshipType relationshipTypeOf(Table table, String column) {
    return table.getTableConstraints().stream()
        .filter(constraint -> constraint.getColumns().contains(column))
        .findFirst()
        .orElseThrow()
        .getRelationshipType();
  }

  private static List<String> changedFields(EntityRepository<Table>.EntityUpdater updater) {
    ChangeDescription change = updater.getUpdated().getChangeDescription();
    if (change == null) {
      return List.of();
    }
    return Stream.of(
            change.getFieldsAdded(), change.getFieldsUpdated(), change.getFieldsDeleted())
        .flatMap(List::stream)
        .map(FieldChange::getName)
        .toList();
  }
}
