# openmetadata-ui/src/main/resources/ui/src/types

공용 타입 정의. 감사 로그(AuditLogEntry, 내보내기 작업), 지식 그래프(GraphEdge, GraphFilterOption), 제안(Suggestion) 타입을 선언한다.

## auditLogs.interface.ts
- 이 파일을 씀 (9): ui:components/AuditLog/ AuditLogFilters.component.tsx, AuditLogFilters.interface.ts, AuditLogList.interface.ts, AuditLogList.utils.ts; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogFilters.tsx, AccessControlAuditLogsPanel.tsx; ui:pages/AuditLogsPage/ AuditLogsPage.tsx; ui:rest/ auditLogAPI.ts; ui:utils/ AuditLogUtils.ts
- 쓰는 스키마 (2): schema:type/ changeEvent.json, paging.json

## knowledgeGraph.types.ts
- 이 파일을 씀 (5): ui:components/discovery/knowledge-graph/ KnowledgeGraphToolbar.tsx; ui:interface/discovery/ knowledge-graph.interface.ts; ui:rest/ rdfAPI.interface.ts; ui:utils/discovery/knowledge-graph/ knowledgeGraphEntityGroups.ts, knowledgeGraphRelationshipGroups.ts
- 쓰는 스키마 (1): schema:api/rdf/ entityGraph.json

## taskSuggestion.ts
- 이 파일을 씀 (9): ui:components/Database/SchemaTable/ SchemaTable.component.tsx; ui:components/Suggestions/SuggestionsAlert/ SuggestionsAlert.interface.ts, SuggestionsAlert.tsx; ui:components/Suggestions/SuggestionsProvider/ SuggestionsProvider.interface.ts, SuggestionsProvider.tsx; ui:components/Suggestions/SuggestionsSlider/ SuggestionsSlider.tsx; ui:pages/TableDetailsPageV1/ TableDetailsPageV1.tsx; ui:rest/ suggestionsAPI.ts; ui:utils/Suggestion/ SuggestionUtils.tsx
- 쓰는 스키마 (2): schema:entity/ type.json; schema:type/ tagLabel.json
