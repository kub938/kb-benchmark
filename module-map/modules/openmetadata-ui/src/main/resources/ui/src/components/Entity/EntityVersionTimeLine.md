# openmetadata-ui/src/main/resources/ui/src/components/Entity/EntityVersionTimeLine

엔티티 버전 이력을 타임라인으로 나열하는 EntityVersionTimeLine 과 개별 버전 버튼 VersionButton. 버전 선택을 처리한다.

## EntityVersionTimeLine.tsx
- 이 파일을 씀 (29): ui:components/APIEndpoint/APIEndpointVersion/ APIEndpointVersion.tsx; ui:components/Chart/ChartVersion/ ChartVersion.component.tsx; ui:components/Container/ContainerVersion/ ContainerVersion.component.tsx; ui:components/Dashboard/DashboardVersion/ DashboardVersion.component.tsx; ui:components/Dashboard/DataModel/DataModelVersion/ DataModelVersion.component.tsx; ui:components/DataProducts/DataProductsPage/ DataProductsPage.component.tsx; ui:components/Database/StoredProcedureVersion/ StoredProcedureVersion.component.tsx; ui:components/Database/TableVersion/ TableVersion.component.tsx; ui:components/Domain/DomainVersion/ DomainVersion.component.tsx; ui:components/DriveService/Directory/DirectoryVersion/ DirectoryVersion.tsx; ui:components/DriveService/File/FileVersion/ FileVersion.tsx; ui:components/DriveService/Spreadsheet/SpreadsheetVersion/ SpreadsheetVersion.tsx; ui:components/DriveService/Worksheet/WorksheetVersion/ WorksheetVersion.tsx; ui:components/Glossary/GlossaryVersion/ GlossaryVersion.component.tsx; ui:components/Metric/MetricVersion/ MetricVersion.tsx; ui:components/MlModel/MlModelVersion/ MlModelVersion.component.tsx; ui:components/Pipeline/PipelineVersion/ PipelineVersion.component.tsx; ui:components/SearchIndexVersion/ SearchIndexVersion.tsx; ui:components/Topic/TopicVersion/ TopicVersion.component.tsx; ui:components/observability/TestCaseDetail/ TestCaseDetail.tsx; ui:pages/APICollectionPage/ APICollectionVersionPage.tsx; ui:pages/ClassificationVersionPage/ ClassificationVersionPage.tsx; ui:pages/DatabaseSchemaVersionPage/ DatabaseSchemaVersionPage.tsx; ui:pages/DatabaseVersionPage/ DatabaseVersionPage.tsx; ui:pages/IncidentManager/IncidentManagerDetailPage/ IncidentManagerDetailPage.tsx; ui:pages/KnowledgePageVersionPage/ KnowledgePageVersionPage.tsx; ui:pages/ServiceVersionPage/ ServiceVersionPage.tsx; ui:pages/data-contract/DataContractVersionPage/ DataContractVersionPage.tsx; ui:pages/governance/ai-registry/ RegistryVersionHistory.tsx
- 이 파일이 씀 (11): ui-core:components/base/box/ box.tsx; ui-core:components/base/buttons/ button-utility.tsx, button.tsx; ui-core:components/base/tooltip/ tooltip.tsx; ui-core:components/foundations/ typography.tsx; ui-core:icons/ XClose.tsx; ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeline.interface.ts; ui:constants/ entity.constants.ts; ui:context/LimitsProvider/ useLimitsStore.ts; ui:utils/ EntityVersionUtils.tsx, SettingsModalLinkUtils.ts
- 쓰는 스키마 (1): schema:type/ entityHistory.json

## EntityVersionTimeline.interface.ts
- 이 파일을 씀 (3): ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeLine.tsx, VersionButton.tsx; ui:utils/ EntityVersionUtils.tsx
- 이 파일이 씀 (1): ui:enums/ entity.enum.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ entityHistory.json

## VersionButton.tsx
- 이 파일을 씀 (2): ui:components/ContextCenter/PersonaAIContext/VersionHistoryPanel/ VersionHistoryPanel.component.tsx; ui:utils/ EntityVersionUtils.tsx
- 이 파일이 씀 (11): ui-core:components/base/badges/ badges.tsx; ui-core:components/base/box/ box.tsx; ui-core:components/foundations/ typography.tsx; ui:components/Entity/EntityVersionTimeLine/ EntityVersionTimeline.interface.ts, VersionButton.utils.ts; ui:components/common/PopOverCard/ UserPopOverCard.tsx; ui:hooks/user-profile/ useUserProfile.ts; ui:utils/ EntityNameUtils.ts, RouterUtils.ts, SettingsModalLinkUtils.ts; ui:utils/date-time/ DateTimeUtils.ts

## VersionButton.utils.ts
- 이 파일을 씀 (1): ui:components/Entity/EntityVersionTimeLine/ VersionButton.tsx
