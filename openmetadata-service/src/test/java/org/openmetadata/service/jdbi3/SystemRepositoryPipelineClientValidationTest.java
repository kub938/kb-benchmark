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

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;

import java.util.Locale;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.MockedStatic;
import org.openmetadata.schema.api.configuration.pipelineServiceClient.PipelineServiceClientConfiguration;
import org.openmetadata.schema.entity.services.ingestionPipelines.PipelineServiceClientPlatform;
import org.openmetadata.schema.entity.services.ingestionPipelines.PipelineServiceClientResponse;
import org.openmetadata.schema.system.StepValidation;
import org.openmetadata.sdk.PipelineServiceClientInterface;
import org.openmetadata.service.Entity;
import org.openmetadata.service.OpenMetadataApplicationConfig;
import org.openmetadata.service.jdbi3.SystemTokenDAOs.SystemDAO;
import org.openmetadata.service.migration.MigrationValidationClient;
import org.openmetadata.service.search.SearchClient;
import org.openmetadata.service.search.SearchRepository;
import org.openmetadata.service.security.JwtFilter;

class SystemRepositoryPipelineClientValidationTest {

  private MockedStatic<Entity> entityMock;
  private MockedStatic<MigrationValidationClient> migrationMock;
  private OpenMetadataApplicationConfig appConfig;
  private SystemRepository systemRepository;

  @BeforeEach
  void setup() {
    entityMock = mockStatic(Entity.class);
    migrationMock = mockStatic(MigrationValidationClient.class);

    CollectionDAO collectionDAO = mock(CollectionDAO.class);
    when(collectionDAO.systemDAO()).thenReturn(mock(SystemDAO.class));
    entityMock.when(Entity::getCollectionDAO).thenReturn(collectionDAO);

    MigrationValidationClient migrationClient = mock(MigrationValidationClient.class);
    migrationMock.when(MigrationValidationClient::getInstance).thenReturn(migrationClient);

    SearchRepository searchRepository = mock(SearchRepository.class);
    when(searchRepository.getSearchClient()).thenReturn(mock(SearchClient.class));
    entityMock.when(Entity::getSearchRepository).thenReturn(searchRepository);

    appConfig = mock(OpenMetadataApplicationConfig.class);
    when(appConfig.getPipelineServiceClientConfiguration())
        .thenReturn(
            new PipelineServiceClientConfiguration().withApiEndpoint("http://localhost:8080"));

    systemRepository = new SystemRepository();
  }

  @AfterEach
  void tearDown() {
    entityMock.close();
    migrationMock.close();
  }

  @Test
  void disabledPipelineClientDoesNotPassValidation() {
    StepValidation result = validate(PipelineServiceClientPlatform.DISABLED.value());

    assertFalse(result.getPassed(), result.getMessage());
    assertTrue(
        result.getMessage().toLowerCase(Locale.ROOT).contains("disabled"), result.getMessage());
  }

  @Test
  void healthyPipelineClientPassesValidation() {
    StepValidation result = validate("Airflow");

    assertTrue(result.getPassed(), result.getMessage());
  }

  private StepValidation validate(String platform) {
    PipelineServiceClientInterface client = mock(PipelineServiceClientInterface.class);
    when(client.getServiceStatus())
        .thenReturn(new PipelineServiceClientResponse().withCode(200).withPlatform(platform));
    when(client.getPlatform()).thenReturn(platform);

    return systemRepository
        .validateSystem(appConfig, client, mock(JwtFilter.class))
        .getPipelineServiceClient();
  }
}
