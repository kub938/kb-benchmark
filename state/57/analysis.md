## 문제

ODCS 문서의 `slaProperties` 에 `unit` 이 없는 `freshness` SLA 가 있고, 같은 문서에 freshness 품질 규칙도 있으면 가져오기와 미리보기(검증)가 모두 HTTP 500 으로 실패한다. 기대 동작은 SLA 와 품질 규칙의 충돌을 오류로 멈추지 않고 결과에 보고하며, 문서의 나머지는 계속 처리하는 것이다.

## 문제 원인

원인은 두 단계로 이어진다.

1. **단위 없는 SLA 가 그대로 저장된다.** `ODCSSlaMapper.applyFreshness` 는 `unit` 이 없으면 `usableUnit` 이 null 을 돌려주고, `isUnitUsable` 은 "원본 unit 이 null 이면 사용 가능" 으로 판단한다. 그래서 `RefreshFrequency` 가 `interval` 만 있고 `unit == null` 인 채로 `sla.refreshFrequency` 에 들어간다 (`ODCSSlaMapper.java:132-142`, `222-238`). 이 자체는 경고 없이 통과하는 의도된 동작처럼 보인다(추정: 다른 latency/retention 도 같은 패턴).
2. **충돌 메시지를 만들 때 NPE 가 난다.** `ODCSQualityRuleImporter.applyToSla` 는 SLA 에 이미 `refreshFrequency` 가 있고 freshness 규칙의 값과 다르면 `conflictWithTheSla` 로 충돌을 보고한다. `ODCSFreshness.isSameFrequency` 는 `unit` 을 비교하므로 `declared.unit == null` 이면 규칙의 unit 과 항상 달라 충돌 경로로 들어간다. 여기서 `ODCSFreshness.describe(declared)` 가 `frequency.getUnit().value()` 를 호출해 NullPointerException 이 발생한다 (`ODCSFreshness.java:65-67`, `ODCSQualityRuleImporter.java:147-169`).

가져오기(`apply`)와 미리보기(`preview`)가 모두 `mapRules → applyFreshness` 를 거치므로 두 경로가 같이 실패한다. 예외는 `ODCSImportAnalyzer` / `DataContractResource` 에서 잡히지 않고 500 으로 올라간다(추정: 해당 호출부에서 try/catch 를 확인하지 못함).

## 결과

올바른 ODCS 문서인데도 가져오기와 미리보기가 500 으로 끝나고, 문서의 다른 문제나 충돌 이유가 사용자에게 보고되지 않는다. 계약이 만들어지지 않아 사용자는 원인을 알 수 없다.

## 모듈 관계

- DataContractResource → ODCSQualityRuleImporter: 가져오기 시 `qualityRuleImporter.apply(...)` 호출 (`DataContractResource.java:1862`)
- ODCSImportAnalyzer → ODCSQualityRuleImporter: 미리보기 시 `qualityRules.preview(...)` 호출 (`ODCSImportAnalyzer.java:160`)
- ODCSQualityRuleImporter → ODCSQualityRuleMapper: `map(contract.getOdcsQualityRules(), target)` 로 규칙을 `SlaOutcome` 등으로 변환
- ODCSQualityRuleImporter → ODCSFreshness: `isSameFrequency`, `describe` 호출 [이슈 지점]
- ODCSFreshness → RefreshFrequency(스키마 생성 클래스): `getUnit().value()` 에서 null 역참조 [이슈 지점]
- ODCSSlaMapper → ContractSLA/RefreshFrequency: `toContractSla` 가 unit 이 null 인 `RefreshFrequency` 를 만든다 [이슈 지점]
- ODCSImportAnalyzer / DataContractResource → ODCSSlaMapper: ODCS 문서의 `slaProperties` 를 `contract.sla` 로 변환 (호출 위치는 이번에 확인하지 않음, 추정)
- ODCSFreshness → ODCSTimeUnits: 규칙 unit 정규화

## 동작 흐름

1. 사용자가 `slaProperties: [{property: freshness, value: 24}]` (unit 없음) 와 freshness 품질 규칙(예: 6 hour)이 있는 ODCS 문서로 가져오기 또는 미리보기를 요청한다.
2. 문서가 `DataContract` 로 변환되면서 `ODCSSlaMapper.toContractSla` 가 `RefreshFrequency{interval=24, unit=null}` 을 SLA 에 넣는다. 경고는 나오지 않는다.
3. `ODCSQualityRuleImporter.apply`/`preview` 가 `isRunnable`(테이블이고 규칙이 있음)을 통과해 `mapRules` 를 호출한다.
4. `ODCSQualityRuleMapper.map` 이 freshness 규칙을 `SlaOutcome(refreshFrequency = 6 hour)` 로 만든다.
5. `applyFreshness` → `applyToSla` 에서 `declared != null` 이고 `isSameFrequency` 가 unit 불일치로 false 를 돌려준다.
6. `conflictWithTheSla` 가 `ODCSFreshness.describe(declared)` 를 호출한다. [증상 발생] `getUnit()` 이 null 이라 NPE.
7. 예외가 처리되지 않고 HTTP 500 으로 응답한다. 이후 규칙 처리와 문서의 다른 이슈 보고는 일어나지 않는다.

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSFreshness.java

- 종류: 유틸리티 클래스
- 역할: freshness 규칙을 `RefreshFrequency` 로 바꾸고, 두 빈도를 비교하고, 사람이 읽는 문자열로 만든다.
- 입력: `ODCSQualityRule`, `RefreshFrequency`
- 동작: `describe` 는 `interval` 과 `unit` 이 항상 있다고 가정한다.
- 출력: `"24 hour(s)"` 형태의 문자열
- 이슈 관계: **고칠 곳.** unit 이 null 이면 NPE.

```java
65  static String describe(RefreshFrequency frequency) {
66    return String.format("%d %s(s)", frequency.getInterval(), frequency.getUnit().value());
67  }
```

66행의 `frequency.getUnit().value()` 가 문제다. `getInterval()` 도 null 이면 `%d` 는 "null" 로 출력되어 NPE 는 아니다.

### openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSQualityRuleImporter.java

- 종류: 서비스
- 역할: ODCS 품질 규칙을 테스트 케이스로 만들고, freshness 규칙은 계약 SLA 의 refresh frequency 로 반영한다.
- 입력: `Request(contract, ownedTestCaseIds, guard, user)`
- 동작: `mapRules` 후 `applyFreshness` 로 SLA 와 규칙을 대조한다. SLA 가 이미 다른 빈도를 가지면 `UnsupportedOutcome` 으로 보고한다.
- 출력: `List<ODCSRuleOutcome>`, 계약의 SLA 갱신
- 이슈 관계: **고칠 곳(또는 호출부).** 충돌 메시지 생성 시 null unit 을 처리하지 않는다.

```java
142  private static ODCSRuleOutcome applyToSla(DataContract contract, SlaOutcome freshness) {
145    RefreshFrequency declared = sla.getRefreshFrequency();
147    if (declared != null
148        && !ODCSFreshness.isSameFrequency(declared, freshness.refreshFrequency())) {
149      outcome = conflictWithTheSla(declared, freshness);
...
167            ODCSFreshness.describe(declared),
```

### openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSSlaMapper.java

- 종류: 변환기
- 역할: ODCS `slaProperties` 와 `ContractSLA` 사이를 변환하고, 표현할 수 없는 값은 경고로 보고한다.
- 입력: `List<ODCSSlaProperty>`, `ODCSImportIssues`
- 동작: `applyFreshness` 가 unit 이 없으면 null unit 의 `RefreshFrequency` 를 만든다.
- 출력: `ContractSLA`
- 이슈 관계: **전제가 되는 곳.** null unit 을 허용해 이슈의 입력을 만든다. 근본 수정을 여기서 할지(경고 후 제외 또는 기본 단위), `describe` 에서 방어할지는 설계 결정이다.

```java
132  private static void applyFreshness(ContractSLA sla, Entry entry) {
133    Integer interval = wholeNumber(entry);
134    String unit = usableUnit(entry, REFRESH_UNITS);
135    if (interval != null && isUnitUsable(entry, unit)) {
136      sla.setRefreshFrequency(
137          new RefreshFrequency()
138              .withInterval(interval)
139              .withUnit(unit == null ? null : RefreshFrequency.Unit.fromValue(unit)));
```

```java
236  private static boolean isUnitUsable(Entry entry, String normalizedUnit) {
237    return entry.property().getUnit() == null || normalizedUnit != null;
238  }
```

### openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSImportAnalyzer.java

- 종류: 서비스(미리보기/검증)
- 역할: 가져오기 전 검증 결과와 import report 를 만든다.
- 이슈 관계: 미리보기 경로의 호출부(`:160`). 예외가 전파되면 미리보기가 실패한다. 수정 후 충돌이 report 에 담기는지 확인할 곳.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/data/DataContractResource.java

- 종류: REST 리소스
- 역할: 가져오기 요청을 받아 `qualityRuleImporter.apply` 를 호출한다(`:1862`).
- 이슈 관계: 500 이 응답으로 나가는 지점. 직접 고칠 필요는 낮다(추정).

## 추가로 확인할 점

- `ODCSSlaMapper.toContractSla` 호출 위치와 `ContractSLA` 스키마에서 `unit` 이 필수인지(JSON 스키마의 `required`)는 확인하지 않았다.
- `ODCSImportAnalyzer` 와 `DataContractResource` 에서 예외를 잡는지 여부는 호출부 주변만 확인했다.
- `ODCSTestCaseBuilder.freshness` (`ODCSTestCaseBuilder.java:231`) 가 같은 `describe` 를 쓰는지 확인하지 않았다.
- latency/retention 도 unit 이 null 인 객체를 만들 수 있어, 같은 패턴의 문제가 다른 곳에 있는지는 확인하지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSFreshness.java: freshness 빈도 변환·비교·설명
- openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSQualityRuleImporter.java: 규칙을 SLA 에 반영하고 충돌 보고
- openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSSlaMapper.java: ODCS SLA ↔ ContractSLA 변환
- openmetadata-service/src/main/java/org/openmetadata/service/datacontract/odcs/ODCSImportAnalyzer.java: 미리보기 호출부
- openmetadata-service/src/main/java/org/openmetadata/service/resources/data/DataContractResource.java: 가져오기 호출부
- openmetadata-service/src/test/java/org/openmetadata/service/datacontract/odcs/ODCSQualityRuleImporterTest.java: 기존 freshness 충돌 테스트
- openmetadata-service/src/test/java/org/openmetadata/service/datacontract/odcs/ODCSSlaMapperTest.java: SLA 변환 테스트
