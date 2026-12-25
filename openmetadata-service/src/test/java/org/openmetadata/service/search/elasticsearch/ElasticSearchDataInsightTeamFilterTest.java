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
package org.openmetadata.service.search.elasticsearch;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.junit.jupiter.api.Assertions.fail;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import com.fasterxml.jackson.databind.JsonNode;
import es.co.elastic.clients.elasticsearch.ElasticsearchClient;
import es.co.elastic.clients.elasticsearch.core.SearchRequest;
import es.co.elastic.clients.json.JsonData;
import es.co.elastic.clients.json.jackson.JacksonJsonpMapper;
import jakarta.json.stream.JsonGenerator;
import java.io.IOException;
import java.io.StringWriter;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.openmetadata.schema.dataInsight.DataInsightChartResult.DataInsightChartType;
import org.openmetadata.schema.utils.JsonUtils;
import org.openmetadata.service.Entity;
import org.openmetadata.service.search.SearchRepository;

/** Which report documents a Data Insights chart selects on Elasticsearch for a team filter. */
class ElasticSearchDataInsightTeamFilterTest {

  private SearchRepository previousSearchRepository;

  @BeforeEach
  void setUp() {
    previousSearchRepository = Entity.getSearchRepository();
    SearchRepository searchRepository = mock(SearchRepository.class);
    when(searchRepository.getIndexOrAliasName(anyString())).thenAnswer(call -> call.getArgument(0));
    Entity.setSearchRepository(searchRepository);
  }

  @AfterEach
  void tearDown() {
    Entity.setSearchRepository(previousSearchRepository);
  }

  @Test
  void mostViewedTeamFilterSelectsAssetsOwnedByTheTeam() throws IOException {
    JsonNode query = sentQuery(DataInsightChartType.MOST_VIEWED_ENTITIES, "sales");

    assertTrue(matches(query, viewOwnedBy("sales")), query.toString());
    assertFalse(matches(query, viewOwnedBy("marketing")), query.toString());
  }

  @Test
  void mostViewedTeamFilterSelectsAssetsOwnedByAnySelectedTeam() throws IOException {
    JsonNode query = sentQuery(DataInsightChartType.MOST_VIEWED_ENTITIES, "sales,marketing");

    assertTrue(matches(query, viewOwnedBy("sales")), query.toString());
    assertTrue(matches(query, viewOwnedBy("marketing")), query.toString());
    assertFalse(matches(query, viewOwnedBy("finance")), query.toString());
  }

  @Test
  void mostActiveUsersTeamFilterStillSelectsByUserTeam() throws IOException {
    JsonNode query = sentQuery(DataInsightChartType.MOST_ACTIVE_USERS, "sales");

    assertTrue(matches(query, activityOfTeam("sales")), query.toString());
    assertFalse(matches(query, activityOfTeam("marketing")), query.toString());
  }

  @Test
  void mostViewedWithoutTeamIsNotRestrictedByOwnerOrTeam() throws IOException {
    JsonNode query = sentQuery(DataInsightChartType.MOST_VIEWED_ENTITIES, null);

    assertTrue(matches(query, viewOwnedBy("sales")), query.toString());
    assertTrue(matches(query, Map.of("timestamp", "1500")), query.toString());
  }

  private static Map<String, String> viewOwnedBy(String owner) {
    return Map.of("timestamp", "1500", "data.owner", owner);
  }

  private static Map<String, String> activityOfTeam(String team) {
    return Map.of("timestamp", "1500", "data.team", team);
  }

  private static JsonNode sentQuery(DataInsightChartType chart, String team) throws IOException {
    ElasticsearchClient client = mock(ElasticsearchClient.class);
    when(client.search(any(SearchRequest.class), eq(JsonData.class)))
        .thenThrow(new IOException("stop after capturing the request"));
    ElasticSearchDataInsightAggregatorManager manager =
        new ElasticSearchDataInsightAggregatorManager(client);

    assertThrows(
        IOException.class,
        () ->
            manager.listDataInsightChartResult(
                1000L, 2000L, null, team, chart, 10, 0, null, "report_data_index"));

    ArgumentCaptor<SearchRequest> request = ArgumentCaptor.forClass(SearchRequest.class);
    verify(client).search(request.capture(), eq(JsonData.class));
    JacksonJsonpMapper mapper = new JacksonJsonpMapper();
    StringWriter json = new StringWriter();
    try (JsonGenerator generator = mapper.jsonProvider().createGenerator(json)) {
      request.getValue().query().serialize(generator, mapper);
    }
    return JsonUtils.readTree(json.toString());
  }

  /** Evaluates the query clauses a team filter can be built from against one document. */
  private static boolean matches(JsonNode query, Map<String, String> document) {
    String type = query.fieldNames().next();
    JsonNode body = query.get(type);
    return switch (type) {
      case "match_all" -> true;
      case "bool" -> matchesBool(body, document);
      case "terms" -> matchesTerms(body, document);
      case "term" -> matchesValue(body, "value", document);
      case "match", "match_phrase" -> matchesValue(body, "query", document);
      case "range" -> matchesRange(body, document);
      default -> fail("Unsupported query clause: " + query);
    };
  }

  private static boolean matchesBool(JsonNode bool, Map<String, String> document) {
    List<JsonNode> required = clauses(bool, "must");
    required.addAll(clauses(bool, "filter"));
    List<JsonNode> optional = clauses(bool, "should");
    int minimum =
        bool.has("minimum_should_match")
            ? bool.get("minimum_should_match").asInt()
            : required.isEmpty() && !optional.isEmpty() ? 1 : 0;
    return required.stream().allMatch(clause -> matches(clause, document))
        && clauses(bool, "must_not").stream().noneMatch(clause -> matches(clause, document))
        && optional.stream().filter(clause -> matches(clause, document)).count() >= minimum;
  }

  private static List<JsonNode> clauses(JsonNode bool, String occurrence) {
    List<JsonNode> clauses = new ArrayList<>();
    JsonNode node = bool.path(occurrence);
    if (node.isArray()) {
      node.forEach(clauses::add);
    } else if (node.isObject()) {
      clauses.add(node);
    }
    return clauses;
  }

  private static boolean matchesTerms(JsonNode terms, Map<String, String> document) {
    boolean matched = false;
    for (Map.Entry<String, JsonNode> field : terms.properties()) {
      if (field.getValue().isArray()) {
        String actual = document.get(field.getKey());
        for (JsonNode value : field.getValue()) {
          matched |= value.asText().equals(actual);
        }
      }
    }
    return matched;
  }

  private static boolean matchesValue(
      JsonNode clause, String valueKey, Map<String, String> document) {
    String field = clause.fieldNames().next();
    JsonNode value = clause.get(field);
    String expected = value.isObject() ? value.get(valueKey).asText() : value.asText();
    return expected.equals(document.get(field));
  }

  private static boolean matchesRange(JsonNode range, Map<String, String> document) {
    String field = range.fieldNames().next();
    JsonNode bounds = range.get(field);
    String actual = document.get(field);
    boolean matched = actual != null;
    if (matched) {
      long value = Long.parseLong(actual);
      long lower = bounds.path("gte").asLong(bounds.path("from").asLong(Long.MIN_VALUE));
      long upper = bounds.path("lte").asLong(bounds.path("to").asLong(Long.MAX_VALUE));
      matched = value >= lower && value <= upper;
    }
    return matched;
  }
}
