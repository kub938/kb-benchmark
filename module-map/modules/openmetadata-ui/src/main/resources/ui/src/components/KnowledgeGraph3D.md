# openmetadata-ui/src/main/resources/ui/src/components/KnowledgeGraph3D

RDF 지식 그래프를 3D로 그리는 화면. rdfGraphAdapter 가 노드와 관계를 변환하고, KnowledgeGraph3DScene, 패널, 범례, 컨트롤, 온톨로지 보기(ontologyView)를 구성한다.

## KnowledgeGraph3D.constants.ts
- 이 파일을 씀 (9): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx, KnowledgeGraph3D.utils.ts, KnowledgeGraph3DEdgePanel.tsx, KnowledgeGraph3DLegend.tsx, KnowledgeGraph3DPanel.tsx, KnowledgeGraph3DScene.tsx, nodeCanvas.ts, nodeRendering.ts, rdfGraphAdapter.ts
- 이 파일이 씀 (1): ui:components/KnowledgeGraph3D/ types.ts

## KnowledgeGraph3D.interface.ts
- 이 파일을 씀 (5): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx, KnowledgeGraph3DControls.tsx, KnowledgeGraph3DEdgePanel.tsx, KnowledgeGraph3DPanel.tsx, KnowledgeGraph3DScene.tsx
- 이 파일이 씀 (2): ui:components/KnowledgeGraph3D/ rdfGraphAdapter.ts, types.ts
- 쓰는 스키마 (1): schema:type/ entityReference.json

## KnowledgeGraph3D.tsx
- 이 파일을 씀 (1): ui:utils/ TableTabsUtils.tsx
- 이 파일이 씀 (18): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, KnowledgeGraph3D.interface.ts, KnowledgeGraph3D.utils.ts, KnowledgeGraph3DControls.tsx, KnowledgeGraph3DEdgePanel.tsx, KnowledgeGraph3DLegend.tsx, KnowledgeGraph3DPanel.tsx, KnowledgeGraph3DScene.tsx, ontologyView.ts, rdfGraphAdapter.ts, types.ts; ui:components/common/ErrorWithPlaceholder/ ErrorPlaceHolder.tsx; ui:components/common/Loader/ Loader.tsx; ui:constants/ constants.ts; ui:enums/ common.enum.ts; ui:rest/ rdfAPI.interface.ts, rdfAPI.ts; ui:utils/ ToastUtils.ts

## KnowledgeGraph3D.utils.ts
- 이 파일을 씀 (3): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx, KnowledgeGraph3DScene.tsx, ontologyView.ts
- 이 파일이 씀 (2): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, types.ts

## KnowledgeGraph3DControls.tsx
- 이 파일을 씀 (1): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx
- 이 파일이 씀 (6): ui-core:/ index.ts; ui-core:components/base/button-group/ button-group.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/checkbox/ checkbox.tsx; ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.interface.ts, types.ts

## KnowledgeGraph3DEdgePanel.tsx
- 이 파일을 씀 (1): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx
- 이 파일이 씀 (8): ui-core:components/base/buttons/ close-button.tsx; ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, KnowledgeGraph3D.interface.ts, KnowledgeGraph3DPanel.tsx, nodeCanvas.ts, ontologyView.ts, rdfGraphAdapter.ts, types.ts

## KnowledgeGraph3DLegend.tsx
- 이 파일을 씀 (1): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx
- 이 파일이 씀 (3): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, nodeCanvas.ts, types.ts

## KnowledgeGraph3DPanel.tsx
- 이 파일을 씀 (2): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx, KnowledgeGraph3DEdgePanel.tsx
- 이 파일이 씀 (6): ui-core:components/base/buttons/ close-button.tsx; ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, KnowledgeGraph3D.interface.ts, nodeCanvas.ts, rdfGraphAdapter.ts, types.ts

## KnowledgeGraph3DScene.tsx
- 이 파일을 씀 (1): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx
- 이 파일이 씀 (6): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, KnowledgeGraph3D.interface.ts, KnowledgeGraph3D.utils.ts, nodeCanvas.ts, nodeRendering.ts, types.ts

## nodeCanvas.ts
- 이 파일을 씀 (5): ui:components/KnowledgeGraph3D/ KnowledgeGraph3DEdgePanel.tsx, KnowledgeGraph3DLegend.tsx, KnowledgeGraph3DPanel.tsx, KnowledgeGraph3DScene.tsx, nodeRendering.ts
- 이 파일이 씀 (2): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, types.ts

## nodeRendering.ts
- 이 파일을 씀 (1): ui:components/KnowledgeGraph3D/ KnowledgeGraph3DScene.tsx
- 이 파일이 씀 (3): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, nodeCanvas.ts, types.ts

## ontologyView.ts
- 이 파일을 씀 (2): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.tsx, KnowledgeGraph3DEdgePanel.tsx
- 이 파일이 씀 (2): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.utils.ts, types.ts

## rdfGraphAdapter.ts
- 이 파일을 씀 (4): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.interface.ts, KnowledgeGraph3D.tsx, KnowledgeGraph3DEdgePanel.tsx, KnowledgeGraph3DPanel.tsx
- 이 파일이 씀 (3): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, types.ts; ui:rest/ rdfAPI.interface.ts

## types.ts
- 이 파일을 씀 (13): ui:components/KnowledgeGraph3D/ KnowledgeGraph3D.constants.ts, KnowledgeGraph3D.interface.ts, KnowledgeGraph3D.tsx, KnowledgeGraph3D.utils.ts, KnowledgeGraph3DControls.tsx, KnowledgeGraph3DEdgePanel.tsx, KnowledgeGraph3DLegend.tsx, KnowledgeGraph3DPanel.tsx, KnowledgeGraph3DScene.tsx, nodeCanvas.ts, nodeRendering.ts, ontologyView.ts, rdfGraphAdapter.ts
