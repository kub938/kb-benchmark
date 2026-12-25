package org.openmetadata.service.search.elasticsearch;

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
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.openmetadata.schema.dataInsight.DataInsightChartResult.DataInsightChartType;
import org.openmetadata.service.Entity;
import org.openmetadata.service.search.SearchRepository;
import es.co.elastic.clients.json.JsonData;
import es.co.elastic.clients.elasticsearch.ElasticsearchClient;
import es.co.elastic.clients.elasticsearch.core.SearchRequest;
import es.co.elastic.clients.elasticsearch.core.SearchResponse;

/** What each chart asks the search engine for when a team is picked, read from the sent query. */
class ElasticSearchTeamFilterIndependentTest {
  private static final String VIEWS = "web_analytic_entity_view_report_data_index";
  private static final String ACTIVITY = "web_analytic_user_activity_report_data_index";
  private SearchRepository previous;

  @BeforeEach
  void setUp() {
    previous = Entity.getSearchRepository();
    SearchRepository search = mock(SearchRepository.class);
    when(search.getClusterAlias()).thenReturn("");
    when(search.getIndexOrAliasName(anyString())).thenAnswer(call -> call.getArgument(0));
    Entity.setSearchRepository(search);
  }

  @AfterEach
  void tearDown() {
    Entity.setSearchRepository(previous);
  }

  @Test
  void mostViewedKeepsAssetsOwnedByThePickedTeam() throws Exception {
    Map<String, Set<String>> terms =
        termsOf(DataInsightChartType.MOST_VIEWED_ENTITIES, null, "sales", VIEWS);

    assertEquals(Set.of("sales"), terms.get("data.owner"), terms.toString());
    assertFalse(terms.containsKey("data.team"), "no document has data.team: " + terms);
  }

  @Test
  void mostViewedKeepsAssetsOfEveryPickedTeam() throws Exception {
    Map<String, Set<String>> terms =
        termsOf(DataInsightChartType.MOST_VIEWED_ENTITIES, null, "sales , marketing,hr", VIEWS);

    assertEquals(Set.of("sales", "marketing", "hr"), terms.get("data.owner"), terms.toString());
    assertFalse(terms.containsKey("data.team"), "no document has data.team: " + terms);
  }

  @Test
  void mostViewedCombinesTeamAndTier() throws Exception {
    Map<String, Set<String>> terms =
        termsOf(DataInsightChartType.MOST_VIEWED_ENTITIES, "Tier.Tier1", "sales", VIEWS);

    assertEquals(Set.of("sales"), terms.get("data.owner"), terms.toString());
    assertFalse(terms.containsKey("data.team"), "no document has data.team: " + terms);
  }

  @Test
  void userActivityChartsStillFilterOnTheUsersTeam() throws Exception {
    for (DataInsightChartType chart :
        new DataInsightChartType[] {
          DataInsightChartType.MOST_ACTIVE_USERS, DataInsightChartType.DAILY_ACTIVE_USERS
        }) {
      Map<String, Set<String>> terms = termsOf(chart, null, "sales", ACTIVITY);

      assertEquals(Set.of("sales"), terms.get("data.team"), chart + " " + terms);
      assertFalse(terms.containsKey("data.owner"), chart + " " + terms);
    }
  }

  @Test
  void withoutATeamNothingIsFilteredByOwner() throws Exception {
    Map<String, Set<String>> terms =
        termsOf(DataInsightChartType.MOST_VIEWED_ENTITIES, null, null, VIEWS);

    assertTrue(terms.isEmpty(), terms.toString());
  }

  @SuppressWarnings("unchecked")
  private static Map<String, Set<String>> termsOf(
      DataInsightChartType chart, String tier, String team, String index) throws Exception {
    ElasticsearchClient client = mock(ElasticsearchClient.class);
    SearchResponse<JsonData> response = mock(SearchResponse.class);
    when(client.search(any(SearchRequest.class), eq(JsonData.class))).thenReturn(response);
    try {
      new ElasticSearchDataInsightAggregatorManager(client)
          .listDataInsightChartResult(0L, 1L, tier, team, chart, 10, 0, "{}", index);
    } catch (RuntimeException e) {
      // The empty response cannot be turned into a chart. The request was already sent.
    }
    ArgumentCaptor<SearchRequest> sent = ArgumentCaptor.forClass(SearchRequest.class);
    verify(client).search(sent.capture(), eq(JsonData.class));
    String text = sent.getValue().query().toString();
    Map<String, Set<String>> found = new TreeMap<>();
    collect(new ObjectMapper().readTree(text.substring(text.indexOf('{'))), found);
    return found;
  }

  private static void collect(JsonNode node, Map<String, Set<String>> found) {
    for (String kind : new String[] {"terms", "term"}) {
      if (node.isObject() && node.path(kind).isObject()) {
        node.get(kind)
            .fields()
            .forEachRemaining(
                field -> {
                  Set<String> values = new TreeSet<>();
                  texts(field.getValue(), values);
                  found.computeIfAbsent(field.getKey(), key -> new TreeSet<>()).addAll(values);
                });
      }
    }
    node.forEach(child -> collect(child, found));
  }

  private static void texts(JsonNode node, Set<String> values) {
    if (node.isTextual()) {
      values.add(node.asText());
    }
    node.forEach(child -> texts(child, values));
  }
}
