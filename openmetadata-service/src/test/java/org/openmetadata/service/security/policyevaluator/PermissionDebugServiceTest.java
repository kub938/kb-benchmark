package org.openmetadata.service.security.policyevaluator;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertIterableEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.ArgumentMatchers.isNull;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.List;
import java.util.Map;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.mockito.Mockito;
import org.openmetadata.schema.EntityInterface;
import org.openmetadata.schema.api.teams.CreateTeam.TeamType;
import org.openmetadata.schema.entity.data.Glossary;
import org.openmetadata.schema.entity.data.GlossaryTerm;
import org.openmetadata.schema.entity.data.Table;
import org.openmetadata.schema.entity.policies.Policy;
import org.openmetadata.schema.entity.policies.accessControl.Rule;
import org.openmetadata.schema.entity.teams.Role;
import org.openmetadata.schema.entity.teams.Team;
import org.openmetadata.schema.entity.teams.User;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.MetadataOperation;
import org.openmetadata.service.Entity;
import org.openmetadata.service.jdbi3.EntityRepository;
import org.openmetadata.service.jdbi3.PolicyRepository;
import org.openmetadata.service.jdbi3.RoleRepository;
import org.openmetadata.service.jdbi3.TeamRepository;
import org.openmetadata.service.jdbi3.UserRepository;
import org.openmetadata.service.security.policyevaluator.PermissionDebugInfo.TeamPermission;
import org.openmetadata.service.security.policyevaluator.PermissionEvaluationDebugInfo.PolicyEvaluationStep;
import org.openmetadata.service.util.EntityUtil;

@SuppressWarnings("unchecked")
class PermissionDebugServiceTest {

  @Test
  void debugUserPermissionsByNameBuildsRoleTeamAndInheritedSummaries() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);

    stubFields(userRepository, teamRepository, roleRepository, policyRepository);

    Policy mixedPolicy =
        policy(
            "mixed-policy",
            rule(
                "allow-view",
                Rule.Effect.ALLOW,
                List.of(MetadataOperation.VIEW_BASIC),
                List.of(Entity.TABLE),
                null),
            rule(
                "deny-delete",
                Rule.Effect.DENY,
                List.of(MetadataOperation.DELETE),
                List.of(Entity.TABLE),
                null));
    Policy editPolicy =
        policy(
            "edit-policy",
            rule(
                "allow-edit",
                Rule.Effect.ALLOW,
                List.of(MetadataOperation.EDIT_ALL),
                List.of(Entity.TABLE),
                null));
    Policy createPolicy =
        policy(
            "create-policy",
            rule(
                "allow-create",
                Rule.Effect.ALLOW,
                List.of(MetadataOperation.CREATE),
                List.of(Entity.TABLE),
                null));
    Policy viewAllPolicy =
        policy(
            "view-all-policy",
            rule(
                "allow-view-all",
                Rule.Effect.ALLOW,
                List.of(MetadataOperation.VIEW_ALL),
                List.of(Entity.TABLE),
                null));

    Role analystRole = role("analyst", mixedPolicy);
    Role editorRole = role("editor", editPolicy);
    Role parentRole = role("parent-role", viewAllPolicy);

    Team parentTeam =
        team("parent-team", TeamType.DEPARTMENT, List.of(parentRole), List.of(), List.of());
    Team childTeam =
        team(
            "child-team",
            TeamType.GROUP,
            List.of(editorRole),
            List.of(createPolicy),
            List.of(parentTeam));

    User user =
        new User()
            .withId(UUID.randomUUID())
            .withName("alice")
            .withRoles(List.of(analystRole.getEntityReference()))
            .withTeams(List.of(childTeam.getEntityReference()))
            .withIsAdmin(true)
            .withDomains(
                List.of(
                    new EntityReference()
                        .withType(Entity.DOMAIN)
                        .withId(UUID.randomUUID())
                        .withName("Engineering")
                        .withFullyQualifiedName("Engineering")));

    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);
    stubById(teamRepository, Map.of(childTeam.getId(), childTeam, parentTeam.getId(), parentTeam));
    stubById(
        roleRepository,
        Map.of(
            analystRole.getId(),
            analystRole,
            editorRole.getId(),
            editorRole,
            parentRole.getId(),
            parentRole));
    stubById(
        policyRepository,
        Map.of(
            mixedPolicy.getId(),
            mixedPolicy,
            editPolicy.getId(),
            editPolicy,
            createPolicy.getId(),
            createPolicy,
            viewAllPolicy.getId(),
            viewAllPolicy));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class)) {
      stubRepositories(
          entityMock, userRepository, teamRepository, roleRepository, policyRepository);

      PermissionDebugInfo debugInfo =
          new PermissionDebugService().debugUserPermissionsByName("alice");

      assertEquals("alice", debugInfo.getUser().getName());
      assertEquals(1, debugInfo.getDirectRoles().size());
      assertEquals("analyst", debugInfo.getDirectRoles().get(0).getRole().getName());
      assertEquals("MIXED", debugInfo.getDirectRoles().get(0).getPolicies().get(0).getEffect());
      assertIterableEquals(
          List.of("allow", "deny"),
          debugInfo.getDirectRoles().get(0).getPolicies().get(0).getRules().stream()
              .map(PermissionDebugInfo.RuleInfo::getEffect)
              .toList());

      assertEquals(2, debugInfo.getTeamPermissions().size());
      TeamPermission directTeam = debugInfo.getTeamPermissions().get(0);
      TeamPermission inheritedTeam = debugInfo.getTeamPermissions().get(1);
      assertEquals("child-team", directTeam.getTeam().getName());
      assertEquals(0, directTeam.getHierarchyLevel());
      assertIterableEquals(
          List.of("child-team", "parent-team"),
          directTeam.getTeamHierarchy().stream().map(EntityReference::getName).toList());
      assertEquals("parent-team", inheritedTeam.getTeam().getName());
      assertEquals(1, inheritedTeam.getHierarchyLevel());

      assertEquals(2, debugInfo.getInheritedPermissions().size());
      assertEquals("ADMIN", debugInfo.getInheritedPermissions().get(0).getPermissionType());
      assertEquals("DOMAIN_ACCESS", debugInfo.getInheritedPermissions().get(1).getPermissionType());

      assertEquals(1, debugInfo.getSummary().getDirectRoles());
      assertEquals(3, debugInfo.getSummary().getTotalRoles());
      assertEquals(2, debugInfo.getSummary().getInheritedRoles());
      assertEquals(4, debugInfo.getSummary().getTotalPolicies());
      assertEquals(5, debugInfo.getSummary().getTotalRules());
      assertEquals(2, debugInfo.getSummary().getTeamCount());
      assertEquals(1, debugInfo.getSummary().getMaxHierarchyDepth());
      assertTrue(
          debugInfo
              .getSummary()
              .getEffectiveOperations()
              .contains(MetadataOperation.VIEW_BASIC.value()));
      assertTrue(
          debugInfo
              .getSummary()
              .getEffectiveOperations()
              .contains(MetadataOperation.EDIT_ALL.value()));
      assertTrue(
          debugInfo
              .getSummary()
              .getEffectiveOperations()
              .contains(MetadataOperation.VIEW_ALL.value()));
      assertTrue(
          debugInfo.getSummary().getDeniedOperations().contains(MetadataOperation.DELETE.value()));
    }
  }

  @Test
  void debugUserPermissionsProcessesAncestorReachedThroughMultipleParentsOnce() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);

    stubFields(userRepository, teamRepository, roleRepository, policyRepository);

    Team top = team("top", TeamType.DEPARTMENT, List.of(), List.of(), List.of());
    Team left = team("left", TeamType.DEPARTMENT, List.of(), List.of(), List.of(top));
    Team right = team("right", TeamType.DEPARTMENT, List.of(), List.of(), List.of(top));
    Team group = team("group", TeamType.GROUP, List.of(), List.of(), List.of(left, right));

    User user =
        new User()
            .withId(UUID.randomUUID())
            .withName("bob")
            .withTeams(List.of(group.getEntityReference()));

    when(userRepository.getByName(isNull(), eq("bob"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);
    stubById(
        teamRepository,
        Map.of(group.getId(), group, left.getId(), left, right.getId(), right, top.getId(), top));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class)) {
      stubRepositories(
          entityMock, userRepository, teamRepository, roleRepository, policyRepository);

      PermissionDebugInfo debugInfo =
          new PermissionDebugService().debugUserPermissionsByName("bob");

      assertIterableEquals(
          List.of("group", "left", "top", "right"),
          debugInfo.getTeamPermissions().stream().map(t -> t.getTeam().getName()).toList());
    }
  }

  @Test
  void debugShowsWildcardAllowDoesNotGrantSparql() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);
    EntityRepository<EntityInterface<?>> rdfRepository = mock(EntityRepository.class);

    stubFields(userRepository, teamRepository, roleRepository, policyRepository);
    User user = new User().withId(UUID.randomUUID()).withName("alice");
    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);

    SubjectContext.PolicyContext wildcardContext =
        new SubjectContext.PolicyContext(
            Entity.USER,
            "alice",
            "analyst",
            "wildcard-policy",
            List.of(
                compiledRule(
                    "allow-all",
                    Rule.Effect.ALLOW,
                    List.of(MetadataOperation.ALL),
                    List.of("All"),
                    null)));
    SubjectContext.PolicyContext grantContext =
        new SubjectContext.PolicyContext(
            Entity.USER,
            "alice",
            "analyst",
            "grant-policy",
            List.of(
                compiledRule(
                    "allow-sparql",
                    Rule.Effect.ALLOW,
                    List.of(MetadataOperation.EXECUTE_SPARQL_QUERY),
                    List.of("rdf"),
                    null)));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock, userRepository, teamRepository, roleRepository, policyRepository);
      entityMock.when(() -> Entity.getEntityRepository("rdf")).thenReturn(rdfRepository);
      subjectCacheMock
          .when(() -> SubjectCache.getPolicies("alice"))
          .thenReturn(List.of(wildcardContext, grantContext));

      PermissionEvaluationDebugInfo debugInfo =
          new PermissionDebugService()
              .debugPermissionEvaluation(
                  "alice", "rdf", null, MetadataOperation.EXECUTE_SPARQL_QUERY);

      assertTrue(debugInfo.isAllowed());
      assertEquals("ALLOWED", debugInfo.getFinalDecision());
      assertEquals(2, debugInfo.getEvaluationSteps().size());
      PolicyEvaluationStep wildcardStep = debugInfo.getEvaluationSteps().get(0);
      PolicyEvaluationStep grantStep = debugInfo.getEvaluationSteps().get(1);
      assertFalse(wildcardStep.isMatched(), "All/All allow must not match the sparql operation");
      assertTrue(grantStep.isMatched());
    }
  }

  @Test
  void debugShowsWildcardDenyDoesNotApplyToImpersonate() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);

    stubFields(userRepository, teamRepository, roleRepository, policyRepository);
    User user = new User().withId(UUID.randomUUID()).withName("alice");
    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);

    SubjectContext.PolicyContext denyContext =
        new SubjectContext.PolicyContext(
            Entity.USER,
            "alice",
            "analyst",
            "deny-policy",
            List.of(
                compiledRule(
                    "deny-all",
                    Rule.Effect.DENY,
                    List.of(MetadataOperation.ALL),
                    List.of("All"),
                    null)));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock, userRepository, teamRepository, roleRepository, policyRepository);
      subjectCacheMock
          .when(() -> SubjectCache.getPolicies("alice"))
          .thenReturn(List.of(denyContext));

      PermissionEvaluationDebugInfo debugInfo =
          new PermissionDebugService()
              .debugPermissionEvaluation("alice", Entity.USER, null, MetadataOperation.IMPERSONATE);

      assertEquals(1, debugInfo.getEvaluationSteps().size());
      assertFalse(
          debugInfo.getEvaluationSteps().getFirst().isMatched(),
          "Wildcard denies keep not applying to Impersonate");
    }
  }

  @Test
  void debugPermissionEvaluationPrefersDenyRulesOverAllows() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);
    EntityRepository<EntityInterface<?>> resourceRepository = mock(EntityRepository.class);

    stubFields(
        userRepository, teamRepository, roleRepository, policyRepository, resourceRepository);
    when(resourceRepository.getEntityType()).thenReturn(Entity.TABLE);

    User user = new User().withId(UUID.randomUUID()).withName("alice");
    EntityReference ownerRef =
        new EntityReference().withType(Entity.USER).withId(user.getId()).withName(user.getName());
    Table table =
        new Table()
            .withId(UUID.randomUUID())
            .withName("sales")
            .withFullyQualifiedName("service.db.sales")
            .withOwners(List.of(ownerRef));

    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);
    Mockito.<EntityInterface<?>>when(
            resourceRepository.get(isNull(), eq(table.getId()), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(table);

    SubjectContext.PolicyContext allowContext =
        new SubjectContext.PolicyContext(
            Entity.USER,
            "alice",
            "analyst",
            "allow-policy",
            List.of(
                compiledRule(
                    "allow-view-all",
                    Rule.Effect.ALLOW,
                    List.of(MetadataOperation.VIEW_ALL),
                    List.of(Entity.TABLE),
                    null)));
    SubjectContext.PolicyContext denyContext =
        new SubjectContext.PolicyContext(
            Entity.TEAM,
            "governance",
            null,
            "deny-policy",
            List.of(
                compiledRule(
                    "deny-view",
                    Rule.Effect.DENY,
                    List.of(MetadataOperation.VIEW_BASIC),
                    List.of(Entity.TABLE),
                    null)));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock,
          userRepository,
          teamRepository,
          roleRepository,
          policyRepository,
          resourceRepository);
      subjectCacheMock
          .when(() -> SubjectCache.getPolicies("alice"))
          .thenReturn(List.of(allowContext, denyContext));

      PermissionEvaluationDebugInfo debugInfo =
          new PermissionDebugService()
              .debugPermissionEvaluation(
                  "alice", Entity.TABLE, table.getId().toString(), MetadataOperation.VIEW_BASIC);

      assertFalse(debugInfo.isAllowed());
      assertEquals("DENIED", debugInfo.getFinalDecision());
      assertEquals(2, debugInfo.getEvaluationSteps().size());
      assertEquals(2, debugInfo.getSummary().getTotalPoliciesEvaluated());
      assertEquals(2, debugInfo.getSummary().getTotalRulesEvaluated());
      assertEquals(2, debugInfo.getSummary().getMatchingRules());
      assertEquals(1, debugInfo.getSummary().getAllowRules());
      assertEquals(1, debugInfo.getSummary().getDenyRules());
      assertTrue(
          debugInfo
              .getSummary()
              .getReasonsForDecision()
              .contains("Denied by explicit DENY rule(s)"));

      PolicyEvaluationStep allowStep = debugInfo.getEvaluationSteps().get(0);
      PolicyEvaluationStep denyStep = debugInfo.getEvaluationSteps().get(1);
      assertEquals("DIRECT_ROLE", allowStep.getSource());
      assertEquals("analyst", allowStep.getSourceEntity().getName());
      assertEquals("allow", allowStep.getEffect());
      assertTrue(allowStep.isMatched());
      assertEquals("TEAM_POLICY", denyStep.getSource());
      assertEquals("governance", denyStep.getSourceEntity().getName());
      assertEquals("deny", denyStep.getEffect());
      assertTrue(denyStep.isMatched());
    }
  }

  @Test
  void debugPermissionEvaluationUsesFqnLookupAndEvaluatesOwnerConditions() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);
    EntityRepository<EntityInterface<?>> resourceRepository = mock(EntityRepository.class);

    stubFields(
        userRepository, teamRepository, roleRepository, policyRepository, resourceRepository);
    when(resourceRepository.getEntityType()).thenReturn(Entity.TABLE);

    User user = new User().withId(UUID.randomUUID()).withName("alice");
    EntityReference ownerRef =
        new EntityReference().withType(Entity.USER).withId(user.getId()).withName(user.getName());
    Table table =
        new Table()
            .withId(UUID.randomUUID())
            .withName("sales")
            .withFullyQualifiedName("service.db.schema.sales")
            .withOwners(List.of(ownerRef));

    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);
    Mockito.<EntityInterface<?>>when(
            resourceRepository.getByName(
                isNull(), eq(table.getFullyQualifiedName()), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(table);

    SubjectContext.PolicyContext policyContext =
        new SubjectContext.PolicyContext(
            Entity.USER,
            "alice",
            null,
            "owner-policy",
            List.of(
                compiledRule(
                    "owner-view",
                    Rule.Effect.ALLOW,
                    List.of(MetadataOperation.VIEW_ALL),
                    List.of(Entity.TABLE),
                    "isOwner()")));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock,
          userRepository,
          teamRepository,
          roleRepository,
          policyRepository,
          resourceRepository);
      subjectCacheMock
          .when(() -> SubjectCache.getPolicies("alice"))
          .thenReturn(List.of(policyContext));

      PermissionEvaluationDebugInfo debugInfo =
          new PermissionDebugService()
              .debugPermissionEvaluation(
                  "alice",
                  Entity.TABLE,
                  table.getFullyQualifiedName(),
                  MetadataOperation.VIEW_BASIC);

      assertTrue(debugInfo.isAllowed());
      assertEquals("ALLOWED", debugInfo.getFinalDecision());
      assertEquals(1, debugInfo.getEvaluationSteps().size());
      assertEquals(1, debugInfo.getSummary().getAllowRules());
      assertEquals(1, debugInfo.getSummary().getMatchingRules());
      assertTrue(
          debugInfo
              .getSummary()
              .getReasonsForDecision()
              .contains("Allowed by matching ALLOW rule(s)"));

      PolicyEvaluationStep step = debugInfo.getEvaluationSteps().get(0);
      assertEquals("USER_POLICY", step.getSource());
      assertEquals("alice", step.getSourceEntity().getName());
      assertEquals("allow", step.getEffect());
      assertTrue(step.isMatched());
      assertEquals(1, step.getConditionEvaluations().size());
      assertTrue(step.getConditionEvaluations().get(0).isResult());
      assertEquals(
          "Condition evaluated to true",
          step.getConditionEvaluations().get(0).getEvaluationDetails());

      verify(resourceRepository)
          .getByName(
              isNull(), eq(table.getFullyQualifiedName()), eq(EntityUtil.Fields.EMPTY_FIELDS));
    }
  }

  @Test
  void debugPermissionEvaluationReportsConditionFailuresAsNonMatches() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);

    stubFields(userRepository, teamRepository, roleRepository, policyRepository);

    User user = new User().withId(UUID.randomUUID()).withName("alice");
    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);

    SubjectContext.PolicyContext policyContext =
        new SubjectContext.PolicyContext(
            Entity.USER,
            "alice",
            "analyst",
            "broken-policy",
            List.of(
                compiledRule(
                    "broken-condition",
                    Rule.Effect.ALLOW,
                    List.of(MetadataOperation.VIEW_BASIC),
                    List.of(Entity.TABLE),
                    "isOwner(")));

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock, userRepository, teamRepository, roleRepository, policyRepository);
      subjectCacheMock
          .when(() -> SubjectCache.getPolicies("alice"))
          .thenReturn(List.of(policyContext));

      PermissionEvaluationDebugInfo debugInfo =
          new PermissionDebugService()
              .debugPermissionEvaluation("alice", Entity.TABLE, null, MetadataOperation.VIEW_BASIC);

      assertFalse(debugInfo.isAllowed());
      assertEquals("DENIED", debugInfo.getFinalDecision());
      assertEquals(1, debugInfo.getSummary().getTotalPoliciesEvaluated());
      assertEquals(1, debugInfo.getSummary().getTotalRulesEvaluated());
      assertEquals(0, debugInfo.getSummary().getMatchingRules());
      assertEquals(0, debugInfo.getSummary().getAllowRules());
      assertTrue(
          debugInfo.getSummary().getReasonsForDecision().contains("No matching ALLOW rules found"));

      PolicyEvaluationStep step = debugInfo.getEvaluationSteps().get(0);
      assertFalse(step.isMatched());
      assertEquals(1, step.getConditionEvaluations().size());
      assertFalse(step.getConditionEvaluations().get(0).isResult());
      assertTrue(
          step.getConditionEvaluations()
              .get(0)
              .getEvaluationDetails()
              .startsWith("Condition evaluation failed:"));
      assertTrue(step.getMatchReason().contains("Condition evaluation failed"));
    }
  }

  @Test
  void debugDeniesWhenOwningTeamOutsideMembershipDeniesOperation() {
    EntityReference governance = teamOwner("governance");

    PermissionEvaluationDebugInfo debugInfo =
        evaluateTableViewBasic(
            List.of(governance),
            List.of(userViewPolicy(Entity.TABLE)),
            governance,
            teamViewBasicPolicy(Rule.Effect.DENY, Entity.TABLE),
            true);

    assertFalse(debugInfo.isAllowed());
    assertEquals("DENIED", debugInfo.getFinalDecision());
    assertIterableEquals(
        List.of("Denied by explicit DENY rule(s)"),
        debugInfo.getSummary().getReasonsForDecision());
  }

  @Test
  void debugListsOwningTeamDenyRuleAsMatchedStep() {
    EntityReference governance = teamOwner("governance");

    PermissionEvaluationDebugInfo debugInfo =
        evaluateTableViewBasic(
            List.of(governance),
            List.of(userViewPolicy(Entity.TABLE)),
            governance,
            teamViewBasicPolicy(Rule.Effect.DENY, Entity.TABLE),
            true);

    assertTrue(
        debugInfo.getEvaluationSteps().stream()
            .anyMatch(
                step ->
                    "TEAM_POLICY".equals(step.getSource())
                        && "governance".equals(step.getSourceEntity().getName())
                        && "deny".equals(step.getEffect())
                        && step.isMatched()),
        "The owning team's deny rule must be reported as a matched evaluation step");
  }

  @Test
  void debugDoesNotApplyOwningTeamAllowRuleToNonMember() {
    EntityReference governance = teamOwner("governance");

    PermissionEvaluationDebugInfo debugInfo =
        evaluateTableViewBasic(
            List.of(governance),
            List.of(),
            governance,
            teamViewBasicPolicy(Rule.Effect.ALLOW, Entity.TABLE),
            true);

    assertFalse(debugInfo.isAllowed());
    assertEquals("DENIED", debugInfo.getFinalDecision());
    assertIterableEquals(
        List.of("No matching ALLOW rules found"),
        debugInfo.getSummary().getReasonsForDecision());
  }

  @Test
  void debugEvaluatesOnlyUserPoliciesForAssetWithoutOwners() {
    EntityReference governance = teamOwner("governance");

    PermissionEvaluationDebugInfo debugInfo =
        evaluateTableViewBasic(
            List.of(),
            List.of(userViewPolicy(Entity.TABLE)),
            governance,
            teamViewBasicPolicy(Rule.Effect.DENY, Entity.TABLE),
            true);

    assertTrue(debugInfo.isAllowed());
    assertEquals("ALLOWED", debugInfo.getFinalDecision());
    assertIterableEquals(
        List.of("user-view-policy"),
        debugInfo.getEvaluationSteps().stream().map(s -> s.getPolicy().getName()).toList());
  }

  @Test
  void debugEvaluatesOnlyUserPoliciesWhenNoAssetIsSpecified() {
    EntityReference governance = teamOwner("governance");

    PermissionEvaluationDebugInfo debugInfo =
        evaluateTableViewBasic(
            List.of(governance),
            List.of(userViewPolicy(Entity.TABLE)),
            governance,
            teamViewBasicPolicy(Rule.Effect.DENY, Entity.TABLE),
            false);

    assertTrue(debugInfo.isAllowed());
    assertEquals("ALLOWED", debugInfo.getFinalDecision());
    assertIterableEquals(
        List.of("user-view-policy"),
        debugInfo.getEvaluationSteps().stream().map(s -> s.getPolicy().getName()).toList());
  }

  @Test
  void debugDeniesGlossaryTermWhenParentGlossaryOwnerTeamDenies() {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);
    EntityRepository<EntityInterface<?>> termRepository = mock(EntityRepository.class);
    EntityRepository<EntityInterface<?>> glossaryRepository = mock(EntityRepository.class);

    stubFields(userRepository, teamRepository, roleRepository, policyRepository, termRepository);
    when(termRepository.getEntityType()).thenReturn(Entity.GLOSSARY_TERM);

    User user = new User().withId(UUID.randomUUID()).withName("alice");
    EntityReference governance = teamOwner("governance");
    Glossary glossary =
        new Glossary()
            .withId(UUID.randomUUID())
            .withName("business")
            .withFullyQualifiedName("business")
            .withOwners(List.of(governance));
    GlossaryTerm term =
        new GlossaryTerm()
            .withId(UUID.randomUUID())
            .withName("revenue")
            .withFullyQualifiedName("business.revenue")
            .withGlossary(
                new EntityReference()
                    .withType(Entity.GLOSSARY)
                    .withId(glossary.getId())
                    .withName(glossary.getName()));

    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);
    Mockito.<EntityInterface<?>>when(
            termRepository.get(isNull(), eq(term.getId()), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(term);
    Mockito.<EntityInterface<?>>when(
            glossaryRepository.get(isNull(), eq(glossary.getId()), any(EntityUtil.Fields.class)))
        .thenReturn(glossary);

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock, userRepository, teamRepository, roleRepository, policyRepository);
      entityMock
          .when(() -> Entity.getEntityRepository(Entity.GLOSSARY_TERM))
          .thenReturn(termRepository);
      entityMock
          .when(() -> Entity.getEntityRepository(Entity.GLOSSARY))
          .thenReturn(glossaryRepository);
      subjectCacheMock
          .when(() -> SubjectCache.getPolicies("alice"))
          .thenReturn(List.of(userViewPolicy(Entity.GLOSSARY_TERM)));
      subjectCacheMock
          .when(() -> SubjectCache.getTeamPoliciesForResource(eq(governance.getId()), anyList()))
          .thenReturn(List.of(teamViewBasicPolicy(Rule.Effect.DENY, Entity.GLOSSARY_TERM)));

      PermissionEvaluationDebugInfo debugInfo =
          new PermissionDebugService()
              .debugPermissionEvaluation(
                  "alice",
                  Entity.GLOSSARY_TERM,
                  term.getId().toString(),
                  MetadataOperation.VIEW_BASIC);

      assertFalse(debugInfo.isAllowed());
      assertEquals("DENIED", debugInfo.getFinalDecision());
    }
  }

  private static PermissionEvaluationDebugInfo evaluateTableViewBasic(
      List<EntityReference> tableOwners,
      List<SubjectContext.PolicyContext> userPolicies,
      EntityReference team,
      SubjectContext.PolicyContext teamPolicy,
      boolean specifyAsset) {
    UserRepository userRepository = mock(UserRepository.class);
    TeamRepository teamRepository = mock(TeamRepository.class);
    RoleRepository roleRepository = mock(RoleRepository.class);
    PolicyRepository policyRepository = mock(PolicyRepository.class);
    EntityRepository<EntityInterface<?>> resourceRepository = mock(EntityRepository.class);

    stubFields(
        userRepository, teamRepository, roleRepository, policyRepository, resourceRepository);
    when(resourceRepository.getFields("")).thenReturn(EntityUtil.Fields.EMPTY_FIELDS);
    when(resourceRepository.getEntityType()).thenReturn(Entity.TABLE);

    User user = new User().withId(UUID.randomUUID()).withName("alice");
    Table table =
        new Table()
            .withId(UUID.randomUUID())
            .withName("sales")
            .withFullyQualifiedName("service.db.schema.sales")
            .withOwners(tableOwners);

    when(userRepository.getByName(isNull(), eq("alice"), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(user);
    Mockito.<EntityInterface<?>>when(
            resourceRepository.get(isNull(), eq(table.getId()), eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenReturn(table);

    try (MockedStatic<Entity> entityMock = mockStatic(Entity.class);
        MockedStatic<SubjectCache> subjectCacheMock = mockStatic(SubjectCache.class)) {
      stubRepositories(
          entityMock,
          userRepository,
          teamRepository,
          roleRepository,
          policyRepository,
          resourceRepository);
      subjectCacheMock.when(() -> SubjectCache.getPolicies("alice")).thenReturn(userPolicies);
      subjectCacheMock
          .when(() -> SubjectCache.getTeamPoliciesForResource(eq(team.getId()), anyList()))
          .thenReturn(List.of(teamPolicy));

      return new PermissionDebugService()
          .debugPermissionEvaluation(
              "alice",
              Entity.TABLE,
              specifyAsset ? table.getId().toString() : null,
              MetadataOperation.VIEW_BASIC);
    }
  }

  private static EntityReference teamOwner(String name) {
    return new EntityReference().withType(Entity.TEAM).withId(UUID.randomUUID()).withName(name);
  }

  private static SubjectContext.PolicyContext userViewPolicy(String resource) {
    return new SubjectContext.PolicyContext(
        Entity.USER,
        "alice",
        "analyst",
        "user-view-policy",
        List.of(
            compiledRule(
                "allow-view-all",
                Rule.Effect.ALLOW,
                List.of(MetadataOperation.VIEW_ALL),
                List.of(resource),
                null)));
  }

  private static SubjectContext.PolicyContext teamViewBasicPolicy(
      Rule.Effect effect, String resource) {
    return new SubjectContext.PolicyContext(
        Entity.TEAM,
        "governance",
        null,
        "team-view-policy",
        List.of(
            compiledRule(
                "team-view-basic",
                effect,
                List.of(MetadataOperation.VIEW_BASIC),
                List.of(resource),
                null)));
  }

  private static void stubRepositories(
      MockedStatic<Entity> entityMock,
      UserRepository userRepository,
      TeamRepository teamRepository,
      RoleRepository roleRepository,
      PolicyRepository policyRepository) {
    entityMock.when(() -> Entity.getEntityRepository(Entity.USER)).thenReturn(userRepository);
    entityMock.when(() -> Entity.getEntityRepository(Entity.TEAM)).thenReturn(teamRepository);
    entityMock.when(() -> Entity.getEntityRepository(Entity.ROLE)).thenReturn(roleRepository);
    entityMock.when(() -> Entity.getEntityRepository(Entity.POLICY)).thenReturn(policyRepository);
  }

  private static void stubRepositories(
      MockedStatic<Entity> entityMock,
      UserRepository userRepository,
      TeamRepository teamRepository,
      RoleRepository roleRepository,
      PolicyRepository policyRepository,
      EntityRepository<EntityInterface<?>> resourceRepository) {
    stubRepositories(entityMock, userRepository, teamRepository, roleRepository, policyRepository);
    entityMock.when(() -> Entity.getEntityRepository(Entity.TABLE)).thenReturn(resourceRepository);
  }

  private static void stubFields(EntityRepository<?>... repositories) {
    for (EntityRepository<?> repository : repositories) {
      when(repository.getFields("*")).thenReturn(EntityUtil.Fields.EMPTY_FIELDS);
    }
  }

  private static <T extends EntityInterface<?>> void stubById(
      EntityRepository<T> repository, Map<UUID, T> entities) {
    when(repository.get(
            isNull(),
            org.mockito.ArgumentMatchers.any(UUID.class),
            eq(EntityUtil.Fields.EMPTY_FIELDS)))
        .thenAnswer(invocation -> entities.get(invocation.getArgument(1)));
  }

  private static Policy policy(String name, Rule... rules) {
    return new Policy().withId(UUID.randomUUID()).withName(name).withRules(List.of(rules));
  }

  private static Role role(String name, Policy... policies) {
    return new Role()
        .withId(UUID.randomUUID())
        .withName(name)
        .withPolicies(List.of(policies).stream().map(Policy::getEntityReference).toList());
  }

  private static Team team(
      String name,
      TeamType teamType,
      List<Role> defaultRoles,
      List<Policy> directPolicies,
      List<Team> parents) {
    return new Team()
        .withId(UUID.randomUUID())
        .withName(name)
        .withTeamType(teamType)
        .withDefaultRoles(defaultRoles.stream().map(Role::getEntityReference).toList())
        .withPolicies(directPolicies.stream().map(Policy::getEntityReference).toList())
        .withParents(parents.stream().map(Team::getEntityReference).toList());
  }

  private static Rule rule(
      String name,
      Rule.Effect effect,
      List<MetadataOperation> operations,
      List<String> resources,
      String condition) {
    return new Rule()
        .withName(name)
        .withEffect(effect)
        .withOperations(operations)
        .withResources(resources)
        .withCondition(condition);
  }

  private static CompiledRule compiledRule(
      String name,
      Rule.Effect effect,
      List<MetadataOperation> operations,
      List<String> resources,
      String condition) {
    return new CompiledRule(rule(name, effect, operations, resources, condition));
  }
}
