# openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/governance

SDK의 거버넌스 클라이언트. AIGovernancePolicyService 로 AI 거버넌스 정책을 만들고, WorkflowDefinitionService 로 워크플로 정의를 upsert, trigger, suspend, resume, validate 한다.

## AIGovernancePolicyService.java
- 이 파일을 씀 (2): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/fluent/ AIGovernancePolicies.java
- 이 파일이 씀 (4): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/ai/ createAIGovernancePolicy.json; schema:entity/ai/ aiGovernancePolicy.json

## WorkflowDefinitionService.java
- 이 파일을 씀 (1): openmetadata-sdk/src/main/java/org/openmetadata/sdk/client/ OpenMetadataClient.java
- 이 파일이 씀 (5): openmetadata-sdk/src/main/java/org/openmetadata/sdk/exceptions/ OpenMetadataException.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/network/ HttpClient.java, HttpMethod.java, RequestOptions.java; openmetadata-sdk/src/main/java/org/openmetadata/sdk/services/ EntityServiceBase.java
- 쓰는 스키마 (2): schema:api/governance/ createWorkflowDefinition.json; schema:governance/workflows/ workflowDefinition.json
