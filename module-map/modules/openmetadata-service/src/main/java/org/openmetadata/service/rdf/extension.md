# openmetadata-service/src/main/java/org/openmetadata/service/rdf/extension

사용자 정의 온톨로지 확장. CustomOntologyRepository 가 저장하고 CustomOntologyValidator 가 클래스·속성 정의와 계층 순환을 검증한다.

## CustomOntologyRepository.java
- 이 파일을 씀 (1): service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (3): service:jdbi3/ RdfInfraDAOs.java; service:rdf/extension/ CustomOntologyValidator.java; openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ customOntology.json

## CustomOntologyValidator.java
- 이 파일을 씀 (2): service:rdf/extension/ CustomOntologyRepository.java; service:resources/rdf/ RdfResource.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/common/utils/ CommonUtil.java
- 쓰는 스키마 (1): schema:api/configuration/rdf/ customOntology.json
