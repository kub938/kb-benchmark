# openmetadata-ui/src/main/resources/ui/src/hooks/common

여러 화면에서 쓰는 범용 훅. useDebouncedValue 는 값이 멈춘 뒤에 반영하고, useReportDirty 는 편집 초안이 원본과 다른지 알려 준다.

## useDebouncedValue.ts
- 이 파일을 씀 (8): ui:components/Certification/ Certification.component.tsx; ui:components/DataAssets/EntityHeaderProperties/ CustomizeEntityHeaderPanel.tsx; ui:components/Glossary/hooks/ useEntityReferenceOptions.tsx; ui:components/IncidentManager/ IncidentManager.component.tsx; ui:components/discovery/personal-space/UserAssets/ UserAssetsView.tsx; ui:components/observability/IncidentManager/IncidentGroups/ IncidentGroupsFilters.tsx; ui:pages/governance/ai-registry/ RegistryAssetSearch.tsx, RegistryFacet.tsx

## useReportDirty.ts
- 이 파일을 씀 (9): ui:components/common/CustomPropertyTable/CustomPropertyCard/renderers/ DatePropertyValue.tsx, EntityReferencePropertyValue.tsx, EnumPropertyValue.tsx, HyperlinkPropertyValue.tsx, MarkdownPropertyValue.tsx, SqlPropertyEdit.tsx, TablePropertyValue.tsx, TextPropertyValue.tsx, TimeIntervalPropertyValue.tsx
