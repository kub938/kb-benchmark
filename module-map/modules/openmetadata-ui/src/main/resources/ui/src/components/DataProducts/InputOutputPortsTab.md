# openmetadata-ui/src/main/resources/ui/src/components/DataProducts/InputOutputPortsTab

데이터 프로덕트의 입력/출력 포트 탭. InputOutputPortsTab 이 포트 목록 보기와 계보(Lineage) 보기를 전환해 보여준다.

## InputOutputPortsTab.component.tsx
- 설명: 입출력 포트 탭. 포트 lineage 아코디언을 펼칠 때 getDataProductPortsView 로 포트를 불러와 _source 로 감싸 PortsLineageView 에 넘기고, 포트 목록과 추가 드로어, 전체 화면 전환을 관리한다.
- 이 파일을 씀 (1): ui:components/DataProducts/InputOutputPortsTab/ index.ts
- 이 파일이 씀 (20): ui-core:components/application/accordion/ accordion.tsx; ui-core:components/base/buttons/ button.tsx; ui-core:components/base/grid/ grid.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Plus.tsx; ui:components/DataAssets/AssetsSelectionModal/ AssetSelectionDrawer.tsx; ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.types.ts; ui:components/DataProducts/InputOutputPortsTab/PortsLineageView/ PortsLineageView.component.tsx; ui:components/DataProducts/InputOutputPortsTab/PortsListView/ PortsListView.component.tsx, PortsListView.types.ts; ui:components/SearchedData/ SearchedData.interface.ts; ui:components/common/EmptyPlaceholder/ NoDataPlaceholder.tsx; ui:components/common/Loader/ Loader.tsx; ui:context/PermissionProvider/ PermissionProvider.interface.ts; ui:enums/ Assets.enum.ts, search.enum.ts; ui:rest/ dataProductAPI.ts; ui:utils/ DataProductPureUtils.ts, PermissionDerivation.ts, ToastUtils.ts
- 쓰는 스키마 (1): schema:entity/domains/ dataProduct.json

## InputOutputPortsTab.types.ts
- 이 파일을 씀 (2): ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.component.tsx, index.ts
- 이 파일이 씀 (2): ui:components/Explore/ ExplorePage.interface.ts; ui:context/PermissionProvider/ PermissionProvider.interface.ts
- 쓰는 스키마 (1): schema:entity/domains/ dataProduct.json

## index.ts
- 이 파일을 씀 (1): ui:utils/ DataProductUtils.tsx
- 이 파일이 씀 (2): ui:components/DataProducts/InputOutputPortsTab/ InputOutputPortsTab.component.tsx, InputOutputPortsTab.types.ts
