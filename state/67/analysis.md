## 문제

관계 타입(RelationshipType)의 `domain` 또는 `range` 에 `http://www.w3.org/2001/XMLSchema#string` 처럼 RDF, RDFS, OWL, XSD 가 예약한 IRI 를 적고 `GET /api/v1/glossaries/{id}/exportOntology` 로 내보내면, 결과 온톨로지가 OWL 2 DL 규격 검사를 통과하지 못한다. 기대 동작은 예약 IRI 를 domain/range 에서 빼고(클래스로도 선언하지 않고), 같은 타입에 함께 적은 올바른 IRI 와 나머지 내용은 그대로 내보내는 것이다.

## 문제 원인

원인은 한 곳이다. `RelationshipTypeRdfWriter.addClassReferences` 가 `type.getDomain()` / `type.getRange()` 의 모든 `SemanticReference` 를 검사 없이 `rdfs:domain` / `rdfs:range` 객체로 쓴다 (`RelationshipTypeRdfWriter.java:85-95`).

- 같은 클래스가 이미 예약 어휘를 다루는 방법을 알고 있다. 술어(predicate), inverse, property chain, disjointWith 는 `OwlEntityDeclarations.isReservedVocabulary` 로 걸러서 생략하고 경고 로그를 남긴다 (`:56`, `:116`, `:138-150`). domain/range 만 이 필터를 거치지 않는다.
- `OwlEntityDeclarations.declare` 는 `isBuiltIn(iri)` 이면 선언을 건너뛴다 (`OwlEntityDeclarations.java:78-86`). 그래서 `declare(model, referencedClass, CLASS)` 호출은 지금 코드 기준으로 built-in IRI 에 `owl:Class` 타입을 붙이지 않는다(코드로 확인). 하지만 바로 다음 줄 `property.addProperty(predicate, referencedClass)` 는 조건 없이 실행되므로 `ex:p rdfs:domain xsd:string` 트리플이 그대로 남는다. built-in 어휘는 재정의·확장할 수 없다는 OWL 2 DL 규칙 위반은 이 트리플로 생긴다. 이슈 본문의 "클래스로 선언된다"는 이 호출 지점(`:92`)을 가리키는 것으로 보이며, 선언 자체는 `declare` 가 막고 있어 실제로 깨지는 것은 domain/range 트리플이다.
- 이 타입이 내보내기에 들어가는 조건: 관계 타입이 용어에 실제로 쓰였거나(`usedTypes`), domain/range 에 용어 클래스 IRI 가 하나라도 있어야 한다 (`GlossaryOntologyModelBuilder.java:163-170`). 이슈의 "올바른 IRI 를 함께 적은" 경우가 이 조건을 만족시키는 전형적 사례다. 즉 예약 IRI 하나만 걸러내고 나머지 참조는 그대로 써야 한다.
- 같은 문제가 `OntologyPropertyRdfWriter.write` 의 `reference(model, iri, ...)` 경로(`:32-42`)에도 있는지는 `reference` 구현을 읽지 못해 확인하지 못했다 (추정). 이슈 범위는 관계 타입 내보내기다.

## 결과

예약 IRI 를 domain/range 에 가진 관계 타입이 하나만 있어도 용어집 온톨로지 문서 전체가 OWL 2 DL 이 아니게 되어, OWL API 같은 규격 검사 도구가 문서 전체를 읽지 못한다. 한 타입의 설정 실수 하나가 용어집 내보내기 전체를 쓸 수 없게 만든다.

## 모듈 관계

- GlossaryResource.exportOntology → GlossaryOntologyExporter.export: `GET /{id}/exportOntology` 가 권한 확인 후 내보내기를 호출 (`GlossaryResource.java:829-845`)
- GlossaryOntologyExporter → RelationshipTypeResolver.list: 등록된 관계 타입 전부를 읽어 `GlossaryOntologySource` 에 담음 (`GlossaryOntologyExporter.java:95-97`)
- GlossaryOntologyExporter → GlossaryOntologyModelBuilder.build: 소스로 Jena `Model` 생성 (`:87`)
- GlossaryOntologyModelBuilder.addRelationshipTypes → RelationshipTypeRdfWriter.write: 관련 있는 관계 타입마다 호출 (`GlossaryOntologyModelBuilder.java:150-161`)
- RelationshipTypeRdfWriter.writeObjectProperty → RelationshipTypeRdfWriter.addClassReferences: domain/range 를 씀 [이슈 지점] (`RelationshipTypeRdfWriter.java:69-70`)
- RelationshipTypeRdfWriter.addClassReferences → OwlEntityDeclarations.declare: 클래스 선언 시도, built-in 이면 건너뜀 (`:92`)
- RelationshipTypeRdfWriter → OwlEntityDeclarations.isReservedVocabulary / isBuiltIn: 이미 술어, inverse, chain, disjoint 에서 쓰는 판별 함수
- GlossaryOntologyExporter → RdfGraphSerializer.asString: 모델을 Turtle, RDF/XML 등으로 직렬화 (`:160-162`)

## 동작 흐름

1. 사용자가 domain 에 `http://www.w3.org/2001/XMLSchema#string` 과 용어 클래스 IRI 를 함께 가진 관계 타입을 만든다. (이 값은 `RelationshipTypeMapper` 가 `SemanticReference` 로 저장한다. `RelationshipTypeMapper.java:37-38`)
2. 클라이언트가 `GET /api/v1/glossaries/{id}/exportOntology` 를 호출한다. `GlossaryResource.exportOntology` 가 권한을 확인하고 `GlossaryOntologyExporter.export` 를 부른다.
3. `GlossaryOntologyExporter.load` 가 용어집, 용어, 모든 관계 타입을 읽어 `GlossaryOntologySource` 를 만든다.
4. `GlossaryOntologyModelBuilder.addTermSemantics` 가 용어 관계를 쓰며 사용된 타입 이름을 모은 뒤 `addRelationshipTypes` 를 부른다. `isRelevant` 가 domain/range 의 용어 IRI 로 해당 타입을 포함시킨다.
5. `RelationshipTypeRdfWriter.write` 가 술어가 예약 어휘가 아니라서 `writeObjectProperty` 로 간다.
6. `addClassReferences(model, property, RDFS.domain, type.getDomain())` 가 참조마다 `declare(... CLASS)` 를 부른다. xsd IRI 는 built-in 이라 선언은 건너뛴다.
7. [증상 발생] 같은 반복에서 `property.addProperty(RDFS.domain, xsd:string)` 이 무조건 실행되어 예약 IRI 가 domain 에 들어간다. range 도 같다.
8. `RdfGraphSerializer` 가 모델을 문자열로 직렬화해 응답한다. OWL 2 DL 검사 도구는 이 문서를 거부한다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/RelationshipTypeRdfWriter.java

- 종류: 패키지 전용 변환기 클래스
- 역할: 관계 타입을 OWL object property 로 투영한다. 예약 어휘 술어를 가진 타입은 object property 로 만들지 않고 그 술어의 원래 의미를 유지한다.
- 입력: `write(Model, RelationshipType)`, 생성자에 모든 관계 타입 목록
- 동작: `write` 가 술어가 예약 어휘인지 확인한 뒤 `writeObjectProperty` 에서 선언, label, comment, characteristics, domain, range, disjoint, inverse, chain, deprecation 을 차례로 쓴다. inverse/chain/disjoint 는 예약 어휘를 걸러내고 `isProjectable` 이 경고를 남긴다.
- 출력: `Model` 에 트리플 추가
- 이슈 관계: **고칠 곳.** `addClassReferences` 만 예약 IRI 를 걸러내지 않는다. 걸러낼 때 기존 `isProjectable` 처럼 경고를 남기는 패턴이 이미 있다.

```java
85  private static void addClassReferences(
86      final Model model,
87      final Resource property,
88      final Property predicate,
89      final Set<SemanticReference> references) {
90    for (final SemanticReference reference : setOrEmpty(references)) {
91      final Resource referencedClass = model.createResource(reference.getIri().toString());
92      OwlEntityDeclarations.declare(model, referencedClass, EntityKind.CLASS);
93      property.addProperty(predicate, referencedClass);   // 문제: 예약 IRI 도 그대로 추가
94    }
95  }
```

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/OwlEntityDeclarations.java

- 종류: 유틸리티(정적 메서드)
- 역할: OWL 2 선언을 한 곳에서 만든다. RDF, RDFS, OWL, XSD 는 선언하지 않는다. SKOS 는 SKOS 참조 어휘가 정한 종류를 유지한다.
- 입력: `Model`, IRI 또는 `Resource`, 요청한 `EntityKind`
- 동작: `isBuiltIn(iri)` 는 네임스페이스 접두 비교 (`:95-97`), `isReservedVocabulary` 는 built-in 에 SKOS 를 더한다 (`:104-106`). `declare` 는 built-in 이면 아무것도 하지 않는다.
- 출력: 선언 트리플
- 이슈 관계: 전제가 되는 곳. 이슈가 말하는 예약 범위(RDF, RDFS, OWL, XSD)는 `isBuiltIn` 과 같다. `isReservedVocabulary` 는 SKOS 까지 포함하므로 domain/range 에 쓰면 `skos:Concept` 같은 정상 클래스까지 빠진다. 어느 쪽을 쓸지 결정해야 한다.

```java
78  public static void declare(final Model model, final String iri, final EntityKind requested) {
79    if (!isBuiltIn(iri)) {
80      final EntityKind kind = isSkos(iri) ? SKOS_KINDS.getOrDefault(iri, requested) : requested;
81      final Resource entity = model.createResource(iri).addProperty(RDF.type, kind.declarationType);
...
86  }
```

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/GlossaryOntologyModelBuilder.java

- 종류: 모델 빌더
- 역할: 용어집, 용어 계층, 매핑, 용어 관계, 관련 관계 타입을 Jena `Model` 로 만든다.
- 입력: `GlossaryOntologySource`, `includeRelations`
- 동작: `addRelationshipTypes` 가 `isRelevant` 를 통과한 관계 타입에 `RelationshipTypeRdfWriter.write` 를 호출한다. `isRelevant` 는 사용된 타입이거나 domain/range 에 용어 IRI 가 있는 타입이다.
- 출력: 완성된 `Model`
- 이슈 관계: 이 타입이 내보내기에 포함되는 경로. `isRelevant` 는 `reference.getIri()` 만 보므로 예약 IRI 가 섞여 있어도 판단은 바뀌지 않는다. 직접 고칠 필요는 낮다.

```java
163  private static boolean isRelevant(
164      final RelationshipType type, final Set<String> usedTypes, final Set<String> termIris) {
165    return usedTypes.contains(type.getName())
166        || type.getDomain().stream()
167            .anyMatch(reference -> termIris.contains(reference.getIri().toString()))
```

### openmetadata-service/src/main/java/org/openmetadata/service/rdf/GlossaryOntologyExporter.java

- 종류: 서비스
- 역할: 용어집을 DB 에서 읽어 온톨로지로 직렬화한다.
- 입력: 용어집 id, 포맷, `includeRelations`
- 동작: `load` → `modelBuilder.build` → `mergeAnnex` → `RdfGraphSerializer.asString`
- 출력: 직렬화된 문자열
- 이슈 관계: 진입점. 수정 대상 아님.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/glossary/GlossaryResource.java

- 종류: REST 리소스
- 역할: `GET /{id}/exportOntology` 제공 (`:820-845`)
- 이슈 관계: 이슈 재현의 호출 지점. 수정 대상 아님.

### openmetadata-service/src/test/java/org/openmetadata/service/rdf/GlossaryOntologyModelBuilderTest.java

- 종류: 단위 테스트
- 역할: 예약 어휘가 속성 특성으로 선언되지 않는지(`:100`), 예약 어휘 술어의 축이 생략되는지(`:187`) 검사하고 OWL API 게이트로 OWL 2 DL 을 확인한다 (`:205`).
- 이슈 관계: domain/range 예약 IRI 테스트를 여기에 추가하는 것이 자연스럽다 (추정).

## 추가로 확인할 점

- `OntologyPropertyRdfWriter.reference(...)` 가 예약 IRI 를 어떻게 처리하는지 읽지 못했다. 같은 결함이 온톨로지 속성 내보내기에도 있는지 확인이 필요하다.
- 예약 범위를 `isBuiltIn`(RDF/RDFS/OWL/XSD) 으로 할지 `isReservedVocabulary`(SKOS 포함)로 할지는 이슈 문구상 전자로 읽히지만, 확정은 구현자의 판단이다.
- 저장 시점(`RelationshipTypeValidator`)에 예약 IRI 를 막는지는 확인하지 못했다. `domain`/`range` 관련 검증 코드를 찾지 못했다.
- 실제 OWL 2 DL 검사 도구에서의 동작은 실행해 보지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/rdf/RelationshipTypeRdfWriter.java: 관계 타입을 OWL 로 쓰는 곳, domain/range 처리 위치
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/OwlEntityDeclarations.java: `isBuiltIn`, `isReservedVocabulary`, `declare`
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/GlossaryOntologyModelBuilder.java: 관계 타입 선택(`isRelevant`)과 모델 조립
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/GlossaryOntologyExporter.java: 내보내기 진입 서비스
- openmetadata-service/src/main/java/org/openmetadata/service/resources/glossary/GlossaryResource.java: `exportOntology` 엔드포인트
- openmetadata-service/src/main/java/org/openmetadata/service/rdf/OntologyPropertyRdfWriter.java: 비슷한 domain/range 쓰기 경로(추가 확인 대상)
- openmetadata-service/src/test/java/org/openmetadata/service/rdf/GlossaryOntologyModelBuilderTest.java: 예약 어휘 관련 기존 테스트
