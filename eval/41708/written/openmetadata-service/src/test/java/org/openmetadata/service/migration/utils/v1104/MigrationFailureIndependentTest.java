package org.openmetadata.service.migration.utils.v1104;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.contains;
import static org.mockito.Mockito.RETURNS_DEEP_STUBS;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import org.jdbi.v3.core.Handle;
import org.jdbi.v3.core.statement.Update;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.EnumSource;
import org.openmetadata.service.jdbi3.locator.ConnectionType;

/** A failed step must reach the caller, because a run that returns is recorded as applied. */
class MigrationFailureIndependentTest {
  private static final String GLOSSARY = "jsonSchema = 'glossaryTerm'";
  private static final String CONTRACT = "jsonSchema = 'dataContract'";
  private final Handle handle = mock(Handle.class, RETURNS_DEEP_STUBS);

  @ParameterizedTest
  @EnumSource(value = ConnectionType.class, names = {"MYSQL", "POSTGRES"})
  void aFailedGlossaryTermUpdateFailsTheMigration(ConnectionType type) {
    count(GLOSSARY, 10);
    count(CONTRACT, 0);
    Update failing = failingUpdate();
    when(handle.createUpdate(contains(GLOSSARY))).thenReturn(failing);

    assertThrows(Exception.class, () -> new MigrationUtil(handle, type).migrateEntityExtensionStatus());
  }

  @ParameterizedTest
  @EnumSource(value = ConnectionType.class, names = {"MYSQL", "POSTGRES"})
  void aFailedDataContractUpdateFailsTheMigration(ConnectionType type) {
    count(GLOSSARY, 0);
    count(CONTRACT, 10);
    Update failing = failingUpdate();
    when(handle.createUpdate(contains(CONTRACT))).thenReturn(failing);

    assertThrows(Exception.class, () -> new MigrationUtil(handle, type).migrateEntityExtensionStatus());
  }

  @ParameterizedTest
  @EnumSource(value = ConnectionType.class, names = {"MYSQL", "POSTGRES"})
  void aFailedCountFailsTheMigration(ConnectionType type) {
    count(GLOSSARY, 0);
    when(handle.createQuery(contains(CONTRACT)).mapTo(Integer.class).one())
        .thenThrow(new IllegalStateException("lock wait timeout"));

    assertThrows(Exception.class, () -> new MigrationUtil(handle, type).migrateEntityExtensionStatus());
  }

  @Test
  void aRunWithoutErrorsStillEndsNormally() {
    count(GLOSSARY, 3);
    count(CONTRACT, 3);
    Update update = mock(Update.class);
    when(update.execute()).thenReturn(3);
    when(handle.createUpdate(anyString())).thenReturn(update);

    assertDoesNotThrow(
        () -> new MigrationUtil(handle, ConnectionType.MYSQL).migrateEntityExtensionStatus());
  }

  private void count(String schema, int rows) {
    when(handle.createQuery(contains(schema)).mapTo(Integer.class).one()).thenReturn(rows);
  }

  private static Update failingUpdate() {
    Update update = mock(Update.class);
    when(update.execute()).thenThrow(new IllegalStateException("lock wait timeout"));
    return update;
  }
}
