package org.openmetadata.service.search;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.io.IOException;
import java.io.InputStream;
import java.util.Locale;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.EnumSource;
import org.openmetadata.schema.type.IndexMappingLanguage;

class TestCaseResultIndexMappingTest {
  private static final ObjectMapper MAPPER = new ObjectMapper();

  @ParameterizedTest
  @EnumSource(IndexMappingLanguage.class)
  void resultDomainReferencesUseTheTableMapping(final IndexMappingLanguage language)
      throws IOException {
    final JsonNode domains = properties(language, "test_case_result").path("domains");
    assertEquals("keyword", domains.at("/properties/id/type").asText());
    assertEquals(properties(language, "table").path("domains"), domains);
  }

  @ParameterizedTest
  @EnumSource(IndexMappingLanguage.class)
  void domainUpdatesCanMatchTheExactTestCaseId(final IndexMappingLanguage language)
      throws IOException {
    final JsonNode result = properties(language, "test_case_result");
    assertEquals("keyword", result.at("/testCase/properties/id/type").asText());
  }

  @ParameterizedTest
  @EnumSource(IndexMappingLanguage.class)
  void resultDataProductFiltersUseKeywordFields(final IndexMappingLanguage language)
      throws IOException {
    final JsonNode result = properties(language, "test_case_result");
    final String dataProducts = "/testCase/properties/dataProducts/properties";
    assertEquals(
        "keyword", result.at(dataProducts + "/fullyQualifiedName/type").asText(), language.value());
    assertEquals("keyword", result.at(dataProducts + "/id/type").asText(), language.value());
  }

  private JsonNode properties(final IndexMappingLanguage language, final String index)
      throws IOException {
    final String path =
        "/elasticsearch/"
            + language.value().toLowerCase(Locale.ROOT)
            + "/"
            + index
            + "_index_mapping.json";
    try (InputStream input = getClass().getResourceAsStream(path)) {
      assertNotNull(input, path);
      return MAPPER.readTree(input).at("/mappings/properties");
    }
  }
}
