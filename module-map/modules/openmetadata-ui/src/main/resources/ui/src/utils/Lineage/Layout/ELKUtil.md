# openmetadata-ui/src/main/resources/ui/src/utils/Lineage/Layout/ELKUtil

리니지 레이아웃에 쓰는 ELK 엔진 래퍼 ELKUtil. elkjs 인스턴스를 만들어 ElkLayoutUtils 가 불러 쓰도록 노출한다.

## ELKUtil.ts
- 설명: ELK layered 알고리즘 설정과 layoutGraph. 병렬 엣지를 합쳐 ELK 에 넘기며 LAYER_SWEEP 교차 최소화를 쓴다. considerModelOrder 같은 입력 순서 유지 옵션은 없다. ElkLayoutUtils.getELKLayoutedElements 가 지연 로딩해 부른다.
- 이 파일을 씀 (3): ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts
