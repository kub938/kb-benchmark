/*
 *  Copyright 2021 Collate
 *  Licensed under the Apache License, Version 2.0 (the "License");
 *  you may not use this file except in compliance with the License.
 *  You may obtain a copy of the License at
 *  http://www.apache.org/licenses/LICENSE-2.0
 *  Unless required by applicable law or agreed to in writing, software
 *  distributed under the License is distributed on an "AS IS" BASIS,
 *  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 *  See the License for the specific language governing permissions and
 *  limitations under the License.
 */

package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doAnswer;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import jakarta.ws.rs.core.UriInfo;
import java.lang.reflect.Field;
import java.net.URI;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Stream;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.mockito.Mockito;
import org.openmetadata.schema.entity.classification.Classification;
import org.openmetadata.schema.entity.data.Glossary;
import org.openmetadata.schema.tests.TestCase;
import org.openmetadata.schema.tests.type.TestCaseDimensionResult;
import org.openmetadata.schema.tests.type.TestCaseResult;
import org.openmetadata.schema.tests.type.TestCaseStatus;
import org.openmetadata.schema.type.ChangeDescription;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.FieldChange;
import org.openmetadata.schema.type.Include;
import org.openmetadata.schema.type.TagLabel;
import org.openmetadata.schema.utils.JsonUtils;
import org.openmetadata.service.Entity;
import org.openmetadata.service.search.SearchRepository;
import org.openmetadata.service.util.EntityUtil.Fields;
import org.openmetadata.service.util.FullyQualifiedName;

/**
 * Saving a result of a column test case whose table tag and column term tag belong to the same
 * mutually exclusive classification. The real test case updater runs; only storage is replaced.
 */
class TestCaseResultStatusSyncTest {

  private static final String TABLE_FQN = "service.database.schema.table";
  private static final String FQN = TABLE_FQN + ".amount.not_null";

  private static final List<TagLabel> INHERITED_TAGS =
      List.of(
          label("PII.None", TagLabel.TagSource.CLASSIFICATION),
          label("Data Security.Internal", TagLabel.TagSource.CLASSIFICATION),
          label("Business.Plain", TagLabel.TagSource.GLOSSARY),
          label("Business.Secret", TagLabel.TagSource.GLOSSARY));

  private MockedStatic<Entity> entity;
  private CollectionDAO.TagUsageDAO tagUsageDAO;
  private CollectionDAO.TestCaseResultTimeSeriesDAO resultDAO;
  private TestCaseResultRepository repository;

  private TestCase row;
  private TestCase written;
  private TestCase indexed;
  private TestCaseResult newestResult;

  @BeforeEach
  void setUp() throws ReflectiveOperationException {
    CollectionDAO dao = mock(CollectionDAO.class, Mockito.RETURNS_DEEP_STUBS);
    tagUsageDAO = mock(CollectionDAO.TagUsageDAO.class);
    resultDAO = mock(CollectionDAO.TestCaseResultTimeSeriesDAO.class);
    when(dao.tagUsageDAO()).thenReturn(tagUsageDAO);
    when(dao.testCaseResultTimeSeriesDao()).thenReturn(resultDAO);
    when(tagUsageDAO.getDerivedTagsBatch(anyList()))
        .thenReturn(
            Map.of(
                FullyQualifiedName.buildHash("Business.Secret"),
                List.of(
                    label("Data Security.Confidential", TagLabel.TagSource.CLASSIFICATION)
                        .withLabelType(TagLabel.LabelType.DERIVED))));

    row = storedTestCase();

    entity = Mockito.mockStatic(Entity.class);
    entity.when(Entity::getCollectionDAO).thenReturn(dao);
    entity.when(Entity::getSearchRepository).thenReturn(mock(SearchRepository.class));
    entity.when(() -> Entity.getEntityFields(TestCase.class)).thenCallRealMethod();
    entity.when(() -> Entity.getEntityFields(TestCaseResult.class)).thenCallRealMethod();
    entity.when(() -> Entity.getEntityFields(TestCaseDimensionResult.class)).thenCallRealMethod();
    entity
        .when(() -> Entity.getEntityByName(eq(Entity.TEST_CASE), eq(FQN), anyString(), any()))
        .thenAnswer(invocation -> read(invocation.getArgument(2)));
    entity
        .when(
            () ->
                Entity.getEntityByName(
                    eq(Entity.CLASSIFICATION), eq("Data Security"), anyString(), any()))
        .thenReturn(new Classification().withMutuallyExclusive(true));
    entity
        .when(() -> Entity.getEntityByName(eq(Entity.GLOSSARY), eq("Business"), anyString(), any()))
        .thenReturn(new Glossary().withMutuallyExclusive(false));
    entity
        .when(
            () ->
                Entity.getEntityReferenceByName(eq(Entity.TABLE), eq(TABLE_FQN), any(Include.class)))
        .thenReturn(reference(Entity.TABLE, TABLE_FQN));

    TestCaseRepository testCaseRepository = new InMemoryTestCaseRepository();
    repository = Mockito.spy(new TestCaseResultRepository());
    Field field = TestCaseResultRepository.class.getDeclaredField("testCaseRepository");
    field.setAccessible(true);
    field.set(repository, testCaseRepository);
    doAnswer(invocation -> newestResult).when(repository).getLatestRecord(FQN);
  }

  @AfterEach
  void tearDown() {
    entity.close();
  }

  @Test
  void savingAResultUpdatesStatusDespiteConflictingInheritedTags() {
    newestResult = result(20, TestCaseStatus.Success);

    assertDoesNotThrow(() -> addResult(newestResult));

    assertNotNull(written, "the test case was not updated");
    assertEquals(TestCaseStatus.Success, written.getTestCaseStatus());
    assertNotNull(indexed, "the test case was not reindexed");
    assertEquals(TestCaseStatus.Success, indexed.getTestCaseStatus());
    assertEquals(20L, indexed.getTestCaseResult().getTimestamp());
  }

  @Test
  void savingAResultLeavesTestCaseTagsAlone() {
    newestResult = result(20, TestCaseStatus.Success);

    assertDoesNotThrow(() -> addResult(newestResult));

    assertTrue(
        Mockito.mockingDetails(tagUsageDAO).getInvocations().stream()
            .allMatch(call -> call.getMethod().getName().startsWith("get")),
        "no tag may be added or removed");
    assertNotNull(written, "the test case was not updated");
    ChangeDescription change = written.getChangeDescription();
    if (change != null) {
      assertTrue(
          Stream.of(change.getFieldsAdded(), change.getFieldsUpdated(), change.getFieldsDeleted())
              .flatMap(List::stream)
              .map(FieldChange::getName)
              .noneMatch(Entity.FIELD_TAGS::equals),
          "tags must not appear in the change description");
    }
  }

  @Test
  void editingAResultResyncsStatusDespiteConflictingInheritedTags() {
    row.setTestCaseStatus(TestCaseStatus.Success);
    newestResult = result(20, TestCaseStatus.Aborted);

    assertDoesNotThrow(() -> repository.postUpdate(newestResult));

    assertNotNull(written, "the test case was not updated");
    assertEquals(TestCaseStatus.Aborted, written.getTestCaseStatus());
  }

  @Test
  void deletingTheNewestResultFallsBackToTheRemainingOne() {
    row.setTestCaseStatus(TestCaseStatus.Aborted);
    TestCaseResult deleted = result(20, TestCaseStatus.Aborted);
    newestResult = result(10, TestCaseStatus.Success);
    when(resultDAO.getExtensionAtTimestamp(
            FQN, TestCaseResultRepository.TESTCASE_RESULT_EXTENSION, 20L))
        .thenReturn(JsonUtils.pojoToJson(deleted));

    assertDoesNotThrow(() -> repository.deleteTestCaseResult(FQN, 20L));

    assertNotNull(written, "the test case was not updated");
    assertEquals(TestCaseStatus.Success, written.getTestCaseStatus());
  }

  @Test
  void reindexedTestCaseKeepsItsInheritedTags() {
    newestResult = result(20, TestCaseStatus.Success);

    assertDoesNotThrow(() -> addResult(newestResult));

    assertNotNull(indexed, "the test case was not reindexed");
    assertEquals(
        INHERITED_TAGS.stream().map(TagLabel::getTagFQN).sorted().toList(),
        indexed.getTags().stream().map(TagLabel::getTagFQN).sorted().toList());
  }

  @Test
  void anOlderResultDoesNotReplaceTheNewestStatus() {
    row.setTestCaseStatus(TestCaseStatus.Success);
    newestResult = result(20, TestCaseStatus.Success);

    assertDoesNotThrow(() -> addResult(result(10, TestCaseStatus.Failed)));

    assertNull(written);
    assertNull(indexed);
    assertEquals(TestCaseStatus.Success, row.getTestCaseStatus());
  }

  private void addResult(TestCaseResult testCaseResult) {
    UriInfo uriInfo = mock(UriInfo.class);
    when(uriInfo.getRequestUri()).thenReturn(URI.create("http://localhost/testCaseResults"));
    repository.addTestCaseResult("admin", uriInfo, FQN, testCaseResult);
  }

  /** Tags are on the returned test case only when asked for, as on the real read path. */
  private TestCase read(String fields) {
    TestCase testCase = JsonUtils.deepCopy(row, TestCase.class);
    if (fields.contains(Entity.FIELD_TAGS) || "*".equals(fields)) {
      testCase.setTags(inheritedTags());
    }
    return testCase;
  }

  private void saveRow(TestCase testCase) {
    written = JsonUtils.deepCopy(testCase, TestCase.class);
    row = JsonUtils.deepCopy(testCase, TestCase.class);
    row.setTestCaseResult(null);
    row.setTags(null);
  }

  private static List<TagLabel> inheritedTags() {
    return new ArrayList<>(
        INHERITED_TAGS.stream().map(tag -> JsonUtils.deepCopy(tag, TagLabel.class)).toList());
  }

  private static TestCase storedTestCase() {
    return new TestCase()
        .withId(UUID.randomUUID())
        .withName("not_null")
        .withFullyQualifiedName(FQN)
        .withEntityLink("<#E::table::" + TABLE_FQN + "::columns::amount>")
        .withTestSuite(reference(Entity.TEST_SUITE, TABLE_FQN + ".testSuite"))
        .withTestDefinition(reference(Entity.TEST_DEFINITION, "columnValuesToBeNotNull"))
        .withTestCaseStatus(TestCaseStatus.Failed)
        .withVersion(0.1)
        .withUpdatedBy("admin")
        .withUpdatedAt(1L);
  }

  private static TestCaseResult result(long timestamp, TestCaseStatus status) {
    return new TestCaseResult()
        .withId(UUID.randomUUID())
        .withTestCaseFQN(FQN)
        .withTimestamp(timestamp)
        .withTestCaseStatus(status);
  }

  private static TagLabel label(String fqn, TagLabel.TagSource source) {
    return new TagLabel()
        .withTagFQN(fqn)
        .withSource(source)
        .withLabelType(TagLabel.LabelType.MANUAL)
        .withState(TagLabel.State.CONFIRMED);
  }

  private static EntityReference reference(String type, String fqn) {
    return new EntityReference()
        .withId(UUID.nameUUIDFromBytes(fqn.getBytes()))
        .withType(type)
        .withName(fqn)
        .withFullyQualifiedName(fqn);
  }

  private class InMemoryTestCaseRepository extends TestCaseRepository {
    @Override
    protected void flushInOneTransaction(List<TestCase> entities, Runnable work) {
      work.run();
    }

    @Override
    public void storeEntity(TestCase test, boolean update) {
      saveRow(test);
    }

    @Override
    protected void storeEntityWithVersion(
        TestCase test, boolean update, Double expectedVersion, Long expectedUpdatedAt) {
      saveRow(test);
    }

    @Override
    public void setInheritedFields(TestCase test, Fields fields) {
      if (fields.contains(Entity.FIELD_TAGS)) {
        test.setTags(inheritedTags());
      }
    }

    @Override
    public void postUpdate(TestCase original, TestCase updated) {
      indexed = JsonUtils.deepCopy(updated, TestCase.class);
    }
  }
}
