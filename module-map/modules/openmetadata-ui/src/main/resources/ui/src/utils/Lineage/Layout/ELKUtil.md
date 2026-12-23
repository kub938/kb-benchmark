# openmetadata-ui/src/main/resources/ui/src/utils/Lineage/Layout/ELKUtil

리니지 레이아웃에 쓰는 ELK 엔진 래퍼 ELKUtil. elkjs 인스턴스를 만들어 ElkLayoutUtils 가 불러 쓰도록 노출한다.

## ELKUtil.ts
- 설명: elkjs layered 옵션(LAYER_SWEEP, BRANDES_KOEPF 등)을 정의하고 layoutGraph 로 레이아웃을 실행한다. 같은 출발·도착 쌍의 엣지는 하나로 합친다. 모델 순서 옵션은 없다. ElkLayoutUtils 가 지연 로딩해 쓴다.
- 이 파일을 씀 (3): ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts
