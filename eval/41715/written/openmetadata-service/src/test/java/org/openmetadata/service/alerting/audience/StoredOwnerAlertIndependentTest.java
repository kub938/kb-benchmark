package org.openmetadata.service.alerting.audience;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.RETURNS_DEFAULTS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;

import java.util.Arrays;
import java.util.List;
import java.util.Set;
import java.util.UUID;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.mockito.stubbing.Answer;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.entity.events.SubscriptionDestination;
import org.openmetadata.schema.entity.events.SubscriptionDestination.SubscriptionType;
import org.openmetadata.schema.entity.teams.User;
import org.openmetadata.schema.type.ChangeEvent;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.EventType;
import org.openmetadata.schema.utils.JsonUtils;
import org.openmetadata.service.Entity;
import org.openmetadata.service.alerting.channel.Channels;
import org.openmetadata.service.jdbi3.EntityRepository;

/**
 * Whichever lookup the code uses, the store answers with the same table, so this only fixes who is
 * notified and not how the owners are read.
 */
class StoredOwnerAlertIndependentTest {
  private static final UUID TABLE_ID = UUID.randomUUID();
  private static final String TABLE_FQN = "svc.db.sch.orders";
  private static final User ANNA = user("anna");
  private static final User BEN = user("ben");
  private static final User CARL = user("carl");

  private final OwnerRecipientResolver owners =
      new OwnerRecipientResolver(new UserRecipientResolver(), new TeamRecipientResolver());

  @Test
  void theStoredOwnerIsNotifiedWhenTheEventCarriesNone() {
    assertEquals(Set.of(ANNA.getEmail()), notified(table(null), List.of(ANNA)));
  }

  @Test
  void anEmptyOwnerListInTheEventCountsAsNone() {
    assertEquals(Set.of(ANNA.getEmail()), notified(table(List.of()), List.of(ANNA)));
  }

  @Test
  void everyStoredOwnerIsNotified() {
    assertEquals(
        Set.of(ANNA.getEmail(), BEN.getEmail()), notified(table(null), List.of(ANNA, BEN)));
  }

  @Test
  void theOwnerInTheEventIsUsedWhenThereIsOne() {
    assertEquals(
        Set.of(CARL.getEmail()), notified(table(List.of(ref(CARL))), List.of(ANNA, BEN)));
  }

  @Test
  void nobodyIsNotifiedWhenTheStoredTableHasNoOwner() {
    assertEquals(Set.of(), notified(table(null), List.of()));
  }

  private Set<String> notified(Table inEvent, List<User> storedOwners) {
    ChangeEvent event =
        new ChangeEvent()
            .withId(UUID.randomUUID())
            .withEventType(EventType.ENTITY_UPDATED)
            .withEntityType(Entity.TABLE)
            .withEntityId(TABLE_ID)
            .withEntityFullyQualifiedName(TABLE_FQN)
            .withEntity(JsonUtils.pojoToJson(inEvent));
    List<EntityReference> ownerRefs =
        storedOwners.stream().map(StoredOwnerAlertIndependentTest::ref).toList();
    try (MockedStatic<Entity> ignored = mockStatic(Entity.class, store(ownerRefs))) {
      return owners.resolve(event, null, email(), directory()).found().stream()
          .map(EmailRecipient.class::cast)
          .map(EmailRecipient::getEmail)
          .collect(Collectors.toSet());
    }
  }

  private static Answer<Object> store(List<EntityReference> owners) {
    Table stored = table(owners);
    Answer<Object> repositoryAnswer =
        call -> {
          Class<?> type = call.getMethod().getReturnType();
          Object answer = RETURNS_DEFAULTS.answer(call);
          if (call.getMethod().getName().startsWith("isSupports")) {
            answer = true;
          } else if (call.getMethod().getName().equals("getOwners")) {
            answer = owners;
          } else if (type != Object.class && type.isAssignableFrom(Table.class)) {
            answer = stored;
          }
          return answer;
        };
    EntityRepository<?> repository = mock(EntityRepository.class, repositoryAnswer);
    return call -> {
      String method = call.getMethod().getName();
      List<Object> arguments =
          Arrays.stream(call.getArguments())
              .map(a -> a instanceof EntityReference r ? r.getId() : a)
              .toList();
      Object answer = RETURNS_DEFAULTS.answer(call);
      if (method.equals("getEntityClassFromType")) {
        answer = Table.class;
      } else if (method.equals("getEntityRepository")) {
        answer = repository;
      } else if (method.equals("getOwners")) {
        answer = owners;
      } else if (method.equals("entityHasField") || method.startsWith("supports")) {
        answer = true;
      } else if (method.startsWith("getEntity") && !method.contains("Reference")) {
        if (arguments.contains(TABLE_ID) || arguments.contains(TABLE_FQN)) {
          answer = stored;
        } else {
          for (User user : List.of(ANNA, BEN, CARL)) {
            if (arguments.contains(user.getId()) || arguments.contains(user.getName())) {
              answer = user;
            }
          }
        }
      }
      return answer;
    };
  }

  private static Table table(List<EntityReference> owners) {
    return new Table()
        .withId(TABLE_ID)
        .withName("orders")
        .withFullyQualifiedName(TABLE_FQN)
        .withOwners(owners);
  }

  private static User user(String name) {
    return new User()
        .withId(UUID.randomUUID())
        .withName(name)
        .withEmail(name + "@example.com")
        .withIsBot(false);
  }

  private static EntityReference ref(User user) {
    return new EntityReference()
        .withId(user.getId())
        .withType(Entity.USER)
        .withName(user.getName());
  }

  private static SubscriptionDestination email() {
    return new SubscriptionDestination().withType(SubscriptionType.EMAIL);
  }

  private static AddressDirectory directory() {
    return Channels.required(email()).directory();
  }
}
