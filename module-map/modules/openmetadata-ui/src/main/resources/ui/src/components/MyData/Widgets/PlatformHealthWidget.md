# openmetadata-ui/src/main/resources/ui/src/components/MyData/Widgets/PlatformHealthWidget

플랫폼 상태 위젯(PlatformHealthWidget). useIngestionPipelineStats 로 인제스천 파이프라인을 서비스별로 집계해 실패 서비스와 사유를 보여 준다.

## PlatformHealthWidget.interface.ts
- 이 파일을 씀 (1): ui:utils/ CustomizeMyDataPageClassBase.ts
- 이 파일이 씀 (1): ui:components/MyData/Widgets/PlatformHealthWidget/ useIngestionPipelineStats.ts

## PlatformHealthWidget.tsx
- 이 파일을 씀 (1): ui:utils/ CustomizeMyDataPageWidgetUtils.tsx
- 이 파일이 씀 (23): ui-core:components/base/buttons/ button.tsx; ui-core:components/base/skeleton/ skeleton.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ Activity.tsx, DataHealthScore.tsx; ui:components/MyData/Widgets/Common/TopicWidget/ BucketServiceRow.tsx, FailingServiceRow.tsx, TopicCard.tsx, TopicStatChips.tsx, topicRowStyles.ts, topics.types.ts; ui:components/MyData/Widgets/PlatformHealthWidget/ useIngestionPipelineStats.ts; ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts, useAddServiceAction.ts; ui:context/PermissionProvider/ PermissionProvider.tsx; ui:enums/ entity.enum.ts, permissions.enum.ts; ui:interface/ customization.interface.ts; ui:utils/ ConnectionsRouterClassBase.ts, CustomizeMyDataPageClassBase.ts, PermissionDerivation.ts, PermissionsUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## PlatformHealthWidget.utils.ts
- 이 파일을 씀 (1): ui:components/MyData/Widgets/Common/TopicWidget/ FailingServiceRow.tsx
- 이 파일이 씀 (1): ui:components/MyData/Widgets/PlatformHealthWidget/ useIngestionPipelineStats.ts
- 쓰는 스키마 (1): schema:entity/services/ingestionPipelines/ ingestionPipeline.json

## useIngestionPipelineStats.ts
- 이 파일을 씀 (6): ui:components/MyData/Widgets/Common/TopicWidget/ BucketServiceRow.constants.ts, BucketServiceRow.tsx, FailingServiceRow.tsx; ui:components/MyData/Widgets/PlatformHealthWidget/ PlatformHealthWidget.interface.ts, PlatformHealthWidget.tsx, PlatformHealthWidget.utils.ts
- 이 파일이 씀 (6): ui:components/integration/ConnectionsPage/ ConnectionsPage.constants.ts; ui:components/platform/ai-shell/context/ useRouteActivation.ts; ui:enums/ service.enum.ts; ui:rest/ ingestionPipelineAPI.ts, serviceAPI.ts; ui:utils/ queryCacheUtils.ts
- 쓰는 스키마 (2): schema:api/services/ servicesOverview.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json
