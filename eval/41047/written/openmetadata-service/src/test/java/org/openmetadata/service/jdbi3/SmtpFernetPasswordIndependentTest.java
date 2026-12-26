package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.atLeastOnce;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import jakarta.json.Json;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.mockito.ArgumentCaptor;
import org.mockito.MockedStatic;
import org.openmetadata.schema.email.SmtpSettings;
import org.openmetadata.schema.settings.Settings;
import org.openmetadata.schema.settings.SettingsType;
import org.openmetadata.schema.utils.JsonUtils;
import org.openmetadata.service.Entity;
import org.openmetadata.service.fernet.Fernet;
import org.openmetadata.service.jdbi3.SystemTokenDAOs.SystemDAO;
import org.openmetadata.service.migration.MigrationValidationClient;
import org.openmetadata.service.resources.settings.SettingsCache;
import org.openmetadata.service.secrets.masker.PasswordEntityMasker;

/** An SMTP password that only looks encrypted must not reach the store as it is. */
class SmtpFernetPasswordIndependentTest {
  private static final String NAME = SettingsType.EMAIL_CONFIGURATION.value();
  private MockedStatic<Entity> entity;
  private MockedStatic<MigrationValidationClient> migration;
  private MockedStatic<SettingsCache> cache;
  private SystemDAO dao;
  private SystemRepository repository;

  @BeforeEach
  void setUp() {
    entity = mockStatic(Entity.class);
    migration = mockStatic(MigrationValidationClient.class);
    cache = mockStatic(SettingsCache.class);
    CollectionDAO collection = mock(CollectionDAO.class);
    dao = mock(SystemDAO.class);
    when(collection.systemDAO()).thenReturn(dao);
    entity.when(Entity::getCollectionDAO).thenReturn(collection);
    migration
        .when(MigrationValidationClient::getInstance)
        .thenReturn(mock(MigrationValidationClient.class));
    Fernet.getInstance().setFernetKey("GhtAEzEb5WD6bTLvwa24JA6ePHxfVLDjb8X4hMShmVY=");
    repository = new SystemRepository();
  }

  @AfterEach
  void tearDown() {
    cache.close();
    migration.close();
    entity.close();
    Fernet.getInstance().setFernetKey((String) null);
  }

  @ParameterizedTest
  @ValueSource(strings = {"fernet:my-password", "fernet:x"})
  void aNewPasswordThatOnlyLooksEncryptedIsRefusedWithAReason(String password) {
    RuntimeException refusal =
        assertThrows(RuntimeException.class, () -> repository.createOrUpdate(settings(password)));

    assertFalse(refusal.getMessage() == null || refusal.getMessage().isBlank());
    verify(dao, never()).insertSettings(anyString(), anyString());
  }

  @Test
  void changingTheStoredPasswordToOneThatOnlyLooksEncryptedIsRefused() {
    stored(Fernet.getInstance().encrypt("old-password"));

    assertThrows(
        RuntimeException.class,
        () ->
            repository.patchSetting(
                NAME, Json.createPatchBuilder().replace("/password", "fernet:new").build()));
    verify(dao, never()).updateSettingsIfCurrent(anyString(), anyString(), anyString());
  }

  @Test
  void aServerThatAlreadyStoredSuchAPasswordCanSaveAProperOne() {
    stored("fernet:my-password");

    assertDoesNotThrow(() -> repository.createOrUpdate(settings("new-password")));

    assertEquals("new-password", savedPassword());
  }

  @Test
  void anOrdinaryPasswordIsEncryptedAndSaved() {
    repository.createOrUpdate(settings("ordinary"));

    assertEquals("ordinary", savedPassword());
  }

  @Test
  void savingWithTheMaskKeepsTheStoredPassword() {
    stored(Fernet.getInstance().encrypt("old-password"));

    repository.createOrUpdate(settings(PasswordEntityMasker.PASSWORD_MASK));

    assertEquals("old-password", savedPassword());
  }

  private void stored(String password) {
    String json =
        JsonUtils.pojoToJson(
            new SmtpSettings().withPassword(password).withSenderMail("a@example.com"));
    when(dao.getConfigJsonWithKey(NAME)).thenReturn(json);
    when(dao.updateSettingsIfCurrent(eq(NAME), anyString(), anyString())).thenReturn(1);
  }

  private String savedPassword() {
    ArgumentCaptor<String> json = ArgumentCaptor.forClass(String.class);
    verify(dao, atLeastOnce()).insertSettings(eq(NAME), json.capture());
    String password = JsonUtils.readValue(json.getValue(), SmtpSettings.class).getPassword();
    assertTrue(Fernet.isTokenized(password), "the password must be stored encrypted");
    return Fernet.getInstance().decrypt(password);
  }

  private static Settings settings(String password) {
    return new Settings()
        .withConfigType(SettingsType.EMAIL_CONFIGURATION)
        .withConfigValue(
            new SmtpSettings().withPassword(password).withSenderMail("b@example.com"));
  }
}
