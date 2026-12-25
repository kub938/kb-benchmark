package org.openmetadata.service.security.policyevaluator;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.mockito.Mockito;
import org.openmetadata.schema.EntityInterface;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.entity.policies.accessControl.Rule;
import org.openmetadata.schema.entity.teams.User;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.MetadataOperation;
import org.openmetadata.service.Entity;
import org.openmetadata.service.jdbi3.EntityRepository;
import org.openmetadata.service.jdbi3.UserRepository;
import org.openmetadata.service.security.policyevaluator.PermissionEvaluationDebugInfo.PolicyEvaluationStep;
import org.openmetadata.service.util.EntityUtil;

/** The debugger has to reach the decision enforcement reaches for a table another team owns. */
@SuppressWarnings("unchecked")
class PermissionDebugOwnerTeamIndependentTest {
  private static final String FQN = "service.db.schema.orders";
  private final EntityReference governance = team("governance");
  private final EntityReference finance = team("finance");
  private final User alice = new User().withId(UUID.randomUUID()).withName("alice");

  @Test
  void aDenyRuleOfTheOwningTeamDeniesAndIsShown() {
    PermissionEvaluationDebugInfo info =
        evaluate(
            table(List.of(governance)),
            false,
            List.of(userAllow()),
            Map.of(governance, List.of(teamDeny("governance", MetadataOperation.VIEW_BASIC))));

    assertDeniedBy(info, "governance");
  }

  @Test
  void theSameHoldsWhenTheTableIsNamedByFqn() {
    PermissionEvaluationDebugInfo info =
        evaluate(
            table(List.of(governance)),
            true,
            List.of(userAllow()),
            Map.of(governance, List.of(teamDeny("governance", MetadataOperation.VIEW_BASIC))));

    assertDeniedBy(info, "governance");
  }

  @Test
  void anyOfSeveralOwningTeamsCanDeny() {
    PermissionEvaluationDebugInfo info =
        evaluate(
            table(List.of(finance, governance)),
            false,
            List.of(userAllow()),
            Map.of(governance, List.of(teamDeny("governance", MetadataOperation.VIEW_BASIC))));

    assertDeniedBy(info, "governance");
  }

  @Test
  void anAllowRuleOfTheOwningTeamDoesNotAllowANonMember() {
    PermissionEvaluationDebugInfo info =
        evaluate(
            table(List.of(governance)),
            false,
            List.of(),
            Map.of(
                governance,
                List.of(
                    context(
                        Entity.TEAM,
                        "governance",
                        rule("team-allow", Rule.Effect.ALLOW, MetadataOperation.VIEW_ALL)))));

    assertFalse(info.isAllowed());
    assertEquals("DENIED", info.getFinalDecision());
    assertTrue(
        info.getEvaluationSteps().stream()
            .noneMatch(step -> step.isMatched() && "team-allow".equals(step.getRule())));
  }

  @Test
  void aDenyRuleForAnotherOperationLeavesTheRequestAllowed() {
    PermissionEvaluationDebugInfo info =
        evaluate(
            table(List.of(governance)),
            false,
            List.of(userAllow()),
            Map.of(governance, List.of(teamDeny("governance", MetadataOperation.DELETE))));

    assertTrue(info.isAllowed());
    assertEquals("ALLOWED", info.getFinalDecision());
  }

  @Test
  void aTableWithoutOwnersKeepsTheUsersDecision() {
    PermissionEvaluationDebugInfo info =
        evaluate(table(null), false, List.of(userAllow()), Map.of());

    assertTrue(info.isAllowed());
    assertEquals(1, info.getEvaluationSteps().size());
  }

  @Test
  void aCheckWithoutAResourceKeepsTheUsersDecision() {
    PermissionEvaluationDebugInfo info = evaluate(null, false, List.of(userAllow()), Map.of());

    assertTrue(info.isAllowed());
    assertEquals(1, info.getEvaluationSteps().size());
  }

  private static void assertDeniedBy(PermissionEvaluationDebugInfo info, String team) {
    assertFalse(info.isAllowed());
    assertEquals("DENIED", info.getFinalDecision());
    List<PolicyEvaluationStep> denials =
        info.getEvaluationSteps().stream()
            .filter(step -> step.isMatched() && "team-deny".equals(step.getRule()))
            .toList();
    assertFalse(denials.isEmpty(), "the owning team's deny rule must be listed");
    assertEquals(team, denials.getFirst().getSourceEntity().getName());
    assertTrue(info.getSummary().getDenyRules() > 0);
  }

  private PermissionEvaluationDebugInfo evaluate(
      Table table,
      boolean byName,
      List<SubjectContext.PolicyContext> userPolicies,
      Map<EntityReference, List<SubjectContext.PolicyContext>> teamPolicies) {
    UserRepository users = mock(UserRepository.class);
    EntityRepository<EntityInterface<?>> tables = mock(EntityRepository.class);
    when(users.getFields(anyString())).thenReturn(EntityUtil.Fields.EMPTY_FIELDS);
    when(tables.getFields(anyString())).thenReturn(EntityUtil.Fields.EMPTY_FIELDS);
    when(tables.getEntityType()).thenReturn(Entity.TABLE);
    when(users.getByName(any(), eq("alice"), any())).thenReturn(alice);
    if (table != null) {
      Mockito.<EntityInterface<?>>when(tables.get(any(), eq(table.getId()), any()))
          .thenReturn(table);
      Mockito.<EntityInterface<?>>when(tables.getByName(any(), eq(FQN), any())).thenReturn(table);
    }
    try (MockedStatic<Entity> entity = mockStatic(Entity.class);
        MockedStatic<SubjectCache> cache = mockStatic(SubjectCache.class)) {
      entity.when(() -> Entity.getEntityRepository(Entity.USER)).thenReturn(users);
      entity.when(() -> Entity.getEntityRepository(Entity.TABLE)).thenReturn(tables);
      cache.when(() -> SubjectCache.getPolicies("alice")).thenReturn(userPolicies);
      cache.when(() -> SubjectCache.getVisitedTeams("alice")).thenReturn(new ArrayList<>());
      cache
          .when(() -> SubjectCache.getTeamPoliciesForResource(any(), any()))
          .thenAnswer(
              call ->
                  teamPolicies.entrySet().stream()
                      .filter(entry -> entry.getKey().getId().equals(call.getArgument(0)))
                      .flatMap(entry -> entry.getValue().stream())
                      .toList());
      String resource = table == null ? null : byName ? FQN : table.getId().toString();
      return new PermissionDebugService()
          .debugPermissionEvaluation(
              "alice", Entity.TABLE, resource, MetadataOperation.VIEW_BASIC);
    }
  }

  private static SubjectContext.PolicyContext userAllow() {
    return context(
        Entity.USER, "alice", rule("user-allow", Rule.Effect.ALLOW, MetadataOperation.VIEW_ALL));
  }

  private static SubjectContext.PolicyContext teamDeny(String team, MetadataOperation operation) {
    return context(Entity.TEAM, team, rule("team-deny", Rule.Effect.DENY, operation));
  }

  private static SubjectContext.PolicyContext context(String type, String name, Rule rule) {
    return new SubjectContext.PolicyContext(
        type, name, null, name + "-policy", List.of(new CompiledRule(rule)));
  }

  private static Rule rule(String name, Rule.Effect effect, MetadataOperation operation) {
    return new Rule()
        .withName(name)
        .withEffect(effect)
        .withOperations(List.of(operation))
        .withResources(List.of(Entity.TABLE));
  }

  private static EntityReference team(String name) {
    return new EntityReference().withType(Entity.TEAM).withId(UUID.randomUUID()).withName(name);
  }

  private static Table table(List<EntityReference> owners) {
    return new Table()
        .withId(UUID.randomUUID())
        .withName("orders")
        .withFullyQualifiedName(FQN)
        .withOwners(owners);
  }
}
