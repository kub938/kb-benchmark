/*
 *  Copyright 2026 Collate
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

package org.openmetadata.service.resources.permissions;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyBoolean;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;
import static org.openmetadata.schema.type.MetadataOperation.DELETE;
import static org.openmetadata.schema.type.MetadataOperation.EDIT_ALL;
import static org.openmetadata.schema.type.MetadataOperation.VIEW_ALL;

import jakarta.ws.rs.core.SecurityContext;
import java.security.Principal;
import java.util.List;
import java.util.Set;
import java.util.UUID;
import java.util.stream.Collectors;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.openmetadata.schema.entity.policies.Policy;
import org.openmetadata.schema.entity.policies.accessControl.Rule;
import org.openmetadata.schema.entity.teams.User;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.Include;
import org.openmetadata.schema.type.MetadataOperation;
import org.openmetadata.schema.type.Permission;
import org.openmetadata.schema.type.ResourceDescriptor;
import org.openmetadata.schema.type.ResourcePermission;
import org.openmetadata.schema.utils.ResultList;
import org.openmetadata.service.Entity;
import org.openmetadata.service.ResourceRegistry;
import org.openmetadata.service.jdbi3.PolicyRepository;
import org.openmetadata.service.security.AuthorizationException;
import org.openmetadata.service.security.DefaultAuthorizer;
import org.openmetadata.service.security.policyevaluator.CompiledRule;
import org.openmetadata.service.security.policyevaluator.SubjectContext;
import org.openmetadata.service.security.policyevaluator.SubjectContext.PolicyContext;
import org.openmetadata.service.util.EntityUtil;
import org.openmetadata.service.util.EntityUtil.Fields;
import org.openmetadata.service.util.EntityUtil.RelationIncludes;

class PermissionsResourceTest {
  private static final String USER_NAME = "analyst";

  private final Policy policyA = policy("policyA", VIEW_ALL, EDIT_ALL);
  private final Policy policyB =
      policy("policyB", DELETE)
          .withOwners(
              List.of(
                  new EntityReference()
                      .withId(UUID.randomUUID())
                      .withType(Entity.USER)
                      .withName("someoneElse")));

  private MockedStatic<Entity> entity;
  private MockedStatic<EntityUtil> entityUtil;
  private MockedStatic<SubjectContext> subjectContexts;
  private MockedStatic<ResourceRegistry> resourceRegistry;

  @BeforeEach
  void setUp() {
    PolicyRepository repository = mock(PolicyRepository.class);
    when(repository.getEntityType()).thenReturn(Entity.POLICY);
    when(repository.getFields(anyString())).thenReturn(new Fields(Set.of()));
    when(repository.get(
            any(), any(UUID.class), any(), any(RelationIncludes.class), anyBoolean()))
        .thenAnswer(invocation -> policyById(invocation.getArgument(1)));

    entity = mockStatic(Entity.class);
    entity.when(() -> Entity.getEntityRepository(Entity.POLICY)).thenReturn(repository);
    for (Policy policy : List.of(policyA, policyB)) {
      entity
          .when(
              () ->
                  Entity.getEntity(Entity.POLICY, policy.getId(), "rules", Include.NON_DELETED))
          .thenReturn(policy);
    }

    entityUtil = mockStatic(EntityUtil.class);
    entityUtil
        .when(() -> EntityUtil.populateEntityReferencesById(any(), eq(Entity.POLICY)))
        .thenAnswer(
            invocation -> {
              List<UUID> ids = invocation.getArgument(0);
              return ids.stream().map(this::referenceTo).collect(Collectors.toList());
            });

    resourceRegistry = mockStatic(ResourceRegistry.class);
    resourceRegistry
        .when(ResourceRegistry::listResourceDescriptors)
        .thenReturn(
            List.of(
                new ResourceDescriptor()
                    .withName(Entity.POLICY)
                    .withOperations(List.of(VIEW_ALL, EDIT_ALL, DELETE))));

    subjectContexts = mockStatic(SubjectContext.class);
  }

  @AfterEach
  void tearDown() {
    subjectContexts.close();
    resourceRegistry.close();
    entityUtil.close();
    entity.close();
  }

  @Test
  void deniedPolicyAfterAllowedPolicyIsRefused() {
    signInWithRules(allowView(null), denyViewOfOwnedPolicies());

    assertThrows(AuthorizationException.class, () -> permissionsFor(policyA, policyB));
  }

  @Test
  void deniedPolicyBeforeAllowedPolicyIsRefused() {
    signInWithRules(allowView(null), denyViewOfOwnedPolicies());

    assertThrows(AuthorizationException.class, () -> permissionsFor(policyB, policyA));
  }

  @Test
  void policyWithoutAllowRuleAfterAllowedPolicyIsRefused() {
    signInWithRules(allowView("noOwner()"));

    assertThrows(AuthorizationException.class, () -> permissionsFor(policyA, policyB));
  }

  @Test
  void permissionsOfAllViewablePoliciesAreReturned() {
    signInWithRules(allowView(null));

    ResultList<ResourcePermission> result =
        assertDoesNotThrow(() -> permissionsFor(policyA, policyB));

    Set<MetadataOperation> allowed =
        result.getData().stream()
            .flatMap(resource -> resource.getPermissions().stream())
            .filter(permission -> permission.getAccess() == Permission.Access.ALLOW)
            .map(Permission::getOperation)
            .collect(Collectors.toSet());
    assertEquals(Set.of(VIEW_ALL, EDIT_ALL, DELETE), allowed);
  }

  private ResultList<ResourcePermission> permissionsFor(Policy... policies) {
    Principal principal = mock(Principal.class);
    when(principal.getName()).thenReturn(USER_NAME);
    SecurityContext securityContext = mock(SecurityContext.class);
    when(securityContext.getUserPrincipal()).thenReturn(principal);

    return new PermissionsResource(new DefaultAuthorizer())
        .getPermissionForPolicies(
            securityContext, List.of(policies).stream().map(Policy::getId).toList());
  }

  private void signInWithRules(Rule... rules) {
    PolicyContext policyContext = mock(PolicyContext.class);
    when(policyContext.getRules())
        .thenReturn(List.of(rules).stream().map(CompiledRule::new).toList());
    SubjectContext subject = mock(SubjectContext.class);
    when(subject.user()).thenReturn(new User().withId(UUID.randomUUID()).withName(USER_NAME));
    when(subject.getPolicies(any()))
        .thenAnswer(invocation -> List.of(policyContext).iterator());
    subjectContexts
        .when(() -> SubjectContext.getSubjectContext(USER_NAME))
        .thenReturn(subject);
  }

  private static Rule allowView(String condition) {
    return rule("allowView", Rule.Effect.ALLOW, VIEW_ALL).withCondition(condition);
  }

  private static Rule denyViewOfOwnedPolicies() {
    return rule("denyOwned", Rule.Effect.DENY, VIEW_ALL).withCondition("!noOwner()");
  }

  private static Rule rule(String name, Rule.Effect effect, MetadataOperation... operations) {
    return new Rule()
        .withName(name)
        .withEffect(effect)
        .withResources(List.of(Entity.POLICY))
        .withOperations(List.of(operations));
  }

  private static Policy policy(String name, MetadataOperation... operations) {
    return new Policy()
        .withId(UUID.randomUUID())
        .withName(name)
        .withRules(List.of(rule(name + "Rule", Rule.Effect.ALLOW, operations)));
  }

  private Policy policyById(UUID id) {
    return policyA.getId().equals(id) ? policyA : policyB;
  }

  private EntityReference referenceTo(UUID id) {
    return new EntityReference()
        .withId(id)
        .withType(Entity.POLICY)
        .withName(policyById(id).getName());
  }
}
