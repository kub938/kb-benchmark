package org.openmetadata.service.clients.pipeline.k8s;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import io.kubernetes.client.openapi.JSON;
import io.kubernetes.client.openapi.apis.BatchV1Api;
import io.kubernetes.client.openapi.apis.CoreV1Api;
import io.kubernetes.client.openapi.apis.CustomObjectsApi;
import java.lang.reflect.Field;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.stream.StreamSupport;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.openmetadata.schema.api.configuration.pipelineServiceClient.Parameters;
import org.openmetadata.schema.api.configuration.pipelineServiceClient.PipelineServiceClientConfiguration;
import org.openmetadata.schema.api.services.CreateDatabaseService;
import org.openmetadata.schema.entity.app.App;
import org.openmetadata.schema.entity.services.DatabaseService;
import org.openmetadata.schema.entity.services.ingestionPipelines.AirflowConfig;
import org.openmetadata.schema.entity.services.ingestionPipelines.IngestionPipeline;
import org.openmetadata.schema.entity.services.ingestionPipelines.PipelineType;
import org.openmetadata.schema.security.client.OpenMetadataJWTClientConfig;
import org.openmetadata.schema.services.connections.metadata.AuthProvider;
import org.openmetadata.schema.services.connections.metadata.OpenMetadataConnection;
import org.openmetadata.schema.type.EntityReference;

/** The pod that runs after an ingestion pulls the same image, so it needs the same secrets. */
class ExitHandlerPullSecretsIndependentTest {
  private final CustomObjectsApi customObjects = mock(CustomObjectsApi.class);

  @Test
  void aPipelineRunGivesBothPodsEverySecret() throws Exception {
    JsonNode spec = runPipeline(Map.of("imagePullSecrets", "registry-a,registry-b"));

    assertEquals(List.of("registry-a", "registry-b"), secrets(spec, "mainPodSpec"));
    assertEquals(List.of("registry-a", "registry-b"), secrets(spec, "exitHandlerSpec"));
  }

  @Test
  void anApplicationRunGivesBothPodsTheSecret() throws Exception {
    JsonNode spec = runApplication(Map.of("imagePullSecrets", "registry-a"));

    assertEquals(List.of("registry-a"), secrets(spec, "mainPodSpec"));
    assertEquals(List.of("registry-a"), secrets(spec, "exitHandlerSpec"));
  }

  @Test
  void aScheduledPipelineGivesBothPodsTheSecret() throws Exception {
    JsonNode spec =
        json(client(Map.of("imagePullSecrets", "registry-a")).buildCronOMJob(pipeline()).toMap())
            .at("/spec/omJobSpec");

    assertEquals(List.of("registry-a"), secrets(spec, "mainPodSpec"));
    assertEquals(List.of("registry-a"), secrets(spec, "exitHandlerSpec"));
  }

  @Test
  void withoutConfiguredSecretsNeitherPodHasAny() throws Exception {
    JsonNode spec = runPipeline(Map.of());

    assertTrue(spec.has("exitHandlerSpec"));
    assertFalse(spec.path("mainPodSpec").has("imagePullSecrets"));
    assertFalse(spec.path("exitHandlerSpec").has("imagePullSecrets"));
  }

  private JsonNode runPipeline(Map<String, String> parameters) throws Exception {
    DatabaseService service = new DatabaseService();
    service.setId(UUID.randomUUID());
    service.setName("mysql");
    service.setFullyQualifiedName("mysql");
    service.setServiceType(CreateDatabaseService.DatabaseServiceType.Mysql);
    client(parameters).runPipeline(pipeline(), service);
    return createdSpec();
  }

  private JsonNode runApplication(Map<String, String> parameters) throws Exception {
    App app = new App();
    app.setId(UUID.randomUUID());
    app.setName("Query Runner");
    client(parameters).runApplicationFlow(app);
    return createdSpec();
  }

  private JsonNode createdSpec() throws Exception {
    ArgumentCaptor<Object> job = ArgumentCaptor.forClass(Object.class);
    verify(customObjects)
        .createNamespacedCustomObject(
            anyString(), anyString(), anyString(), eq("omjobs"), job.capture());
    return json(job.getValue()).path("spec");
  }

  private static JsonNode json(Object value) throws Exception {
    return new ObjectMapper().readTree(JSON.serialize(value));
  }

  private static List<String> secrets(JsonNode spec, String pod) {
    return StreamSupport.stream(
            spec.path(pod).path("imagePullSecrets").spliterator(), false)
        .map(secret -> secret.path("name").asText())
        .toList();
  }

  private K8sPipelineClient client(Map<String, String> extra) throws Exception {
    CustomObjectsApi.APIcreateNamespacedCustomObjectRequest request =
        mock(CustomObjectsApi.APIcreateNamespacedCustomObjectRequest.class);
    when(request.execute()).thenReturn(Map.of("status", "created"));
    when(customObjects.createNamespacedCustomObject(
            anyString(), anyString(), anyString(), anyString(), any()))
        .thenReturn(request);

    Parameters parameters = new Parameters();
    parameters.setAdditionalProperty("namespace", "pipelines");
    parameters.setAdditionalProperty("inCluster", "false");
    parameters.setAdditionalProperty("skipInit", "true");
    parameters.setAdditionalProperty("ingestionImage", "registry.example.com/ingestion:1");
    parameters.setAdditionalProperty("serviceAccountName", "ingestion");
    parameters.setAdditionalProperty("useOMJobOperator", "true");
    extra.forEach(parameters::setAdditionalProperty);
    PipelineServiceClientConfiguration config = new PipelineServiceClientConfiguration();
    config.setEnabled(true);
    config.setMetadataApiEndpoint("http://localhost:8585/api");
    config.setParameters(parameters);

    K8sPipelineClient client = new K8sPipelineClient(config);
    client.setBatchApi(mock(BatchV1Api.class));
    client.setCoreApi(mock(CoreV1Api.class));
    Field field = K8sPipelineClient.class.getDeclaredField("customObjectsApi");
    field.setAccessible(true);
    field.set(client, customObjects);
    return client;
  }

  private static IngestionPipeline pipeline() {
    AirflowConfig schedule = new AirflowConfig();
    schedule.setScheduleInterval("0 * * * *");
    schedule.setPipelineTimezone("UTC");
    OpenMetadataJWTClientConfig token = new OpenMetadataJWTClientConfig();
    token.setJwtToken("token");
    OpenMetadataConnection connection = new OpenMetadataConnection();
    connection.setHostPort("http://localhost:8585");
    connection.setAuthProvider(AuthProvider.OPENMETADATA);
    connection.setSecurityConfig(token);
    IngestionPipeline pipeline = new IngestionPipeline();
    pipeline.setId(UUID.randomUUID());
    pipeline.setName("nightly");
    pipeline.setFullyQualifiedName("mysql.nightly");
    pipeline.setPipelineType(PipelineType.METADATA);
    pipeline.setAirflowConfig(schedule);
    pipeline.setService(
        new EntityReference()
            .withId(UUID.randomUUID())
            .withName("mysql")
            .withType("databaseService"));
    pipeline.setDeployed(false);
    pipeline.setEnabled(true);
    pipeline.setOpenMetadataServerConnection(connection);
    return pipeline;
  }
}
