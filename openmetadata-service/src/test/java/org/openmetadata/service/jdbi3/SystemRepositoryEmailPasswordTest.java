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

package org.openmetadata.service.jdbi3;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import jakarta.json.Json;
import jakarta.json.JsonPatch;
import jakarta.ws.rs.WebApplicationException;
import jakarta.ws.rs.core.Response;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.function.Executable;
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

class SystemRepositoryEmailPasswordTest {
  private static final String KEY = "GhtAEzEb5WD6bTLvwa24JA6ePHxfVLDjb8X4hMShmVY=";
  private static final String OTHER_KEY = "YWJjZGVmZ2hpamtsbW5vcHFyc3R1dnd4eXoxMjM0NTY=";
  private static final String EMAIL = SettingsType.EMAIL_CONFIGURATION.value();
  private static final String FORGED_PASSWORD = "fernet:my-password";
  private static final String PASSWORD = "smtp-secret";
  private static final String NEW_PASSWORD = "new-smtp-secret";
  private static final String ORIGINAL_SENDER = "before@example.com";
  private static final String UPDATED_SENDER = "after@example.com";

  private MockedStatic<Entity> entityMock;
  private MockedStatic<MigrationValidationClient> migrationMock;
  private MockedStatic<SettingsCache> settingsCacheMock;
  private SystemDAO systemDAO;
  private SystemRepository repository;

  @BeforeEach
  void setUp() {
    Fernet.getInstance().setFernetKey(KEY);
    entityMock = mockStatic(Entity.class);
    migrationMock = mockStatic(MigrationValidationClient.class);
    settingsCacheMock = mockStatic(SettingsCache.class);
    CollectionDAO collectionDAO = mock(CollectionDAO.class);
    systemDAO = mock(SystemDAO.class);
    when(collectionDAO.systemDAO()).thenReturn(systemDAO);
    entityMock.when(Entity::getCollectionDAO).thenReturn(collectionDAO);
    migrationMock
        .when(MigrationValidationClient::getInstance)
        .thenReturn(mock(MigrationValidationClient.class));
    repository = new SystemRepository();
  }

  @AfterEach
  void tearDown() {
    settingsCacheMock.close();
    migrationMock.close();
    entityMock.close();
    Fernet.getInstance().setFernetKey((String) null);
  }

  @Test
  void firstSaveOfForgedFernetPasswordIsRejected() {
    assertRejected(
        () -> repository.createOrUpdate(emailSettings(FORGED_PASSWORD, ORIGINAL_SENDER)),
        "my-password");
  }

  @Test
  void updateToForgedFernetPasswordIsRejected() {
    store(encrypted(PASSWORD));

    assertRejected(
        () -> repository.createOrUpdate(emailSettings(FORGED_PASSWORD, UPDATED_SENDER)),
        "my-password");
  }

  @Test
  void patchToForgedFernetPasswordIsRejected() {
    store(encrypted(PASSWORD));

    assertRejected(
        () -> repository.patchSetting(EMAIL, patch("/password", FORGED_PASSWORD)), "my-password");
  }

  @Test
  void tokenOfAnotherKeyIsRejected() {
    Fernet.getInstance().setFernetKey(OTHER_KEY);
    String foreignToken = encrypted(PASSWORD);
    Fernet.getInstance().setFernetKey(KEY);

    assertRejected(
        () -> repository.createOrUpdate(emailSettings(foreignToken, ORIGINAL_SENDER)),
        foreignToken);
  }

  @Test
  void newPasswordReplacesStoredForgedPassword() {
    store(FORGED_PASSWORD);

    assertDoesNotThrow(
        () -> repository.createOrUpdate(emailSettings(NEW_PASSWORD, UPDATED_SENDER)));

    assertStored(insertedJson(), NEW_PASSWORD, UPDATED_SENDER);
  }

  @Test
  void patchWithNewPasswordReplacesStoredForgedPassword() {
    String storedJson = store(FORGED_PASSWORD);

    assertDoesNotThrow(() -> repository.patchSetting(EMAIL, patch("/password", NEW_PASSWORD)));

    assertStored(patchedJson(storedJson), NEW_PASSWORD, ORIGINAL_SENDER);
  }

  @Test
  void maskedPasswordOverStoredForgedPasswordIsRejected() {
    store(FORGED_PASSWORD);

    assertRejected(
        () ->
            repository.createOrUpdate(
                emailSettings(PasswordEntityMasker.PASSWORD_MASK, UPDATED_SENDER)),
        "my-password");
  }

  @Test
  void omittedPasswordOverStoredForgedPasswordIsRejected() {
    store(FORGED_PASSWORD);

    assertRejected(
        () -> repository.createOrUpdate(emailSettings(null, UPDATED_SENDER)), "my-password");
  }

  @Test
  void patchKeepingStoredForgedPasswordIsRejected() {
    store(FORGED_PASSWORD);

    assertRejected(
        () -> repository.patchSetting(EMAIL, patch("/senderMail", UPDATED_SENDER)), "my-password");
  }

  @Test
  void plainPasswordIsStoredEncrypted() {
    repository.createOrUpdate(emailSettings(PASSWORD, ORIGINAL_SENDER));

    assertStored(insertedJson(), PASSWORD, ORIGINAL_SENDER);
  }

  @Test
  void maskedPasswordKeepsStoredPassword() {
    store(encrypted(PASSWORD));

    repository.createOrUpdate(emailSettings(PasswordEntityMasker.PASSWORD_MASK, UPDATED_SENDER));

    assertStored(insertedJson(), PASSWORD, UPDATED_SENDER);
  }

  @Test
  void omittedPasswordKeepsStoredPassword() {
    store(encrypted(PASSWORD));

    repository.createOrUpdate(emailSettings(null, UPDATED_SENDER));

    assertStored(insertedJson(), PASSWORD, UPDATED_SENDER);
  }

  @Test
  void patchOfAnotherFieldKeepsStoredPassword() {
    String storedJson = store(encrypted(PASSWORD));

    repository.patchSetting(EMAIL, patch("/senderMail", UPDATED_SENDER));

    assertStored(patchedJson(storedJson), PASSWORD, UPDATED_SENDER);
  }

  private void assertRejected(Executable write, String sentSecret) {
    WebApplicationException failure = assertThrows(WebApplicationException.class, write);

    assertEquals(Response.Status.BAD_REQUEST.getStatusCode(), failure.getResponse().getStatus());
    String message = String.valueOf(failure.getMessage());
    assertTrue(
        message.toLowerCase().contains("password") || message.toLowerCase().contains("fernet"),
        message);
    assertFalse(message.contains(sentSecret), message);
    verify(systemDAO, never()).insertSettings(anyString(), anyString());
    verify(systemDAO, never()).updateSettingsIfCurrent(anyString(), anyString(), anyString());
  }

  private String store(String storedPassword) {
    String json =
        JsonUtils.pojoToJson(
            new SmtpSettings().withPassword(storedPassword).withSenderMail(ORIGINAL_SENDER));
    when(systemDAO.getConfigJsonWithKey(EMAIL)).thenReturn(json);
    when(systemDAO.updateSettingsIfCurrent(eq(EMAIL), eq(json), anyString())).thenReturn(1);
    return json;
  }

  private String insertedJson() {
    ArgumentCaptor<String> json = ArgumentCaptor.forClass(String.class);
    verify(systemDAO).insertSettings(eq(EMAIL), json.capture());
    return json.getValue();
  }

  private String patchedJson(String storedJson) {
    ArgumentCaptor<String> json = ArgumentCaptor.forClass(String.class);
    verify(systemDAO).updateSettingsIfCurrent(eq(EMAIL), eq(storedJson), json.capture());
    return json.getValue();
  }

  private static void assertStored(String json, String password, String senderMail) {
    SmtpSettings stored = JsonUtils.readValue(json, SmtpSettings.class);
    assertTrue(Fernet.isTokenized(stored.getPassword()), "the password is stored encrypted");
    assertEquals(password, Fernet.getInstance().decrypt(stored.getPassword()));
    assertEquals(senderMail, stored.getSenderMail());
  }

  private static String encrypted(String password) {
    return Fernet.getInstance().encrypt(password);
  }

  private static JsonPatch patch(String path, String value) {
    return Json.createPatchBuilder().replace(path, value).build();
  }

  private static Settings emailSettings(String password, String senderMail) {
    SmtpSettings config = new SmtpSettings().withPassword(password).withSenderMail(senderMail);
    return new Settings()
        .withConfigType(SettingsType.EMAIL_CONFIGURATION)
        .withConfigValue(JsonUtils.readValue(JsonUtils.pojoToJson(config), Object.class));
  }
}
