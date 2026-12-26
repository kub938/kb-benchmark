package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.CALLS_REAL_METHODS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;
import static org.openmetadata.common.utils.CommonUtil.listOrEmpty;

import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.function.Function;
import java.util.stream.Collectors;
import java.util.stream.Stream;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.mockito.stubbing.Answer;
import org.openmetadata.schema.entity.context.ContextMemory;
import org.openmetadata.schema.entity.context.ContextMemoryStatus;
import org.openmetadata.schema.entity.teams.User;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.service.Entity;
import org.openmetadata.service.exception.EntityNotFoundException;
import org.openmetadata.service.security.policyevaluator.SubjectContext;

/** Every user lookup answers from the same list of accounts, however the code looks a user up. */
class MemoryWithoutAdminUserIndependentTest {
  private static final User ALICE = user("alice");
  private static final User BOB = user("bob");
  private static final User ADMIN = user("admin").withIsAdmin(true);
  private ContextMemoryRepository repository;

  @BeforeEach
  void setUp() {
    CollectionDAO dao = mock(CollectionDAO.class);
    when(dao.contextMemoryDAO()).thenReturn(mock(CollectionDAO.ContextMemoryDAO.class));
    when(dao.relationshipDAO()).thenReturn(mock(CollectionDAO.EntityRelationshipDAO.class));
    Entity.setCollectionDAO(dao);
    Entity.setEntityRelationshipRepository(new EntityRelationshipRepository(dao));
    repository = new ContextMemoryRepository();
  }

  @AfterEach
  void tearDown() {
    Entity.cleanup();
  }

  @Test
  void aMemoryWrittenBySystemAdminIsPreparedWhenNoSuchUserExists() {
    assertDoesNotThrow(() -> ownersAfterCreate(memory("admin"), ALICE));
  }

  @Test
  void aMemoryWrittenByAUserBelongsToThatUser() {
    assertEquals(List.of("alice"), ownersAfterCreate(memory("alice"), ALICE, BOB));
  }

  @Test
  void aMemoryWrittenByAnExistingAdminBelongsToAdmin() {
    assertEquals(List.of("admin"), ownersAfterCreate(memory("admin"), ADMIN, ALICE));
  }

  @Test
  void theOwnerThatWasSetIsKeptWithoutAnAdminUser() {
    ContextMemory memory =
        memory("admin").withOwners(List.of(BOB.getEntityReference()));

    assertEquals(List.of("bob"), ownersAfterCreate(memory, ALICE, BOB));
  }

  private List<String> ownersAfterCreate(ContextMemory memory, User... accounts) {
    Map<String, User> byName =
        Stream.of(accounts).collect(Collectors.toMap(User::getName, Function.identity()));
    try (MockedStatic<Entity> entity = mockStatic(Entity.class, userStore(byName));
        MockedStatic<SubjectContext> subjects = mockStatic(SubjectContext.class, subject(byName))) {
      repository.prepare(memory, false);
    }
    return listOrEmpty(memory.getOwners()).stream().map(EntityReference::getName).toList();
  }

  private static Answer<Object> userStore(Map<String, User> accounts) {
    return call -> {
      Object[] arguments = call.getArguments();
      String method = call.getMethod().getName();
      boolean isLookup =
          arguments.length >= 2
              && Entity.USER.equals(arguments[0])
              && arguments[1] instanceof String
              && (method.startsWith("getEntity") || method.startsWith("findEntity"));
      if (!isLookup) {
        return CALLS_REAL_METHODS.answer(call);
      }
      User user = accounts.get((String) arguments[1]);
      Object answer = null;
      if (user != null) {
        answer =
            call.getMethod().getReturnType() == EntityReference.class
                ? user.getEntityReference()
                : user;
      } else if (!method.endsWith("OrNull")) {
        throw EntityNotFoundException.byName((String) arguments[1]);
      }
      return answer;
    };
  }

  private static Answer<Object> subject(Map<String, User> accounts) {
    return call -> {
      if (!call.getMethod().getName().equals("getSubjectContext")) {
        return CALLS_REAL_METHODS.answer(call);
      }
      User user = accounts.get((String) call.getArgument(0));
      if (user == null) {
        throw EntityNotFoundException.byName(call.getArgument(0));
      }
      return new SubjectContext(user, null);
    };
  }

  private static ContextMemory memory(String writer) {
    return new ContextMemory()
        .withId(UUID.randomUUID())
        .withName("memory-" + UUID.randomUUID())
        .withQuestion("Which column holds the order total?")
        .withAnswer("orders.amount_usd")
        .withUpdatedBy(writer)
        .withUpdatedAt(1_760_000_000_000L)
        .withEntityStatus(ContextMemoryStatus.UNPROCESSED);
  }

  private static User user(String name) {
    return new User().withId(UUID.randomUUID()).withName(name).withFullyQualifiedName(name);
  }
}
