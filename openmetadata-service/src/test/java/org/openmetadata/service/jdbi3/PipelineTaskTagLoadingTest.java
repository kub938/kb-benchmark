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

import static org.junit.jupiter.api.Assertions.assertAll;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.CALLS_REAL_METHODS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.openmetadata.schema.configuration.AssetCertificationSettings;
import org.openmetadata.schema.entity.data.Pipeline;
import org.openmetadata.schema.settings.SettingsType;
import org.openmetadata.schema.type.TagLabel;
import org.openmetadata.schema.type.Task;
import org.openmetadata.service.Entity;
import org.openmetadata.service.jdbi3.ClassificationTagDAOs.TagUsageDAO;
import org.openmetadata.service.resources.settings.SettingsCache;
import org.openmetadata.service.util.EntityUtil.RelationIncludes;
import org.openmetadata.service.util.FullyQualifiedName;

/** Task tags of a pipeline are looked up in bulk, not once per task. */
class PipelineTaskTagLoadingTest {

  private static final String FIRST_FQN = "airflow.first";
  private static final String SECOND_FQN = "airflow.second";

  private final Map<String, List<String>> storedTags = new HashMap<>();
  private final Map<String, List<String>> derivedTags = new HashMap<>();

  /** Every tag lookup, as the list of target FQNs it asked for. */
  private final List<List<String>> tagLookups = new ArrayList<>();

  private final List<List<String>> derivedLookups = new ArrayList<>();

  private MockedStatic<SettingsCache> settings;
  private PipelineRepository repository;

  @BeforeEach
  void setUp() {
    CollectionDAO collectionDAO = mock(CollectionDAO.class);
    TagUsageDAO tagUsageDAO = mock(TagUsageDAO.class);
    when(collectionDAO.tagUsageDAO()).thenReturn(tagUsageDAO);
    when(collectionDAO.relationshipDAO())
        .thenReturn(mock(CollectionDAO.EntityRelationshipDAO.class));
    when(collectionDAO.pipelineDAO()).thenReturn(mock(CollectionDAO.PipelineDAO.class));

    when(tagUsageDAO.getTags(anyString()))
        .thenAnswer(
            call -> {
              String fqn = call.getArgument(0);
              tagLookups.add(List.of(fqn));
              return new ArrayList<>(
                  storedTags.getOrDefault(fqn, List.of()).stream()
                      .map(tagFqn -> row(fqn, tagFqn).toTagLabel())
                      .toList());
            });
    when(tagUsageDAO.getTagsInternalBatch(anyList()))
        .thenAnswer(
            call -> {
              List<String> fqns = List.copyOf(call.getArgument(0));
              tagLookups.add(fqns);
              return new ArrayList<>(
                  fqns.stream()
                      .distinct()
                      .flatMap(
                          fqn ->
                              storedTags.getOrDefault(fqn, List.of()).stream()
                                  .map(tagFqn -> row(fqn, tagFqn)))
                      .toList());
            });
    when(tagUsageDAO.getDerivedTagsBatch(anyList()))
        .thenAnswer(
            call -> {
              List<String> termFqns = List.copyOf(call.getArgument(0));
              derivedLookups.add(termFqns);
              Map<String, List<TagLabel>> result = new HashMap<>();
              for (String termFqn : termFqns) {
                if (derivedTags.containsKey(termFqn)) {
                  result.put(
                      FullyQualifiedName.buildHash(termFqn),
                      new ArrayList<>(
                          derivedTags.get(termFqn).stream()
                              .map(
                                  tagFqn ->
                                      new TagLabel()
                                          .withTagFQN(tagFqn)
                                          .withSource(TagLabel.TagSource.CLASSIFICATION)
                                          .withLabelType(TagLabel.LabelType.DERIVED))
                              .toList()));
                }
              }
              return result;
            });

    settings = mockStatic(SettingsCache.class, CALLS_REAL_METHODS);
    settings.when(SettingsCache::isGlossaryTagPropagationEnabled).thenReturn(true);
    settings
        .when(
            () ->
                SettingsCache.getSettingOrDefault(
                    eq(SettingsType.ASSET_CERTIFICATION_SETTINGS),
                    any(),
                    eq(AssetCertificationSettings.class)))
        .thenReturn(new AssetCertificationSettings().withAllowedClassification("Certification"));

    Entity.setCollectionDAO(collectionDAO);
    repository = new PipelineRepository();
  }

  @AfterEach
  void tearDown() {
    settings.close();
    Entity.setCollectionDAO(null);
    Entity.cleanup();
  }

  @Test
  void singleReadLooksUpAllTaskTagsAtOnce() {
    Pipeline pipeline = pipeline(FIRST_FQN, "extract", "transform", "load");
    storedTags.put(taskFqn(FIRST_FQN, "load"), List.of("PII.Sensitive"));

    readOne(pipeline, "tags,tasks");

    assertEquals(
        List.of(
            List.of(
                taskFqn(FIRST_FQN, "extract"),
                taskFqn(FIRST_FQN, "load"),
                taskFqn(FIRST_FQN, "transform"))),
        taskTagLookups(),
        "one lookup carrying every task FQN");
    assertEquals(List.of("PII.Sensitive"), tagFqns(pipeline.getTasks().get(2)));
  }

  @Test
  void bulkReadLooksUpTaskTagsOfAllPipelinesOnce() {
    Pipeline first = pipeline(FIRST_FQN, "extract", "load");
    Pipeline second = pipeline(SECOND_FQN, "extract", "load");
    storedTags.put(taskFqn(SECOND_FQN, "load"), List.of("PII.Sensitive"));

    repository.setFieldsInBulk(repository.getFields("tags,tasks"), List.of(first, second));

    assertEquals(
        List.of(
            List.of(
                taskFqn(FIRST_FQN, "extract"),
                taskFqn(FIRST_FQN, "load"),
                taskFqn(SECOND_FQN, "extract"),
                taskFqn(SECOND_FQN, "load"))),
        taskTagLookups(),
        "one lookup for the tasks of every pipeline");
    assertEquals(List.of("PII.Sensitive"), tagFqns(second.getTasks().get(1)));
    assertTrue(tagFqns(first.getTasks().get(1)).isEmpty());
  }

  @Test
  void taskTagsHoldOwnAndDerivedTagsWithoutCertification() {
    Pipeline pipeline = pipeline(FIRST_FQN, "untagged", "direct", "glossary", "certified");
    storedTags.put(taskFqn(FIRST_FQN, "direct"), List.of("PII.Sensitive"));
    storedTags.put(taskFqn(FIRST_FQN, "glossary"), List.of("Business.Revenue"));
    storedTags.put(taskFqn(FIRST_FQN, "certified"), List.of("Certification.Gold", "Tier.Tier1"));
    derivedTags.put("Business.Revenue", List.of("PersonalData.Personal", "AAA.First"));

    readOne(pipeline, "tags,tasks");

    List<Task> tasks = pipeline.getTasks();
    assertAll(
        () -> assertEquals(List.of(), tagFqns(tasks.get(0))),
        () -> assertEquals(List.of("PII.Sensitive"), tagFqns(tasks.get(1))),
        () ->
            assertEquals(
                List.of("AAA.First", "Business.Revenue", "PersonalData.Personal"),
                tagFqns(tasks.get(2))),
        () -> assertEquals(List.of("Tier.Tier1"), tagFqns(tasks.get(3))),
        () -> assertEquals(1, taskTagLookups().size(), "task tags are looked up in bulk"));
  }

  @Test
  void derivedTagsOfAllTasksAreLookedUpOnce() {
    Pipeline pipeline = pipeline(FIRST_FQN, "extract", "transform", "load");
    storedTags.put(taskFqn(FIRST_FQN, "extract"), List.of("Business.Revenue"));
    storedTags.put(taskFqn(FIRST_FQN, "transform"), List.of("Business.Cost"));
    storedTags.put(taskFqn(FIRST_FQN, "load"), List.of("Business.Margin"));
    derivedTags.put("Business.Margin", List.of("PII.Sensitive"));

    readOne(pipeline, "tags,tasks");

    assertEquals(1, derivedLookups.size(), "one derived tag lookup for all tasks");
    assertEquals(
        List.of("Business.Cost", "Business.Margin", "Business.Revenue"),
        derivedLookups.get(0).stream().sorted().toList());
    assertEquals(
        List.of("Business.Margin", "PII.Sensitive"), tagFqns(pipeline.getTasks().get(2)));
  }

  @Test
  void readingWithoutTagsLooksUpNoTaskTags() {
    Pipeline single = pipeline(FIRST_FQN, "extract", "load");
    Pipeline bulk = pipeline(SECOND_FQN, "extract", "load");
    TagLabel existing = new TagLabel().withTagFQN("PII.Sensitive");
    single.getTasks().get(1).setTags(new ArrayList<>(List.of(existing)));
    bulk.getTasks().get(1).setTags(new ArrayList<>(List.of(existing)));
    storedTags.put(taskFqn(FIRST_FQN, "extract"), List.of("Tier.Tier1"));
    storedTags.put(taskFqn(SECOND_FQN, "extract"), List.of("Tier.Tier1"));

    readOne(single, "tasks");
    repository.setFieldsInBulk(repository.getFields("tasks,owners"), List.of(bulk));

    assertEquals(List.of(), taskTagLookups());
    assertEquals(List.of("PII.Sensitive"), tagFqns(single.getTasks().get(1)));
    assertEquals(List.of("PII.Sensitive"), tagFqns(bulk.getTasks().get(1)));
    assertTrue(tagFqns(single.getTasks().get(0)).isEmpty());
    assertTrue(tagFqns(bulk.getTasks().get(0)).isEmpty());
  }

  private void readOne(Pipeline pipeline, String fields) {
    repository.setFields(pipeline, repository.getFields(fields), RelationIncludes.fromInclude(null));
  }

  /** The lookups that asked for any task, each with its task FQNs sorted. */
  private List<List<String>> taskTagLookups() {
    return tagLookups.stream()
        .map(
            fqns ->
                fqns.stream()
                    .filter(fqn -> !List.of(FIRST_FQN, SECOND_FQN).contains(fqn))
                    .sorted()
                    .toList())
        .filter(fqns -> !fqns.isEmpty())
        .toList();
  }

  private static Pipeline pipeline(String fqn, String... taskNames) {
    return new Pipeline()
        .withId(UUID.randomUUID())
        .withName(fqn.substring(fqn.indexOf('.') + 1))
        .withFullyQualifiedName(fqn)
        .withTasks(
            Arrays.stream(taskNames)
                .map(name -> new Task().withName(name).withFullyQualifiedName(taskFqn(fqn, name)))
                .toList());
  }

  private static String taskFqn(String pipelineFqn, String taskName) {
    return FullyQualifiedName.add(pipelineFqn, taskName);
  }

  private static List<String> tagFqns(Task task) {
    return task.getTags() == null
        ? List.of()
        : task.getTags().stream().map(TagLabel::getTagFQN).toList();
  }

  private static TagUsageDAO.TagLabelWithFQNHash row(String targetFqn, String tagFqn) {
    TagUsageDAO.TagLabelWithFQNHash row = new TagUsageDAO.TagLabelWithFQNHash();
    row.setTargetFQNHash(FullyQualifiedName.buildHash(targetFqn));
    row.setTagFQN(tagFqn);
    row.setSource(
        tagFqn.startsWith("Business.")
            ? TagLabel.TagSource.GLOSSARY.ordinal()
            : TagLabel.TagSource.CLASSIFICATION.ordinal());
    row.setLabelType(TagLabel.LabelType.MANUAL.ordinal());
    row.setState(TagLabel.State.CONFIRMED.ordinal());
    return row;
  }
}
