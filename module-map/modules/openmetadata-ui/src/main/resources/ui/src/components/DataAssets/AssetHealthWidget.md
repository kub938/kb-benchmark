# openmetadata-ui/src/main/resources/ui/src/components/DataAssets/AssetHealthWidget

자산 상세의 건강 상태 위젯 AssetHealthWidget. useAssetHealth 와 utils 가 파이프라인, 데이터 품질, 관측성, 계약 상태 행과 헤더를 만든다.

## AssetHealthRowItem.component.tsx
- 이 파일을 씀 (1): ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.component.tsx
- 이 파일이 씀 (5): ui-core:components/base/badges/ badges.tsx; ui-core:components/foundations/featured-icon/ featured-icon.tsx; ui-core:icons/ ChevronRight.tsx; ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.constant.ts, AssetHealthWidget.interface.ts

## AssetHealthWidget.component.tsx
- 이 파일을 씀 (1): ui:utils/ TableTabsUtils.tsx
- 이 파일이 씀 (12): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:icons/ Shield01.tsx; ui:components/Customization/GenericProvider/ GenericContext.ts; ui:components/DataAssets/AssetHealthWidget/ AssetHealthRowItem.component.tsx, AssetHealthWidget.constant.ts, AssetHealthWidget.interface.ts, AssetHealthWidget.utils.ts, useAssetHealth.ts; ui:enums/ entity.enum.ts, service.enum.ts; ui:utils/ RouterUtils.ts
- 쓰는 스키마 (1): schema:entity/data/ table.json

## AssetHealthWidget.constant.ts
- 이 파일을 씀 (3): ui:components/DataAssets/AssetHealthWidget/ AssetHealthRowItem.component.tsx, AssetHealthWidget.component.tsx, AssetHealthWidget.utils.ts
- 이 파일이 씀 (5): ui-core:icons/ Activity.tsx, Alert.tsx, File04.tsx, Shield01.tsx; ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.interface.ts
- 쓰는 스키마 (2): schema:entity/data/ dataContract.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## AssetHealthWidget.interface.ts
- 이 파일을 씀 (5): ui:components/DataAssets/AssetHealthWidget/ AssetHealthRowItem.component.tsx, AssetHealthWidget.component.tsx, AssetHealthWidget.constant.ts, AssetHealthWidget.utils.ts, useAssetHealth.ts

## AssetHealthWidget.utils.ts
- 설명: Asset Health 행과 헤더를 만드는 순수 함수 모음. getPipelineHealthRow 는 파이프라인 하나의 최신 PipelineStatus 로 톤을 정하고 상태가 없으면 LinkPipeline CTA 행을 만든다. getAssetHealthHeader 는 CTA 가 없는 행의 톤으로 헤더를 정한다. AssetHealthWidget.constant 의 상태 대응표를 쓰고 useAssetHealth 와 컴포넌트가 호출한다.
- 이 파일을 씀 (2): ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.component.tsx, useAssetHealth.ts
- 이 파일이 씀 (4): ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.constant.ts, AssetHealthWidget.interface.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/i18next/ LocalUtil.tsx
- 쓰는 스키마 (4): schema:entity/data/ dataContract.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:tests/ testCaseResolutionStatus.json, testSuite.json

## useAssetHealth.ts
- 설명: Asset Health 위젯의 데이터 훅. 테스트 요약, 인시던트, 계약, 메타데이터 파이프라인 쿼리 4개를 실행하고 rows 를 만든다. 파이프라인은 getIngestionPipelines(limit: 1, pipelineType: Metadata, service 필터)로 1개만 받아 data[0] 을 getPipelineHealthRow 에 넘긴다. AssetHealthWidget.component 가 호출한다.
- 이 파일을 씀 (1): ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.component.tsx
- 이 파일이 씀 (8): ui:components/DataAssets/AssetHealthWidget/ AssetHealthWidget.interface.ts, AssetHealthWidget.utils.ts; ui:components/DataQuality/DataQualityIndicator/ DataQualityIndicator.utils.ts; ui:enums/ entity.enum.ts; ui:hooks/governance/dataContract/ useEntityDataContract.ts; ui:rest/ incidentManagerAPI.ts, ingestionPipelineAPI.ts, testAPI.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json
