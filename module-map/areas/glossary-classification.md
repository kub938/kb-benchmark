# 영역: glossary-classification

분류(Classification)와 태그를 관리하는 TagsPage 와 단일 태그 상세 화면 TagPage.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Classifications/ClassificationDetails
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/classification, ui:context/PermissionProvider, ui:pages/TagsPage

## ui:components/Glossary
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary/GlossaryDetails, ui:components/Glossary/GlossaryTerms

## ui:components/Glossary/AddGlossary
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:hooks, schema:api/data, ui:components/common/TitleBreadcrumb, ui:utils

## ui:components/Glossary/AddGlossaryTermForm
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/Domain/AddDomainForm, schema:entity, schema:governance

## ui:components/Glossary/GlossaryDetails
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedTab, ui:components/Glossary, schema:entity/data

## ui:components/Glossary/GlossaryHeader
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, ui:constants, schema:entity/data, ui:utils/CustomizeGlossaryTerm

## ui:components/Glossary/GlossaryTermModal
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:components/Glossary/AddGlossaryTermForm, schema:entity/data, ui:components/Glossary, ui:components/common/EntityDescription/EntityAttachmentProvider

## ui:components/Glossary/GlossaryTermTab
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, ui:components/common/GlossaryTermTreeSelect

## ui:components/Glossary/GlossaryTerms
(설명 없음)
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary/GlossaryTerms/tabs, ui:components/Customization/GenericProvider

## ui:components/Glossary/GlossaryTerms/tabs
(설명 없음)
- 파일 7개
- 이어진 모듈: ui:utils, ui:constants, ui:rest, schema:entity/data

## ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:utils/GlossaryTerm, schema:entity/data, schema:governance/workflows

## ui:components/Glossary/GlossaryUpdateConfirmationModal
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:enums, ui:utils, schema:entity

## ui:components/Glossary/GlossaryVersion
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary, schema:type

## ui:components/Glossary/ImportOntologyModal
(설명 없음)
- 파일 2개
- 이어진 모듈: ui-core:components/application/file-upload, ui-core:components/application/modals, ui-core:components/base/alert, ui-core:components/base/buttons

## ui:components/Tag/TagsContainerV2
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Tag/TagsViewer, schema:type, ui:constants

## ui:components/Tag/TagsSelectForm
(설명 없음)
- 파일 2개
- 이어진 모듈: schema:type, ui:components/common/AsyncSelectList, ui:components/ContextCenter/CreateMemoryModal, ui:components/Tag/TagsContainerV2

## ui:components/Tag/TagsV1
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:components/Explore/EntitySummaryPanel/SummaryList

## ui:components/Tag/TagsViewer
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Tag/TagsContainerV2, schema:type, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TagsFeed

## ui:pages/ClassificationVersionPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, ui:enums, schema:entity/classification

## ui:pages/Glossary/GlossaryLeftPanel
(설명 없음)
- 파일 2개
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, schema:entity/data, schema:entity/policies

## ui:pages/Glossary/GlossaryPage
(설명 없음)
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:entity/data

## ui:pages/GlossaryTermRelationSettings
(설명 없음)
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui:components/common/TitleBreadcrumb, ui:constants, ui:utils

## ui:pages/TagPage
단일 태그의 상세 화면 TagPage. 태그 정보와 연결된 자산을 보여 준다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:components/AppRouter, ui:enums

## ui:pages/TagsPage
분류(Classification)와 태그 관리 화면 TagsPage. 분류·태그 생성 드로어와 TagsForm, 공통 폼 필드 tagFormFields 를 포함한다.
- 파일 6개
- 이어진 모듈: ui:utils, schema:api/classification, schema:entity/classification, ui-core:components/application/form-field
