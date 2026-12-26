package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyBoolean;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doReturn;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;
import static org.openmetadata.common.utils.CommonUtil.listOrEmpty;

import java.lang.reflect.Field;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.mockito.MockedStatic;
import org.mockito.Mockito;
import org.openmetadata.schema.tests.TestCase;
import org.openmetadata.schema.tests.type.TestCaseResult;
import org.openmetadata.schema.tests.type.TestCaseStatus;
import org.openmetadata.schema.type.TagLabel;
import org.openmetadata.schema.type.TagLabel.LabelType;
import org.openmetadata.schema.type.TagLabel.TagSource;
import org.openmetadata.service.Entity;
import org.openmetadata.service.jdbi3.TestCaseResultRepository.OperationType;

/**
 * Storing a result updates the test case with a comparison of fields. Tags inherited from the
 * table and the column must stay out of it: either they are not loaded or they are not compared.
 */
@SuppressWarnings({"unchecked", "rawtypes"})
class TestResultLeavesTagsAloneIndependentTest {
  private static final String FQN = "svc.db.sch.orders.status.not_null";
  private final TestCaseRepository testCases = mock(TestCaseRepository.class);
  private final List<TestCase[]> writes = new ArrayList<>();
  private final EntityRepository.EntityUpdater updater =
      mock(
          EntityRepository.EntityUpdater.class,
          call ->
              List.of("setPatchedFields", "shouldCompare").contains(call.getMethod().getName())
                  ? call.callRealMethod()
                  : Mockito.RETURNS_DEFAULTS.answer(call));

  @ParameterizedTest
  @ValueSource(booleans = {true, false})
  void tagsAreNotComparedWhenAResultIsStored(boolean optimistic) throws Exception {
    store(TestCaseStatus.Success, optimistic);

    TestCase[] write = writes.getFirst();
    boolean carriesTags =
        !listOrEmpty(write[0].getTags()).isEmpty() || !listOrEmpty(write[1].getTags()).isEmpty();
    assertFalse(
        carriesTags && updater.shouldCompare("tags"), "inherited tags would be validated again");
  }

  @Test
  void theResultAndTheStatusAreStillStored() throws Exception {
    store(TestCaseStatus.Failed, true);

    TestCase updated = writes.getFirst()[1];
    assertEquals(TestCaseStatus.Failed, updated.getTestCaseStatus());
    assertEquals(20L, updated.getTestCaseResult().getTimestamp());
    assertTrue(updater.shouldCompare("testCaseStatus"));
    assertTrue(updater.shouldCompare("testCaseResult"));
  }

  private void store(TestCaseStatus status, boolean optimistic) throws Exception {
    TestCaseResultRepository results =
        mock(TestCaseResultRepository.class, Mockito.CALLS_REAL_METHODS);
    Field field = TestCaseResultRepository.class.getDeclaredField("testCaseRepository");
    field.setAccessible(true);
    field.set(results, testCases);
    when(testCases.getUpdater(any(), any(), any(), any(), anyBoolean()))
        .thenAnswer(
            call -> {
              writes.add(new TestCase[] {call.getArgument(0), call.getArgument(1)});
              return updater;
            });
    TestCaseResult latest =
        new TestCaseResult()
            .withTestCaseFQN(FQN)
            .withTimestamp(20L)
            .withTestCaseStatus(status);
    doReturn(latest).when(results).getLatestRecord(FQN);

    try (MockedStatic<Entity> entity = mockStatic(Entity.class)) {
      entity
          .when(() -> Entity.getEntityByName(anyString(), anyString(), anyString(), any()))
          .thenAnswer(call -> stored(call.getArgument(2)));
      results.syncTestCaseStatus(latest, OperationType.CREATE, optimistic);
    }
  }

  private static TestCase stored(String fields) {
    TestCase testCase =
        new TestCase()
            .withId(UUID.randomUUID())
            .withName("not_null")
            .withFullyQualifiedName(FQN);
    if (Arrays.asList(fields.split(",")).contains("tags")) {
      testCase.setTags(
          List.of(
              new TagLabel()
                  .withTagFQN("Data Security.Internal")
                  .withSource(TagSource.CLASSIFICATION)
                  .withLabelType(LabelType.DERIVED),
              new TagLabel()
                  .withTagFQN("Glossary.Customer")
                  .withSource(TagSource.GLOSSARY)
                  .withLabelType(LabelType.DERIVED)));
    }
    return testCase;
  }
}
