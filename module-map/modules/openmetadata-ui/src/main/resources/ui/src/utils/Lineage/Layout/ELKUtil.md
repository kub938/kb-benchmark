# openmetadata-ui/src/main/resources/ui/src/utils/Lineage/Layout/ELKUtil

리니지 레이아웃에 쓰는 ELK 엔진 래퍼 ELKUtil. elkjs 인스턴스를 만들어 ElkLayoutUtils 가 불러 쓰도록 노출한다.

## ELKUtil.ts
- 설명: elkjs 를 감싸는 ELKLayout. layered 알고리즘, 방향 RIGHT, LAYER_SWEEP 교차 최소화 옵션을 두며 모델 순서를 유지하는 옵션은 없다. layoutGraph 가 같은 source/target 쌍의 병렬 엣지를 합쳐 ELK 에 넘긴다. ElkLayoutUtils 가 동적 import 로 부른다.
- 이 파일을 씀 (3): ui:components/Lineage/LineageMap/ LineageMap.component.tsx; ui:utils/Lineage/Layout/ ElkLayoutUtils.ts; ui:utils/discovery/knowledge-graph/ knowledge-graph.utils.ts
