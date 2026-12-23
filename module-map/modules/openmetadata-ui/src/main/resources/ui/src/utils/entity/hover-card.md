# openmetadata-ui/src/main/resources/ui/src/utils/entity/hover-card

엔티티 호버 카드 설정. 테이블, 대시보드, 거버넌스, 서비스, 품질, 사용자·팀 등 타입별 HOVER_CARD_CONFIG 와 카드 view 변환 유틸을 둔다.

## aiHoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (11): ui:components/discovery/context-center/MemoryConflictCompare/ MemoryConflictCompare.constants.ts; ui:constants/ ContextCenter.constants.ts; ui:enums/ entity.enum.ts; ui:rest/ aiAssetAPI.ts, contextMemoryAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ governanceHoverCard.configs.ts, hoverCard.types.ts, hoverCard.utils.ts, hoverCardViewMore.utils.ts
- 쓰는 스키마 (7): schema:entity/ type.json; schema:entity/ai/ aiApplication.json, llmModel.json, mcpServer.json, promptTemplate.json; schema:entity/context/ contextMemory.json; schema:type/ include.json

## appHoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (16): ui:enums/ entity.enum.ts; ui:rest/ announcementsAPI.ts, applicationAPI.ts, learningResourceAPI.ts, tasksAPI.ts; ui:utils/ AnnouncementsUtils.ts, ApplicationUtils.tsx, EntityNameUtils.ts, FeedUtilsPure.ts, FqnUtils.ts, TaskNavigationUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ governanceHoverCard.configs.ts, hoverCard.types.ts, hoverCard.utils.ts, hoverCardViewMore.utils.ts
- 쓰는 스키마 (7): schema:entity/applications/ app.json, appRunRecord.json; schema:entity/data/ page.json; schema:entity/feed/ announcement.json; schema:entity/learning/ learningResource.json; schema:entity/tasks/ task.json; schema:type/ include.json

## dataAssetHoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (12): ui:enums/ entity.enum.ts; ui:rest/ driveAPI.interface.ts, driveAPI.ts, metricsAPI.ts, pipelineAPI.ts, queryAPI.ts, storageAPI.ts; ui:utils/ StringUtils.ts; ui:utils/MetricEntityUtils/ MetricDisplayUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ hoverCard.types.ts, hoverCard.utils.ts
- 쓰는 스키마 (18): schema:entity/ type.json; schema:entity/data/ apiCollection.json, apiEndpoint.json, chart.json, container.json, dashboard.json, dashboardDataModel.json, directory.json, file.json, metric.json, mlmodel.json, pipeline.json, query.json, searchIndex.json, spreadsheet.json, storedProcedure.json, topic.json, worksheet.json

## governanceHoverCard.configs.ts
- 이 파일을 씀 (4): ui:utils/entity/hover-card/ aiHoverCard.configs.ts, appHoverCard.configs.ts, hoverCard.configs.ts, peopleHoverCard.configs.ts
- 이 파일이 씀 (19): ui-core:components/application/context-card/ context-card.types.ts; ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ contractAPI.ts, dataProductAPI.ts, domainAPI.ts, glossaryAPI.ts, ontologyAPI.ts, rolesAPIV1.ts, searchAPI.ts, tagAPI.ts; ui:utils/ DomainFilterUtils.ts, EntityNameUtils.ts, EntityUtilClassBase.ts, Fqn.ts, SearchPureUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ hoverCard.types.ts, hoverCard.utils.ts
- 쓰는 스키마 (12): schema:entity/ type.json; schema:entity/classification/ classification.json, tag.json; schema:entity/data/ dataContract.json, glossary.json, glossaryTerm.json, ontologyConcept.json; schema:entity/domains/ dataProduct.json, domain.json; schema:entity/policies/ policy.json; schema:type/ include.json, tagLabel.json

## hoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/ EntityUtilClassBase.ts
- 이 파일이 씀 (14): ui:enums/ entity.enum.ts; ui:rest/ tableAPI.ts; ui:utils/ FqnUtils.ts, RouterUtils.ts; ui:utils/entity/hover-card/ aiHoverCard.configs.ts, appHoverCard.configs.ts, dataAssetHoverCard.configs.ts, governanceHoverCard.configs.ts, hoverCard.facts.ts, hoverCard.types.ts, hoverCard.utils.ts, peopleHoverCard.configs.ts, qualityHoverCard.configs.ts, serviceHoverCard.configs.ts
- 쓰는 스키마 (2): schema:entity/data/ table.json; schema:type/ include.json

## hoverCard.constants.ts
- 이 파일을 씀 (2): ui:hooks/entity/ useEntityHoverCard.ts; ui:utils/ EntityUtilClassBase.ts
- 이 파일이 씀 (2): ui-core:components/application/context-card/ context-card.types.ts; ui:enums/ entity.enum.ts

## hoverCard.facts.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (7): ui:components/DataQuality/IncidentManager/Severity/ Severity.utils.ts; ui:rest/ incidentManagerAPI.ts, tableAPI.ts, testAPI.ts; ui:utils/ EntityNameUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ hoverCard.types.ts
- 쓰는 스키마 (3): schema:entity/data/ table.json; schema:tests/ testCaseResolutionStatus.json, testSuite.json

## hoverCard.types.ts
- 이 파일을 씀 (15): ui:components/Entity/EntityHoverCardBody/ EntityHoverCardBody.tsx; ui:components/Entity/EntityHoverCardDetails/ EntityHoverCardDetails.tsx; ui:hooks/entity/ useEntityHoverCard.ts; ui:utils/ EntityUtilClassBase.ts; ui:utils/entity/hover-card/ aiHoverCard.configs.ts, appHoverCard.configs.ts, dataAssetHoverCard.configs.ts, governanceHoverCard.configs.ts, hoverCard.configs.ts, hoverCard.facts.ts, hoverCard.utils.ts, hoverCardViewMore.utils.ts, peopleHoverCard.configs.ts, qualityHoverCard.configs.ts, serviceHoverCard.configs.ts
- 이 파일이 씀 (1): ui-core:components/application/context-card/ context-card.types.ts
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ tagLabel.json

## hoverCard.utils.ts
- 이 파일을 씀 (8): ui:hooks/entity/ useEntityHoverCard.ts; ui:utils/entity/hover-card/ aiHoverCard.configs.ts, appHoverCard.configs.ts, dataAssetHoverCard.configs.ts, governanceHoverCard.configs.ts, hoverCard.configs.ts, qualityHoverCard.configs.ts, serviceHoverCard.configs.ts
- 이 파일이 씀 (6): ui-core:components/application/context-card/ context-card.types.ts; ui:enums/ entity.enum.ts; ui:utils/ EntityNameUtils.ts, Fqn.ts, TablePureUtils.ts; ui:utils/entity/hover-card/ hoverCard.types.ts
- 쓰는 스키마 (3): schema:entity/ type.json; schema:entity/data/ table.json; schema:type/ tagLabel.json

## hoverCardViewMore.utils.ts
- 이 파일을 씀 (4): ui:components/Entity/EntityHoverCardDetails/ EntityHoverCardDetails.tsx; ui:hooks/entity/ useEntityHoverCard.ts; ui:utils/entity/hover-card/ aiHoverCard.configs.ts, appHoverCard.configs.ts
- 이 파일이 씀 (2): ui:utils/ EntityUtilClassBase.ts; ui:utils/entity/hover-card/ hoverCard.types.ts

## peopleHoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (11): ui:enums/ entity.enum.ts, search.enum.ts; ui:rest/ PersonaAPI.ts, botsAPI.ts, rolesAPIV1.ts, teamsAPI.ts, userAPI.ts; ui:utils/ EntityNameUtils.ts, SearchPureUtils.ts; ui:utils/entity/hover-card/ governanceHoverCard.configs.ts, hoverCard.types.ts
- 쓰는 스키마 (7): schema:entity/ bot.json, type.json; schema:entity/teams/ persona.json, role.json, team.json, user.json; schema:type/ include.json

## qualityHoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (22): ui-core:components/application/context-card/ context-card.types.ts; ui:components/DataQuality/IncidentManager/IncidentManagerPageHeader/ TestCaseLastRunBanner.constants.ts; ui:components/DataQuality/IncidentManager/RunDetailsCard/ RunDetailsCard.utils.ts; ui:components/DataQuality/IncidentManager/Severity/ Severity.utils.ts; ui:components/Database/Profiler/TestSummary/ TestSummary.constants.ts; ui:enums/ DataInsight.enum.ts, entity.enum.ts; ui:rest/ KpiAPI.ts, alertsAPI.ts, incidentManagerAPI.ts, ingestionPipelineAPI.ts, testAPI.ts; ui:utils/ EntityNameUtils.ts, EntityPureUtils.ts, FeedUtilsPure.ts, FqnUtils.ts, RouterUtils.ts, SettingsModalLinkUtils.ts, TestSuiteUtils.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ hoverCard.types.ts, hoverCard.utils.ts
- 쓰는 스키마 (8): schema:api/dataInsight/kpi/ createKpiRequest.json; schema:dataInsight/kpi/ kpi.json; schema:events/ eventSubscription.json; schema:tests/ testCase.json, testCaseResolutionStatus.json, testDefinition.json, testSuite.json; schema:type/ include.json

## serviceHoverCard.configs.ts
- 이 파일을 씀 (1): ui:utils/entity/hover-card/ hoverCard.configs.ts
- 이 파일이 씀 (11): ui:enums/ entity.enum.ts; ui:rest/ databaseAPI.ts, ingestionPipelineAPI.ts, serviceAPI.ts, tableAPI.ts; ui:utils/ EntityNameUtils.ts, EntityUtilClassBase.ts, ServiceUtilClassBase.ts; ui:utils/date-time/ DateTimeUtils.ts; ui:utils/entity/hover-card/ hoverCard.types.ts, hoverCard.utils.ts
- 쓰는 스키마 (6): schema:entity/ type.json; schema:entity/data/ database.json, databaseSchema.json; schema:entity/services/connections/ testConnectionResult.json; schema:entity/services/ingestionPipelines/ ingestionPipeline.json; schema:type/ include.json
