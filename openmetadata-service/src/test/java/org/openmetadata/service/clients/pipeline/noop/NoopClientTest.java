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

package org.openmetadata.service.clients.pipeline.noop;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.function.Executable;
import org.openmetadata.schema.api.configuration.pipelineServiceClient.PipelineServiceClientConfiguration;
import org.openmetadata.schema.entity.app.App;
import org.openmetadata.schema.entity.app.AppMarketPlaceDefinition;
import org.openmetadata.schema.entity.automations.Workflow;
import org.openmetadata.schema.entity.services.ingestionPipelines.PipelineServiceClientPlatform;
import org.openmetadata.schema.entity.services.ingestionPipelines.PipelineServiceClientResponse;
import org.openmetadata.sdk.exception.PipelineServiceClientException;
import org.openmetadata.service.clients.pipeline.MeteredPipelineServiceClient;

class NoopClientTest {

  private final MeteredPipelineServiceClient client =
      new MeteredPipelineServiceClient(
          new NoopClient(
              new PipelineServiceClientConfiguration()
                  .withEnabled(true)
                  .withIngestionIpInfoEnabled(false)));

  @Test
  void serviceStatusIsSuccessfulAndDisabled() {
    PipelineServiceClientResponse status = assertDoesNotThrow(client::getServiceStatus);

    assertEquals(200, status.getCode());
    assertEquals(PipelineServiceClientPlatform.DISABLED.value(), status.getPlatform());
  }

  @Test
  void runningAnAutomationWorkflowReportsItIsNotImplemented() {
    assertNotImplemented(() -> client.runAutomationsWorkflow(new Workflow()));
  }

  @Test
  void runningAnApplicationReportsItIsNotImplemented() {
    assertNotImplemented(() -> client.runApplicationFlow(new App()));
  }

  @Test
  void validatingAnAppRegistrationReportsItIsNotImplemented() {
    assertNotImplemented(() -> client.validateAppRegistration(new AppMarketPlaceDefinition()));
  }

  private void assertNotImplemented(Executable call) {
    PipelineServiceClientException exception =
        assertThrows(PipelineServiceClientException.class, call);

    assertTrue(
        exception.getMessage().contains("NoopClient does not implement"), exception.getMessage());
    assertEquals(400, exception.getResponse().getStatus());
  }
}
