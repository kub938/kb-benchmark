## 문제

데이터 제품의 Input/Output Ports 탭 안 "Port Lineage" 그래프에서 포트 노드가 자산 이름 아래에 서비스 이름(`mysql`)만 보이고 `mysql / shop_db / shop` 같은 전체 경로 breadcrumb 가 나오지 않는다. 테이블이 dbt 모델이어도 일반 lineage 에 나오는 dbt 아이콘이 없다. 포트 lineage 를 펼치기만 하면 재현된다.

## 문제 원인

원인은 한 곳이다. `PortNode` 가 `LineageNodeLabelV1` 에 노드를 넘길 때 `entityType` 필드를 지우고 `type` 필드에만 넣는다.

1. `PortNode.component.tsx:23` 에서 `const { entityType: _, ...portWithoutEntityType } = port;` 로 `entityType` 을 버린다.
2. `PortNode.component.tsx:59` 에서 `node={{ ...portWithoutEntityType, id, type: port.entityType ?? '' }}` 로 넘긴다. `LineageNodeType`(`interface/lineage.interface.ts:94`)은 `EntityReference` 의 `type` 과 별개로 `entityType` 을 읽는 타입이다.
3. `LineageNodeLabelV1.tsx` 의 `EntityLabel` 은 모든 판단을 `node.entityType` 으로 한다.
   - breadcrumb: `LineageNodeLabelV1.tsx:131-135` 가 `getEntityBreadcrumbs(node, node.entityType, false)` 를 부른다. `entityType` 이 `undefined` 이면 `EntityBreadcrumbPureUtils.ts:329-335` 에서 `breadcrumbBuilders` 에 맞는 항목이 없어 `getBreadcrumbForEntitiesWithServiceOnly`(`EntityDataBreadcrumbUtils.ts:166`)로 떨어진다. 이 함수는 service 하나만 돌려주므로 `mysql` 만 남는다. `EntityType.TABLE` 일 때 쓰는 `getBreadcrumbForTable`(`EntityDataBreadcrumbUtils.ts:32`)은 service, database, databaseSchema 를 모두 돌려준다.
   - dbt 아이콘: `LineageNodeLabelV1.tsx:114-118` 의 `showDbtIcon` 이 `node.entityType === EntityType.TABLE` 을 요구하므로 항상 `false` 다.
   - 서비스 아이콘: `getServiceIcon(node)`(`EntityServiceIconUtils.tsx:20-43`)도 `source.entityType` 으로 분기한다 (추정: 같은 이유로 일반 lineage 와 다른 아이콘이 나올 수 있다).
   - 푸터(컬럼 수, 타입 배지): `getEntityChildrenAndLabel`(`EntityLineageNodeUtils.ts:165`)이 `node.entityType` 으로 resolver 를 고르는데 값이 없어 `childrenCount` 가 0 이다 (추정: 푸터가 안 나온다).
4. 일반 lineage 는 `CustomNodeV1` 이 `node` 를 `entityType` 이 살아 있는 채로 넘긴다(`CustomNodeV1.component.tsx:406`). 그래서 같은 `LineageNodeLabelV1` 인데 결과가 다르다.

단계 3의 여러 증상은 모두 단계 1~2의 같은 원인에서 나온다. 서로 독립된 원인이 아니다.

## 결과

데이터 제품 사용자가 포트 lineage 에서 어느 DB/스키마의 테이블인지 구분하지 못한다. 서비스와 테이블 이름이 같은 포트가 여럿이면 서로 구별되지 않는다. 자산 종류별 표시(dbt 아이콘 등)도 일반 lineage 와 달라진다.

## 모듈 관계

- InputOutputPortsTab.component.tsx → rest/dataProductAPI.ts: `getDataProductPortsView` 가 `GET .../name/{fqn}/portsView` 를 호출한다
- InputOutputPortsTab.component.tsx → PortsLineageView.component.tsx: `ReactFlowProvider` 안에서 렌더하며 `lineageInputPortsData`, `lineageOutputPortsData` 를 `_source: entity` 형태로 감싸 넘긴다
- PortsLineageView.component.tsx → PortNode.component.tsx: `nodeTypes.portNode` 로 렌더하며 `data.port` 에 `_source` 를 넣는다
- PortNode.component.tsx → LineageNodeLabelV1.tsx: `node` 를 만들어 넘긴다 [이슈 지점]
- LineageNodeLabelV1.tsx → utils/EntityBreadcrumbPureUtils.ts: `getEntityBreadcrumbs(node, node.entityType)` 로 breadcrumb 를 만든다 (`entityType` 이 없으면 service 만 나온다)
- EntityBreadcrumbPureUtils.ts → utils/EntityDataBreadcrumbUtils.ts: `getBreadcrumbForTable` 또는 `getBreadcrumbForEntitiesWithServiceOnly` 를 고른다
- LineageNodeLabelV1.tsx → utils/EntityServiceIconUtils.tsx: `getServiceIcon(node)`
- LineageNodeLabelV1.tsx → utils/EntityLineageNodeUtils.ts: `getEntityChildrenAndLabel(node)`
- CustomNodeV1.component.tsx → LineageNodeLabelV1.tsx: 일반 lineage 에서 `node` 를 그대로 넘긴다 (정상 비교 대상)

## 동작 흐름

1. 사용자가 데이터 제품의 Input/Output Ports 탭에서 "Port Lineage" 아코디언을 펼친다. `isLineageExpanded` 가 `true` 가 된다.
2. `InputOutputPortsTab` 의 effect(`:587-591`)가 `fetchLineageData` 를 부른다. `getDataProductPortsView(dataProductFqn)` 로 포트 목록을 받아 `{ _source: entity }` 로 감싸 state 에 저장한다.
3. `PortsLineageView.buildNodesAndEdges`(`:74`)가 포트마다 `type: 'portNode'` 노드를 만들고 `data.port = port` 로 넣는다.
4. React Flow 가 `PortNode` 를 렌더한다. `PortNode` 가 `port` 에서 `entityType` 을 빼고 `type: port.entityType` 으로 바꿔 `LineageNodeLabelV1` 에 `node` 로 넘긴다. [증상 발생: 여기서 `node.entityType` 이 사라진다]
5. `EntityLabel` 이 `getEntityBreadcrumbs(node, undefined, false)` 를 부른다. 맞는 builder 가 없어 service 만 있는 breadcrumb 이 나온다. [증상 발생]
6. `showDbtIcon` 이 `false` 라 dbt 아이콘이 그려지지 않는다. [증상 발생]
7. 화면에는 테이블 이름 아래 `mysql` 만 보인다.

## 모듈별 상세

### openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/PortsLineageView/PortNode.component.tsx

- 종류: React 컴포넌트 (React Flow 커스텀 노드)
- 역할: 포트 한 개를 lineage 노드로 그린다. 좌우 `Handle` 과 `LineageNodeLabelV1` 라벨을 둔다.
- 입력: `data: { port, isInputPort, handleId, onPortClick }`, `id`
- 동작: `port` 에서 `entityType` 을 빼고 나머지를 `LineageNodeLabelV1` 의 `node` 로 넘기며 `type` 에 `entityType` 을 넣는다.
- 출력: `.lineage-node` 요소
- 이슈 관계: 고칠 곳이다.

```tsx
23	  const { entityType: _, ...portWithoutEntityType } = port;
...
58	          <LineageNodeLabelV1
59	            node={{ ...portWithoutEntityType, id, type: port.entityType ?? '' }}
60	            onEntityClick={onPortClick ? handleNameClick : undefined}
61	          />
```

23번 줄이 `entityType` 을 버리고, 59번 줄이 `type` 에만 넣는다. 라벨은 `type` 이 아니라 `entityType` 을 읽는다.

### openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage/LineageNodeLabelV1.tsx

- 종류: 컴포넌트 (일반 lineage 와 포트 lineage 가 공유)
- 역할: 노드 이름, 서비스 아이콘, breadcrumb, dbt/삭제 아이콘, 컬럼 푸터를 그린다.
- 입력: `node: LineageNodeType`, `onEntityClick`, 푸터 관련 props
- 동작: `node.entityType` 으로 dbt 아이콘 여부, breadcrumb, 푸터를 결정한다. `node.isTempTable` 이면 breadcrumb 를 비운다.
- 출력: 라벨 DOM
- 이슈 관계: 이 파일 자체는 정상이다. 입력의 `entityType` 이 없어서 증상이 난다. 단 `PortNode` 가 아니라 이 파일을 고치는 선택지도 있어 영향 범위를 확인해야 한다 (일반 lineage 와 공유).

```tsx
112	  const { showDeletedIcon, showDbtIcon } = useMemo(() => {
113	    return {
114	      showDbtIcon:
115	        !node.deleted &&
116	        node.entityType === EntityType.TABLE &&
117	        (node as Table)?.dataModel?.modelType === ModelType.Dbt &&
...
131	        : getEntityBreadcrumbs(
132	            node as unknown as Table,
133	            node.entityType as EntityType,
134	            false
135	          )
```

### openmetadata-ui/src/main/resources/ui/src/utils/EntityBreadcrumbPureUtils.ts

- 종류: 유틸 함수
- 역할: `entityType` 별로 breadcrumb builder 를 골라 `BreadcrumbLink[]` 를 만든다.
- 입력: `entity`, `entityType`, `includeCurrent`
- 동작: `breadcrumbBuilders[entityType]` 가 없으면 `getBreadcrumbForEntitiesWithServiceOnly` 를 쓴다.
- 이슈 관계: `entityType` 이 `undefined` 일 때 service 만 돌려주는 폴백이 증상을 만든다. 고칠 필요는 없다.

```ts
329	  const builder = getOwnHandler(breadcrumbBuilders, entityType);
330
331	  return (
332	    builder ??
333	    (() =>
334	      getBreadcrumbForEntitiesWithServiceOnly(entity as Topic, includeCurrent))
335	  )();
```

### openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/PortsLineageView/PortsLineageView.component.tsx

- 종류: 컴포넌트
- 역할: 데이터 제품과 입력/출력 포트를 React Flow 그래프로 배치한다.
- 입력: `dataProduct`, `inputPortsData`, `outputPortsData`, `onPortClick` 등
- 동작: 포트마다 `portNode` 노드를 만들고 `data.port = portData._source` 를 넣는다(`:99`, `:109-118`). 노드 `data.label` 은 `getEntityName(port)` 다.
- 이슈 관계: `port` 에 `entityType` 이 들어 있다는 전제로 쓴다. 이 파일 수정은 필요 없을 가능성이 높다.

### openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/InputOutputPortsTab.component.tsx

- 종류: 컴포넌트
- 역할: 포트 목록 두 개와 포트 lineage 아코디언을 배치하고 포트 데이터를 불러온다.
- 동작: `getDataProductPortsView` 응답의 `data` 를 `_source` 로 감싼다(`:464-474`).
- 이슈 관계: 데이터 공급 경로다. 서버 응답에 `entityType`, `service`, `database`, `databaseSchema`, `dataModel` 이 들어 있는지는 코드로 확인하지 못했다.

### openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage/CustomNodeV1.component.tsx

- 종류: 컴포넌트 (일반 lineage 노드)
- 역할: 비교 대상이다. `LineageNodeLabelV1` 에 `node={node}` 를 그대로 넘긴다(`:406`).
- 이슈 관계: 수정 대상이 아니다. 같은 라벨 컴포넌트가 정상 동작하는 근거다.

## 추가로 확인할 점

- `GET /v1/dataProducts/name/{fqn}/portsView` 응답의 포트 항목에 `entityType`, `service`, `database`, `databaseSchema`, `dataModel` 이 실제로 들어 있는지는 이 분석에서 확인하지 못했다. 서버가 `EntityReference` 정도만 돌려주면 UI 만 고쳐서는 부족할 수 있다. (`DataProductPortsView` 스키마와 `DataProductRepository` 를 확인해야 한다. 이번 분석에서는 열어 보지 않았다.)
- `getServiceIcon` 과 `getEntityChildrenAndLabel` 이 포트 노드에서 실제로 어떻게 달라지는지는 화면에서 확인하지 않았다.
- 기존 테스트(`PortNode`, `PortsLineageView` 의 `*.test.tsx`)가 `type` 값을 기대하는지는 확인하지 않았다.

## 참고 파일

- openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/PortsLineageView/PortNode.component.tsx: 포트 노드. `entityType` 을 지우는 곳
- openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/PortsLineageView/PortsLineageView.component.tsx: 그래프와 노드 생성
- openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/PortsLineageView/PortsLineageView.types.ts: `PortNodeData` 타입
- openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab/InputOutputPortsTab.component.tsx: 포트 데이터를 불러옴
- openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage/LineageNodeLabelV1.tsx: 공유 노드 라벨
- openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityLineage/CustomNodeV1.component.tsx: 일반 lineage 노드 (정상 비교)
- openmetadata-ui/src/main/resources/ui/src/utils/EntityBreadcrumbPureUtils.ts: breadcrumb builder 선택
- openmetadata-ui/src/main/resources/ui/src/utils/EntityDataBreadcrumbUtils.ts: 테이블 전체 경로와 service 전용 breadcrumb
- openmetadata-ui/src/main/resources/ui/src/utils/EntityServiceIconUtils.tsx: `entityType` 별 서비스 아이콘
- openmetadata-ui/src/main/resources/ui/src/utils/EntityLineageNodeUtils.ts: `entityType` 별 children resolver
- openmetadata-ui/src/main/resources/ui/src/rest/dataProductAPI.ts: `getDataProductPortsView`
- openmetadata-ui/src/main/resources/ui/src/interface/lineage.interface.ts: `LineageNodeType`
