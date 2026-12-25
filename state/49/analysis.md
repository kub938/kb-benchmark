## 문제

Context Center 파일(`ContextFile`)을 `PUT /api/v1/contextCenter/drive/files` 로 수정하면 저장돼 있던 `shareConfig`(Private/Shared) 가 지워져 파일이 조직 전체에 공개된다. PUT 본문(`CreateContextFile`)에는 공유 설정 항목이 없어서 요청자는 이 변경을 알 수 없다. 재현: 파일을 비공개로 바꾼 뒤 설명만 담아 PUT → 다른 일반 사용자가 파일과 그 파일에서 만들어진 메모리를 볼 수 있다.

## 문제 원인

원인은 서로 이어진 세 단계다.

1. PUT 본문에는 `shareConfig` 가 없다. `ContextFileMapper.createToEntity` 는 `CreateContextFile` 을 새 `ContextFile` 로 복사하면서 `shareConfig` 를 채우지 않으므로 `updated.getShareConfig()` 는 `null` 이다. (`ContextFileMapper.java:14-30`, `ContextFileResource.java:464-473`)
2. PUT 병합이 `shareConfig` 를 보존하지 않는다. `ContextFileUpdater` 생성자의 `keepStoredContent` 는 `assetId`, `headContentId` 만 `original` 에서 옮기고, `updateRelatedEntities` 는 PUT 일 때 `relatedEntities` 를 보존하지만 `shareConfig` 에는 그런 처리가 없다. 그래서 `entitySpecificUpdate` 의 `recordChange("shareConfig", original, updated, true)` 가 `원래 값 → null` 을 변경으로 기록하고, 그 상태로 저장된다. (`ContextFileRepository.java:856-870`, `887-888`, `893-896`)
3. `null` 은 "공개"로 해석된다. `ContextFileVisibility.isOrgWide` 는 `shareConfig == null` 이면 `true` 라서 `visibleTo` 가 모든 사용자에게 파일을 보여 준다. 이어서 `followSharing` 이 `wasOrgWide(false) → orgWide(true)` 전환을 보고 `MemorySourceSharing.followSourceOpening` 을 호출해 연결된 메모리가 다시 파일을 출처로 드러내게 하고 검색 문서도 갱신한다. (`ContextFileVisibility.java:44-47`, `79-84`, `ContextFileRepository.java:912-923`, `MemorySourceSharing.java:46-54`)

PATCH 쪽은 정상이다. 공유 설정 변경은 `touchesSharing` 과 `requireOwnerToRestrict` 로 가드되고 JSON Patch 로만 바뀐다. `shareConfig` 를 지우는 PATCH 는 의도된 동작이다.

## 결과

비공개이거나 일부에게만 공유한 파일이 설명만 PUT 해도 조직 전체에 공개되고, 그 파일에서 만들어진 메모리의 출처 공개 범위와 검색 문서도 함께 열린다. 변경 기록에도 `shareConfig` 삭제가 남는다. 소유자가 아닌 사용자가 PUT 으로도 소유자 전용 가드(`requireOwnerToRestrict`)를 우회해 공개 범위를 바꾸는 셈이다.

## 모듈 관계

- ContextFileResource.createOrUpdate → ContextFileMapper.createToEntity: PUT 본문을 엔티티로 변환, `shareConfig` 를 채우지 않음
- ContextFileResource.createOrUpdate → EntityResource.createOrUpdate → EntityRepository.createOrUpdate → ContextFileRepository.getUpdater: 기존 파일이 있으면 `ContextFileUpdater` 로 갱신 (EntityRepository 내부 호출 경로는 `EntityUpdater.update()` 위치만 확인, 중간 메서드는 추정)
- ContextFileRepository.ContextFileUpdater [이슈 지점] → ContextFileVisibility.isOrgWide: 공유 설정 전환(`wasOrgWide`, `requested`) 판단
- ContextFileRepository.ContextFileUpdater [이슈 지점] → MemorySourceSharing.followSourceOpening: 공개 전환으로 보고 연결 메모리를 따라 열고 검색 문서 갱신
- ContextFileResource.patch → ContextFileVisibility.touchesSharing / requireOwnerToRestrict: PATCH 의 공유 설정 가드(정상 경로)
- ContextFileVisibility → ContextMemoryVisibility: 주체(principal) 매칭 공유
- ContextFileRepository.ContextFileUpdater → contextFile.json `shareConfig` (`../context/contextMemory.json#/definitions/shareConfig`): 스키마 정의

## 동작 흐름

1. 소유자가 파일을 업로드하고 PATCH 로 `/shareConfig` 를 `visibility=PRIVATE` 로 바꾼다. `isOrgWide(original)` 은 `false` 가 된다.
2. 다른 일반 사용자는 `ContextFileVisibility.enforceVisibility` 때문에 파일을 볼 수 없다.
3. 누군가 `PUT /api/v1/contextCenter/drive/files` 로 같은 이름의 파일을 설명만 바꿔 보낸다.
4. `ContextFileMapper.createToEntity` 가 `ContextFile` 을 만든다. `shareConfig` 는 `null` 이다.
5. 이미 있는 파일이므로 `ContextFileUpdater(original, updated, PUT)` 가 만들어진다. 생성자가 `assetId`, `headContentId` 만 보존하고 `wasOrgWide = false` 를 기록한다. `[이슈 지점]`
6. `entitySpecificUpdate` 가 `recordChange("shareConfig", PRIVATE설정, null, true)` 로 변경을 기록한다. `[증상 발생]`
7. `followSharing` 이 `isOrgWide(requested)` 를 `true` 로 보고 `followSourceOpening` 을 호출해 메모리가 파일을 다시 출처로 드러내고 검색 문서를 갱신한다. `[증상 발생]`
8. 갱신된 JSON 에서 `shareConfig` 가 사라진 채 저장된다.
9. 다른 일반 사용자가 파일을 열면 `isOrgWide` 가 `true` 라서 파일이 보이고, 메모리도 보인다. `[증상 발생]`

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ContextFileRepository.java

- 종류: 저장소(Repository) + 내부 클래스 `ContextFileUpdater`
- 역할: `ContextFile` 저장·조회와 PUT/PATCH 갱신 시 변경 기록, 폴더·연결 자산 갱신, 공유 설정 변경에 따른 메모리 후속 처리를 한다.
- 입력: `original`(저장된 파일), `updated`(PUT 이면 매퍼가 만든 엔티티, PATCH 이면 패치 적용 결과), `operation`
- 동작: 생성자에서 `keepStoredContent` 로 `assetId`, `headContentId` 를 보존하고 `requested = updated`, `wasOrgWide = isOrgWide(original)` 을 잡는다. `entitySpecificUpdate` 가 필드별 `recordChange` 를 하고 `followSharing`, `updateFolder`, `updateRelatedEntities` 를 부른다. `updateRelatedEntities` 만 PUT 에서 `null` 이면 원본을 보존한다.
- 출력: 저장된 파일, `ChangeDescription`, 메모리 후속 처리
- 이슈 관계: 고칠 곳. PUT 에서 `updated.getShareConfig() == null` 이면 `original` 의 값을 유지해야 한다. `followSharing` 이 `requested` 를 늦게 읽으므로 보존은 `followSharing` 과 `recordChange` 보다 먼저, 생성자(`keepStoredContent` 근처)나 `entitySpecificUpdate` 앞에서 해야 한다.

```java
867    private static void keepStoredContent(ContextFile original, ContextFile updated) {
868      updated.setAssetId(original.getAssetId());
869      updated.setHeadContentId(original.getHeadContentId());
870    }
...
887      recordChange("shareConfig", original.getShareConfig(), updated.getShareConfig(), true);
888      followSharing();
...
895      if (operation == Operation.PUT && updated.getRelatedEntities() == null) {
896        updated.setRelatedEntities(original.getRelatedEntities());
```

문제 줄은 867-870(shareConfig 보존 없음)과 887-888(null 을 변경으로 기록하고 공개 전환으로 처리)이다. 895-896 의 PUT 보존 패턴이 해법의 선례다. `moveContextFile` 은 `Operation.PUT` 으로 같은 updater 를 쓰지만 `updated` 가 `original` 의 deepCopy 라 `shareConfig` 가 유지된다(`ContextFileRepository.java:803-824`). PATCH 로 `shareConfig` 를 지우는 경우는 `operation` 이 PATCH 라서 영향이 없어야 한다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/drive/ContextFileMapper.java

- 종류: 매퍼
- 역할: `CreateContextFile` 을 `ContextFile` 로 바꾼다.
- 입력/출력: `CreateContextFile`, 사용자 이름 → `ContextFile`
- 동작: 태그, 파일 형식, 폴더, 처리 상태, 출처만 복사한다. `shareConfig` 는 설정하지 않는다.
- 이슈 관계: `updated.shareConfig == null` 의 출발점. 요청 스키마에 공유 설정이 없는 것은 의도이므로 매퍼가 아니라 updater 에서 보존하는 편이 안전하다.

### openmetadata-service/src/main/java/org/openmetadata/service/resources/drive/ContextFileResource.java

- 종류: REST 리소스
- 역할: 파일 CRUD, 업로드, 이동 등을 제공한다.
- 동작: `createOrUpdate`(PUT, 464-473)가 매퍼 결과를 `EntityResource.createOrUpdate` 에 넘긴다. `patch`(475-492)는 보이는 파일인지 확인하고 `touchesSharing` 이면 `requireOwnerToRestrict` 를 실행한다.
- 이슈 관계: PUT 에는 PATCH 와 같은 공유 가드가 없다. 보존이 되면 PUT 은 공유 범위를 바꾸지 못하므로 가드가 필요 없다. 다만 PUT 이 보이지 않는 파일을 갱신하는지 여부는 확인하지 못했다(추정: 별도 가드 없음).

### openmetadata-service/src/main/java/org/openmetadata/service/resources/drive/ContextFileVisibility.java

- 종류: 가시성 규칙 유틸
- 역할: `shareConfig` 로 파일을 볼 수 있는 사람을 정한다.
- 동작: `isOrgWide` 는 `shareConfig` 가 `null` 이거나 visibility 가 `null`/`ENTITY` 면 `true`. `visibleTo` 는 관리자, 조직 공개, 소유자, 공유 대상이면 허용한다.
- 이슈 관계: 전제가 되는 규칙. `null` 을 "공개"로 보는 것이 설계이므로(44-47 주석) 값 자체를 지우지 않는 것이 해법이다. 메모리 쪽 가시성은 `ContextMemoryVisibility` 와 규칙을 공유한다.

```java
79   public static boolean isOrgWide(ContextFile file) {
80     MemoryShareConfig share = file.getShareConfig();
81     return share == null
82         || share.getVisibility() == null
83         || share.getVisibility() == MemoryVisibility.ENTITY;
84   }
```

### openmetadata-service/src/main/java/org/openmetadata/service/context/center/MemorySourceSharing.java

- 종류: 서비스
- 역할: 파일 공개 범위가 바뀔 때 파일에서 만들어진 메모리를 따라가게 한다.
- 동작: `followSourceRestriction`(31)은 제한 쪽, `followSourceOpening`(46)은 공개 쪽 처리를 하고 연결된 메모리의 검색 문서를 갱신한다.
- 이슈 관계: 영향받는 곳. 공유 설정이 그대로면 호출되지 않아야 한다.

### openmetadata-spec/src/main/resources/json/schema/entity/data/contextFile.json

- 종류: 스키마
- 역할: `shareConfig`(184-187)를 `../context/contextMemory.json#/definitions/shareConfig` 로 정의한다. `CreateContextFile` 에는 이 항목이 없다.
- 이슈 관계: API 계약. 요청 항목을 추가하지 않고 서버가 보존하는 쪽이 이슈의 기대 결과와 맞다.

## 추가로 확인할 점

- `EntityRepository.createOrUpdate` 에서 `getUpdater` 까지 이어지는 중간 호출과 consolidation 이 `original`/`updated` 를 어떻게 다시 만드는지는 읽지 않았다. 보존 위치를 정할 때 `requested`/`original` 이 갈아 끼워지는지 확인해야 한다.
- PUT 이 새 파일을 만드는 경로(`original` 없음)는 영향이 없다고 추정한다.
- 기존 테스트(`ContextFileVisibilityTest`, `ContextHistoryVisibilityIT`, `ContextMemoryIT`)가 PUT 으로 `shareConfig` 를 지우는 동작을 기대하는지는 확인하지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/ContextFileRepository.java: PUT/PATCH 갱신기 `ContextFileUpdater`, 공유 전환 후속 처리
- openmetadata-service/src/main/java/org/openmetadata/service/resources/drive/ContextFileMapper.java: PUT 본문 → 엔티티 변환(`shareConfig` 없음)
- openmetadata-service/src/main/java/org/openmetadata/service/resources/drive/ContextFileResource.java: PUT/PATCH 엔드포인트와 PATCH 공유 가드
- openmetadata-service/src/main/java/org/openmetadata/service/resources/drive/ContextFileVisibility.java: `isOrgWide` 와 가시성 규칙
- openmetadata-service/src/main/java/org/openmetadata/service/context/center/MemorySourceSharing.java: 공유 전환에 따른 메모리 처리
- openmetadata-spec/src/main/resources/json/schema/entity/data/contextFile.json: `shareConfig` 스키마
- openmetadata-service/src/test/java/org/openmetadata/service/resources/drive/ContextFileVisibilityTest.java: 가시성 단위 테스트(회귀 테스트 후보)
- openmetadata-integration-tests/src/test/java/org/openmetadata/it/tests/ContextHistoryVisibilityIT.java: 이력 가시성 통합 테스트(회귀 테스트 후보)
