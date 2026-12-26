package org.openmetadata.service.security.policyevaluator;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.CALLS_REAL_METHODS;
import static org.mockito.Mockito.RETURNS_DEFAULTS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;

import jakarta.ws.rs.core.SecurityContext;
import java.security.Principal;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.openmetadata.schema.entity.policies.Policy;
import org.openmetadata.schema.entity.policies.accessControl.Rule;
import org.openmetadata.schema.entity.teams.User;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.MetadataOperation;
import org.openmetadata.service.Entity;
import org.openmetadata.service.jdbi3.PolicyRepository;
import org.openmetadata.service.jdbi3.RoleRepository;
import org.openmetadata.service.jdbi3.TeamRepository;
import org.openmetadata.service.jdbi3.UserRepository;
import org.openmetadata.service.resources.permissions.PermissionsResource;
import org.openmetadata.service.security.AuthorizationException;
import org.openmetadata.service.security.DefaultAuthorizer;
import org.openmetadata.service.security.policyevaluator.SubjectContext.PolicyContext;
import org.openmetadata.service.util.EntityUtil;

/** GET /v1/permissions/policies?ids= : every policy named must be one the caller may view. */
@SuppressWarnings({"unchecked", "rawtypes"})
class PoliciesPermissionIndependentTest {
  private static final User ALICE = new User().withId(UUID.randomUUID()).withName("alice");
  private final Policy mine = policy(ALICE.getId(), "alice");
  private final Policy alsoMine = policy(ALICE.getId(), "alice");
  private final Policy theirs = policy(UUID.randomUUID(), "bob");

  @Test
  void aForbiddenPolicyAfterAnAllowedOneIsRefused() {
    assertThrows(AuthorizationException.class, () -> request(mine, theirs));
  }

  @Test
  void aForbiddenPolicyAtTheEndOfALongerListIsRefused() {
    assertThrows(AuthorizationException.class, () -> request(mine, alsoMine, theirs));
  }

  @Test
  void aForbiddenPolicyBeforeAnAllowedOneIsRefused() {
    assertThrows(AuthorizationException.class, () -> request(theirs, mine));
  }

  @Test
  void aForbiddenPolicyAloneIsRefused() {
    assertThrows(AuthorizationException.class, () -> request(theirs));
  }

  @Test
  void allowedPoliciesAreReturned() {
    assertDoesNotThrow(() -> request(mine, alsoMine));
  }

  private void request(Policy... policies) {
    PolicyRepository repository =
        mock(
            PolicyRepository.class,
            call -> {
              for (Object argument : call.getArguments()) {
                for (Policy policy : policies) {
                  if (policy.getId().equals(argument)
                      && call.getMethod().getReturnType().isAssignableFrom(Policy.class)) {
                    return policy;
                  }
                }
              }
              return RETURNS_DEFAULTS.answer(call);
            });
    when(repository.getEntityType()).thenReturn(Entity.POLICY);
    when(repository.getFields(any(String.class))).thenReturn(EntityUtil.Fields.EMPTY_FIELDS);
    UserRepository users = mock(UserRepository.class);
    TeamRepository teams = mock(TeamRepository.class);
    RoleRepository roles = mock(RoleRepository.class);
    SecurityContext caller = mock(SecurityContext.class);
    Principal principal = () -> "alice";
    when(caller.getUserPrincipal()).thenReturn(principal);

    try (MockedStatic<Entity> entity = mockStatic(Entity.class, CALLS_REAL_METHODS);
        MockedStatic<SubjectCache> subjects = mockStatic(SubjectCache.class);
        MockedStatic<EntityUtil> references = mockStatic(EntityUtil.class, CALLS_REAL_METHODS);
        MockedStatic<PolicyEvaluator> evaluator =
            mockStatic(PolicyEvaluator.class, CALLS_REAL_METHODS)) {
      entity.when(() -> Entity.getEntityRepository(Entity.POLICY)).thenReturn(repository);
      entity.when(() -> Entity.getEntityRepository(Entity.USER)).thenReturn(users);
      entity.when(() -> Entity.getEntityRepository(Entity.TEAM)).thenReturn(teams);
      entity.when(() -> Entity.getEntityRepository(Entity.ROLE)).thenReturn(roles);
      subjects.when(() -> SubjectCache.getUserContext("alice")).thenReturn(ALICE);
      subjects.when(() -> SubjectCache.getPolicies("alice")).thenReturn(policies());
      subjects.when(() -> SubjectCache.getVisitedTeams("alice")).thenReturn(new ArrayList<>());
      references
          .when(() -> EntityUtil.populateEntityReferencesById(anyList(), eq(Entity.POLICY)))
          .thenReturn(List.of());
      evaluator
          .when(() -> PolicyEvaluator.listPermission(any(List.class)))
          .thenReturn(new ArrayList<>());

      new PermissionsResource(new DefaultAuthorizer())
          .getPermissionForPolicies(
              caller, Arrays.stream(policies).map(Policy::getId).toList());
    }
  }

  private static List<PolicyContext> policies() {
    CompiledRule allow = new CompiledRule(rule("view", Rule.Effect.ALLOW));
    CompiledRule deny =
        new CompiledRule(rule("not-mine", Rule.Effect.DENY).withCondition("!isOwner()"));
    return new ArrayList<>(
        List.of(new PolicyContext(Entity.ROLE, "role", "role", "policy", List.of(allow, deny))));
  }

  private static Rule rule(String name, Rule.Effect effect) {
    return new Rule()
        .withName(name)
        .withResources(List.of(Entity.POLICY))
        .withOperations(List.of(MetadataOperation.VIEW_ALL))
        .withEffect(effect);
  }

  private static Policy policy(UUID ownerId, String owner) {
    UUID id = UUID.randomUUID();
    return new Policy()
        .withId(id)
        .withName("policy-" + id)
        .withFullyQualifiedName("policy-" + id)
        .withOwners(
            List.of(
                new EntityReference()
                    .withId(ownerId)
                    .withType(Entity.USER)
                    .withName(owner)
                    .withFullyQualifiedName(owner)));
  }
}
