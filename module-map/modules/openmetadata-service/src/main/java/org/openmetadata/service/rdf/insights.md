# openmetadata-service/src/main/java/org/openmetadata/service/rdf/insights

RDF 그래프 인사이트. PageRank 중심성, Louvain 커뮤니티 탐지, 리니지 경로 탐색(LineagePathFinder), 태그 동시 출현과 데이터셋 추천 SPARQL 을 RdfInsightsService 가 제공한다.

## CentralityComputation.java
- 설명: Fuseki 에서 엔티티 그래프를 읽어 PageRank 를 돌리고 om:insights/centrality/{type} 그래프에 점수를 저장한다. computeAndPersist 가 extractGraph→compute→persistScores 순으로 부르며, persistScores 는 executeSparqlUpdate 예외를 catch 해 로그만 남겨 호출자가 저장 실패를 모른다. RdfInsightsService 가 호출하고 RdfRepository 를 쓴다.
- 이 파일을 씀 (1): service:rdf/insights/ RdfInsightsService.java
- 이 파일이 씀 (5): service:rdf/ RdfIriValidator.java, RdfRepository.java; service:rdf/insights/ ImportanceQueryBuilder.java, PageRank.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## CoOccurrenceQueryBuilder.java
- 이 파일을 씀 (1): service:rdf/insights/ RdfInsightsService.java

## CommunityComputation.java
- 설명: Louvain 으로 lineage/tag 공출현 그래프의 커뮤니티를 계산해 om:insights/communities/{graphType}/{type} 그래프에 저장한다. persistCommunities 는 executeSparqlUpdate 예외를 catch 해 로그만 남기고 computeAndPersist 는 그대로 성공 Result 를 반환한다. RdfInsightsService 가 호출하고 RdfRepository 를 쓴다.
- 이 파일을 씀 (1): service:rdf/insights/ RdfInsightsService.java
- 이 파일이 씀 (5): service:rdf/ RdfIriValidator.java, RdfRepository.java; service:rdf/insights/ ImportanceQueryBuilder.java, Louvain.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## ImportanceQueryBuilder.java
- 이 파일을 씀 (3): service:rdf/insights/ CentralityComputation.java, CommunityComputation.java, RdfInsightsService.java

## LineagePathBuilder.java
- 이 파일을 씀 (3): service:rdf/insights/ LineagePathFinder.java, RdfInsightsService.java, RecommendationsQueryBuilder.java

## LineagePathFinder.java
- 이 파일을 씀 (1): service:rdf/insights/ RdfInsightsService.java
- 이 파일이 씀 (3): service:rdf/ RdfRepository.java; service:rdf/insights/ LineagePathBuilder.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java

## Louvain.java
- 이 파일을 씀 (1): service:rdf/insights/ CommunityComputation.java

## PageRank.java
- 이 파일을 씀 (1): service:rdf/insights/ CentralityComputation.java

## RdfInsightsService.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (8): service:rdf/ RdfRepository.java; service:rdf/insights/ CentralityComputation.java, CoOccurrenceQueryBuilder.java, CommunityComputation.java, ImportanceQueryBuilder.java, LineagePathBuilder.java, LineagePathFinder.java, RecommendationsQueryBuilder.java

## RecommendationsQueryBuilder.java
- 이 파일을 씀 (1): service:rdf/insights/ RdfInsightsService.java
- 이 파일이 씀 (1): service:rdf/insights/ LineagePathBuilder.java
