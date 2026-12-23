# openmetadata-ui/src/main/resources/ui/src/context/WebSocketProvider

웹소켓 연결을 Context 로 제공하는 WebSocketContext 와 useWebSocketConnector 훅. 서버 알림과 실시간 이벤트 수신에 쓰인다.

## WebSocketProvider.tsx
- 이 파일을 씀 (14): ui:components/AppRouter/ AuthenticatedApp.tsx; ui:components/DataAssets/AssetsSelectionModal/ useAssetSelectionState.ts; ui:components/Glossary/GlossaryTerms/tabs/ AssetsTabs.component.tsx; ui:components/Modals/ChangeParentHierarchy/ ChangeParentHierarchy.component.tsx; ui:components/NavBar/ NavBar.tsx; ui:components/ServiceInsights/ ServiceInsightsTab.tsx; ui:components/Settings/Applications/AppRunsHistory/ AppRunsHistory.component.tsx; ui:components/common/EntityImport/ EntityImport.component.tsx; ui:components/common/EntityImport/CsvJobsTray/ CsvJobsTray.component.tsx; ui:components/discovery/personal-space/Profile/tabs/access-control/ AccessControlAuditLogsPanel.tsx; ui:components/discovery/personal-space/Profile/tabs/members/ MembersImportForm.tsx; ui:pages/AuditLogsPage/ AuditLogsPage.tsx; ui:pages/ColumnBulkOperations/ColumnGrid/ ColumnGrid.component.tsx; ui:pages/EntityImport/BulkEntityImportPage/ BulkEntityImportPage.tsx
- 이 파일이 씀 (4): ui:constants/ constants.ts; ui:hooks/ useApplicationStore.ts; ui:utils/ HistoryUtils.ts, SwTokenStorageUtils.ts
