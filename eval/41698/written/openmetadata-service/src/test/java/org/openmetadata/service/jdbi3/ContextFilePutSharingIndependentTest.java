package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.CALLS_REAL_METHODS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.mockingDetails;
import static org.mockito.Mockito.when;

import java.util.List;
import java.util.UUID;
import java.util.stream.Stream;
import org.jdbi.v3.core.Jdbi;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.parallel.Isolated;
import org.openmetadata.schema.entity.context.MemoryShareConfig;
import org.openmetadata.schema.entity.context.MemoryVisibility;
import org.openmetadata.schema.entity.data.ContextFile;
import org.openmetadata.schema.type.ChangeDescription;
import org.openmetadata.schema.type.FieldChange;
import org.openmetadata.schema.type.Relationship;
import org.openmetadata.schema.type.change.ChangeSource;
import org.openmetadata.schema.utils.JsonUtils;
import org.openmetadata.service.Entity;
import org.openmetadata.service.jdbi3.EntityRepository.Operation;

/** What a PUT, whose body cannot carry sharing, does to the sharing a file already has. */
@Isolated
class ContextFilePutSharingIndependentTest {
  private ContextFileRepository repository;
  private ContextMemoryRepository memories;

  @BeforeEach
  void setUp() {
    CollectionDAO dao = mock(CollectionDAO.class);
    when(dao.contextFileDAO()).thenReturn(mock(CollectionDAO.ContextFileDAO.class));
    when(dao.contextFileContentDAO()).thenReturn(mock(CollectionDAO.ContextFileContentDAO.class));
    when(dao.assetDAO()).thenReturn(mock(CollectionDAO.AssetDAO.class));
    when(dao.relationshipDAO()).thenReturn(mock(CollectionDAO.EntityRelationshipDAO.class));
    Entity.setCollectionDAO(dao);
    Jdbi jdbi = mock(Jdbi.class);
    when(jdbi.onDemand(CollectionDAO.class)).thenReturn(dao);
    repository = new ContextFileRepository(jdbi);

    CollectionDAO memoryDao = mock(CollectionDAO.class);
    when(memoryDao.entityExtensionDAO()).thenReturn(mock(CollectionDAO.EntityExtensionDAO.class));
    when(memoryDao.isInTransaction()).thenReturn(true);
    memories = mock(ContextMemoryRepository.class);
    when(memories.getDaoCollection()).thenReturn(memoryDao);
    when(memories.findTo(any(), any(), any(Relationship.class), any())).thenReturn(List.of());
    when(memories.findTo(any(), any(), any(Relationship.class), any(), any()))
        .thenReturn(List.of());
  }

  @AfterEach
  void tearDown() {
    Entity.cleanup();
  }

  @Test
  void aPutKeepsAPrivateFilePrivate() {
    ContextFile stored = file(share(MemoryVisibility.PRIVATE));
    ContextFile put = putBodyFor(stored);

    ChangeDescription change = update(stored, put, Operation.PUT);

    assertEquals(share(MemoryVisibility.PRIVATE), put.getShareConfig());
    assertFalse(namesOf(change).contains("shareConfig"), namesOf(change).toString());
  }

  @Test
  void aPutKeepsASharedFileShared() {
    ContextFile stored = file(share(MemoryVisibility.SHARED));
    ContextFile put = putBodyFor(stored);

    ChangeDescription change = update(stored, put, Operation.PUT);

    assertEquals(share(MemoryVisibility.SHARED), put.getShareConfig());
    assertFalse(namesOf(change).contains("shareConfig"), namesOf(change).toString());
  }

  @Test
  void aPutDoesNotTouchTheMemoriesOfTheFile() {
    ContextFile stored = file(share(MemoryVisibility.PRIVATE));

    update(stored, putBodyFor(stored), Operation.PUT);

    assertTrue(
        mockingDetails(memories).getInvocations().isEmpty(),
        "memories must not follow a change that did not happen");
  }

  @Test
  void repeatedPutsKeepTheSharing() {
    ContextFile stored = file(share(MemoryVisibility.PRIVATE));
    ContextFile first = putBodyFor(stored);
    update(stored, first, Operation.PUT);
    ContextFile second = putBodyFor(first);

    update(first, second, Operation.PUT);

    assertEquals(share(MemoryVisibility.PRIVATE), second.getShareConfig());
  }

  @Test
  void aPutLeavesAFileWithoutSharingAsItIs() {
    ContextFile stored = file(null);
    ContextFile put = putBodyFor(stored);

    ChangeDescription change = update(stored, put, Operation.PUT);

    assertNull(put.getShareConfig());
    assertFalse(namesOf(change).contains("shareConfig"));
  }

  @Test
  void aPatchStillClearsAndChangesTheSharing() {
    ContextFile stored = file(share(MemoryVisibility.PRIVATE));
    ContextFile cleared = JsonUtils.deepCopy(stored, ContextFile.class).withShareConfig(null);
    ChangeDescription clearing = update(stored, cleared, Operation.PATCH);
    assertNull(cleared.getShareConfig());
    assertTrue(namesOf(clearing).contains("shareConfig"));

    ContextFile changed =
        JsonUtils.deepCopy(stored, ContextFile.class)
            .withShareConfig(share(MemoryVisibility.SHARED));
    ChangeDescription changing = update(stored, changed, Operation.PATCH);
    assertEquals(share(MemoryVisibility.SHARED), changed.getShareConfig());
    assertTrue(namesOf(changing).contains("shareConfig"));
  }

  private ChangeDescription update(ContextFile stored, ContextFile updated, Operation operation) {
    try (var entity = mockStatic(Entity.class, CALLS_REAL_METHODS)) {
      entity.when(() -> Entity.getEntityRepository(Entity.CONTEXT_MEMORY)).thenReturn(memories);
      EntityRepository<ContextFile>.EntityUpdater updater =
          repository.getUpdater(stored, updated, operation, ChangeSource.MANUAL);
      updater.changeDescription = new ChangeDescription();
      updater.entitySpecificUpdate(false);
      return updater.changeDescription;
    }
  }

  private static List<String> namesOf(ChangeDescription change) {
    return Stream.of(change.getFieldsAdded(), change.getFieldsUpdated(), change.getFieldsDeleted())
        .flatMap(List::stream)
        .map(FieldChange::getName)
        .toList();
  }

  /** What the mapper makes of a PUT body: the same file, a new description and no sharing. */
  private static ContextFile putBodyFor(ContextFile stored) {
    return new ContextFile()
        .withId(stored.getId())
        .withName(stored.getName())
        .withDescription("Edited description")
        .withUpdatedBy(Entity.ADMIN_USER_NAME);
  }

  private static ContextFile file(MemoryShareConfig sharing) {
    return new ContextFile()
        .withId(UUID.randomUUID())
        .withName("salaries")
        .withUpdatedBy(Entity.ADMIN_USER_NAME)
        .withAssetId("asset")
        .withHeadContentId(UUID.randomUUID().toString())
        .withShareConfig(sharing);
  }

  private static MemoryShareConfig share(MemoryVisibility visibility) {
    return new MemoryShareConfig().withVisibility(visibility);
  }
}
