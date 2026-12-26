package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.CALLS_REAL_METHODS;
import static org.mockito.Mockito.doReturn;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.openmetadata.common.utils.CommonUtil.listOrEmpty;

import java.lang.reflect.Field;
import java.util.ArrayList;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.stream.IntStream;
import org.apache.commons.lang3.tuple.Pair;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.invocation.InvocationOnMock;
import org.openmetadata.schema.entity.data.Pipeline;
import org.openmetadata.schema.type.EntityReference;
import org.openmetadata.schema.type.TagLabel;
import org.openmetadata.schema.type.TagLabel.LabelType;
import org.openmetadata.schema.type.TagLabel.State;
import org.openmetadata.schema.type.TagLabel.TagSource;
import org.openmetadata.schema.type.Task;
import org.openmetadata.service.Entity;
import org.openmetadata.service.util.EntityUtil.Fields;
import org.openmetadata.service.util.EntityUtil.RelationIncludes;
import org.openmetadata.service.util.FullyQualifiedName;

/**
 * The tag store below answers every kind of tag query from the same rows and counts them, so any
 * batched read passes: what matters is that the number of queries does not grow with the tasks.
 */
class PipelineTaskTagQueriesIndependentTest {
  private static final String PIPELINE = "airflow.daily";
  private final Map<String, String> tagByHash = new HashMap<>();
  private int queries;
  private PipelineRepository repository;

  @BeforeEach
  void setUp() throws Exception {
    CollectionDAO dao = mock(CollectionDAO.class);
    CollectionDAO.TagUsageDAO tags = mock(CollectionDAO.TagUsageDAO.class, this::answer);
    when(dao.tagUsageDAO()).thenReturn(tags);
    repository = RealMethodRepositories.of(PipelineRepository.class, Pipeline.class);
    set("dao", mock(CollectionDAO.PipelineDAO.class));
    set("daoCollection", dao);
    set("entityType", Entity.PIPELINE);
    set("supportsTags", true);
    doReturn(new EntityReference().withId(UUID.randomUUID()).withType(Entity.PIPELINE_SERVICE))
        .when(repository)
        .getContainer(any(UUID.class));
    Entity.setCollectionDAO(dao);
    Entity.setSystemRepository(mock(SystemRepository.class));
    Entity.registerEntity(Pipeline.class, Entity.PIPELINE, repository);
  }

  @AfterEach
  void tearDown() {
    Entity.cleanup();
  }

  @Test
  void theNumberOfTagQueriesDoesNotGrowWithTheTasks() {
    int few = queriesFor(3);
    int many = queriesFor(400);

    assertTrue(few > 0, "tags were asked for");
    assertEquals(few, many);
  }

  @Test
  void everyTaskGetsItsOwnTags() {
    tag(PIPELINE + ".task_0", "PII.Sensitive");
    tag(PIPELINE + ".task_7", "Tier.Tier1");

    Pipeline pipeline = read(10, Set.of("tags", "tasks"));

    assertEquals(List.of("PII.Sensitive"), tagsOf(pipeline, 0));
    assertEquals(List.of("Tier.Tier1"), tagsOf(pipeline, 7));
    assertEquals(List.of(), tagsOf(pipeline, 3));
  }

  @Test
  void tagsAreNotReadWhenTheyAreNotRequested() {
    read(5, Set.of("tasks"));

    assertEquals(0, queries);
  }

  private int queriesFor(int tasks) {
    queries = 0;
    read(tasks, Set.of("tags", "tasks"));
    return queries;
  }

  private Pipeline read(int count, Set<String> fields) {
    List<Task> tasks =
        new ArrayList<>(
            IntStream.range(0, count)
                .mapToObj(
                    i ->
                        new Task()
                            .withName("task_" + i)
                            .withFullyQualifiedName(PIPELINE + ".task_" + i))
                .toList());
    Pipeline pipeline =
        new Pipeline()
            .withId(UUID.randomUUID())
            .withName("daily")
            .withFullyQualifiedName(PIPELINE)
            .withTasks(tasks);
    repository.setFields(pipeline, new Fields(fields), RelationIncludes.fromInclude(null));
    return pipeline;
  }

  private static List<String> tagsOf(Pipeline pipeline, int task) {
    return listOrEmpty(pipeline.getTasks().get(task).getTags()).stream()
        .map(TagLabel::getTagFQN)
        .toList();
  }

  private void tag(String fqn, String tag) {
    tagByHash.put(FullyQualifiedName.buildHash(fqn), tag);
  }

  private Object answer(InvocationOnMock call) throws Throwable {
    if (call.getMethod().isDefault()) {
      return CALLS_REAL_METHODS.answer(call);
    }
    if (!call.getMethod().getName().startsWith("getTags")) {
      return org.mockito.Mockito.RETURNS_DEFAULTS.answer(call);
    }
    queries++;
    Object first = call.getRawArguments()[0];
    return switch (call.getMethod().getName()) {
      case "getTagsInternal" -> rows(List.of((String) first)).stream()
          .map(Pair::getRight)
          .collect(java.util.stream.Collectors.toList());
      case "getTagsInternalByPrefix" -> tagByHash.keySet().stream()
          .filter(hash -> hash.startsWith(((String[]) first)[0]))
          .map(hash -> Pair.of(hash, label(tagByHash.get(hash))))
          .toList();
      case "getTagsInternalByTargetHashes" -> rows((Collection<String>) first);
      case "getTagsInternalBatchInternal" -> rows((Collection<String>) first).stream()
          .map(PipelineTaskTagQueriesIndependentTest::withHash)
          .toList();
      default -> org.mockito.Mockito.RETURNS_DEFAULTS.answer(call);
    };
  }

  /** Some queries are given FQNs and some hashes of them. */
  private List<Pair<String, TagLabel>> rows(Collection<String> targets) {
    List<Pair<String, TagLabel>> rows = new ArrayList<>();
    for (String target : targets) {
      String hash =
          tagByHash.containsKey(target) ? target : FullyQualifiedName.buildHash(target);
      if (tagByHash.containsKey(hash)) {
        rows.add(Pair.of(hash, label(tagByHash.get(hash))));
      }
    }
    return rows;
  }

  private static CollectionDAO.TagUsageDAO.TagLabelWithFQNHash withHash(
      Pair<String, TagLabel> row) {
    CollectionDAO.TagUsageDAO.TagLabelWithFQNHash usage =
        new CollectionDAO.TagUsageDAO.TagLabelWithFQNHash();
    usage.setTargetFQNHash(row.getLeft());
    usage.setTagFQN(row.getRight().getTagFQN());
    usage.setSource(TagSource.CLASSIFICATION.ordinal());
    usage.setLabelType(LabelType.MANUAL.ordinal());
    usage.setState(State.CONFIRMED.ordinal());
    return usage;
  }

  private static TagLabel label(String tag) {
    return new TagLabel()
        .withTagFQN(tag)
        .withSource(TagSource.CLASSIFICATION)
        .withLabelType(LabelType.MANUAL)
        .withState(State.CONFIRMED);
  }

  private void set(String name, Object value) throws Exception {
    Field field = EntityRepository.class.getDeclaredField(name);
    field.setAccessible(true);
    field.set(repository, value);
  }
}
