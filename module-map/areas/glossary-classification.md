# 영역: glossary-classification

용어집, 용어, 분류(Classification), 태그의 목록과 상세, 생성 폼 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Classifications/ClassificationDetails
분류(Classification) 상세 화면을 그리는 ClassificationDetails 컴포넌트. ClassificationDetailsRef 로 외부에서 동작을 부른다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/classification, ui:context/PermissionProvider, ui:pages/TagsPage

## ui:components/Glossary
용어집 화면의 최상위 GlossaryV1 컴포넌트와 용어집 상태를 보관하는 useGlossaryStore. 용어집과 용어 목록을 관리한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary/GlossaryDetails, ui:components/Glossary/GlossaryTerms

## ui:components/Glossary/AddGlossary
새 용어집을 만드는 AddGlossary 폼 컴포넌트. 이름, 설명, 소유자, 태그 등을 입력받아 저장한다.
- 파일 2개
- 이어진 모듈: ui:hooks, schema:api/data, ui:components/common/TitleBreadcrumb, ui:utils

## ui:components/Glossary/AddGlossaryTermForm
용어집 용어 생성 폼 AddGlossaryTermForm 과 생성 모달용 커스텀 속성 입력 GlossaryTermIntakeFields 컴포넌트.
- 파일 3개
- 이어진 모듈: ui:utils, ui:components/Domain/AddDomainForm, schema:entity, schema:governance

## ui:components/Glossary/GlossaryDetails
용어집 상세 화면 GlossaryDetails 컴포넌트. 용어집 헤더와 용어 탭, 위젯을 배치한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedTab, ui:components/Glossary, schema:entity/data

## ui:components/Glossary/GlossaryHeader
용어집과 용어 상세의 헤더 GlossaryHeader. 브레드크럼, 제목, 액션 메뉴를 그리고 GlossaryHeaderWidget 을 포함한다.
- 파일 3개
- 이어진 모듈: ui:utils, ui:constants, schema:entity/data, ui:utils/CustomizeGlossaryTerm

## ui:components/Glossary/GlossaryTermModal
용어집 용어를 만들거나 수정하는 GlossaryTermModal 모달 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Glossary/AddGlossaryTermForm, schema:entity/data, ui:components/Glossary, ui:components/common/EntityDescription/EntityAttachmentProvider

## ui:components/Glossary/GlossaryTermTab
용어집의 용어 목록 탭 GlossaryTermTab. 용어를 트리 표로 보여주고 이동, 삭제, 상태 변경을 처리한다.
- 파일 2개
- 이어진 모듈: ui:utils, schema:entity/data, schema:type, ui:components/common/GlossaryTermTreeSelect

## ui:components/Glossary/GlossaryTerms
용어집 용어 상세 GlossaryTermsV1 컴포넌트와 참조 링크를 편집하는 GlossaryTermReferencesModal 모달.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary/GlossaryTerms/tabs, ui:components/Customization/GenericProvider

## ui:components/Glossary/GlossaryTerms/tabs
용어집 용어 상세의 탭들. 연결된 자산 AssetsTabs, 동의어, 참조, 관련 용어(RelatedTerms, TermsRowEditor)를 보여주고 편집한다.
- 파일 7개
- 이어진 모듈: ui:utils, ui:constants, ui:rest, schema:entity/data

## ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab
용어집 용어의 워크플로 탭에서 승인 등 워크플로 이력을 보여주는 WorkflowHistory 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, ui:utils/GlossaryTerm, schema:entity/data, schema:governance/workflows

## ui:components/Glossary/GlossaryUpdateConfirmationModal
용어집이나 용어 변경 시 영향을 알리고 확인받는 GlossaryUpdateConfirmationModal 모달 컴포넌트.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:enums, ui:utils, schema:entity

## ui:components/Glossary/GlossaryVersion
용어집의 이전 버전을 비교해 보여주는 GlossaryVersion 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary, schema:type

## ui:components/Glossary/ImportOntologyModal
온톨로지 파일을 용어집으로 가져오는 ImportOntologyModal 모달 컴포넌트와 ImportOntologyModalProps.
- 파일 2개
- 이어진 모듈: ui-core:components/application/file-upload, ui-core:components/application/modals, ui-core:components/base/alert, ui-core:components/base/buttons

## ui:components/Tag/TagsContainerV2
자산 상세 화면에서 태그와 용어집 용어를 보여주고 편집하는 TagsContainerV2 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Tag/TagsViewer, schema:type, ui:constants

## ui:components/Tag/TagsSelectForm
태그를 선택해 저장하는 TagsSelectForm 폼 컴포넌트. TagsSelectFormProps 로 속성을 받는다.
- 파일 2개
- 이어진 모듈: schema:type, ui:components/common/AsyncSelectList, ui:components/ContextCenter/CreateMemoryModal, ui:components/Tag/TagsContainerV2

## ui:components/Tag/TagsV1
태그 하나를 칩 형태로 그려주는 TagsV1 컴포넌트. 태그 종류에 따라 표시와 링크를 달리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagsV1.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:type, ui:components/Explore/EntitySummaryPanel/SummaryList

## ui:components/Tag/TagsViewer
태그 목록을 DisplayType 과 LayoutType 에 맞춰 보여주는 TagsViewer 컴포넌트.
- 파일 2개
- 이어진 모듈: ui:utils, ui:components/Tag/TagsContainerV2, schema:type, ui:components/ActivityFeed/ActivityFeedCardV2/FeedCardBody/TagsFeed

## ui:pages/ClassificationVersionPage
분류(Classification)의 버전 변경 이력을 비교해 보여주는 ClassificationVersionPage.
- 파일 1개
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, ui:enums, schema:entity/classification

## ui:pages/Glossary/GlossaryLeftPanel
용어집 페이지 왼쪽 패널. GlossaryLeftPanel 이 용어집 목록을 보여주고 선택과 추가를 처리한다.
- 파일 2개
- 이어진 모듈: ui:utils, ui:context/PermissionProvider, schema:entity/data, schema:entity/policies

## ui:pages/Glossary/GlossaryPage
용어집 메인 페이지. GlossaryPage.component.tsx 가 용어집과 용어의 목록, 상세 화면을 구성한다.
- 파일 1개
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:entity/data

## ui:pages/GlossaryTermRelationSettings
용어집 용어 관계 유형 설정 페이지. GlossaryTermRelationSettings.tsx 가 용어 간 관계 유형을 보여주고 관리한다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui:components/common/TitleBreadcrumb, ui:constants, ui:utils

## ui:pages/TagPage
개별 태그(Tag) 상세 화면 TagPage. 태그 설명, 연결된 자산, 소유자 등을 보여 주고 수정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:components/AppRouter, ui:enums

## ui:pages/TagsPage
분류(Classification)와 태그 관리 화면 TagsPage. 분류, 태그 생성 드로어와 TagsForm, tagFormFields 의 폼 필드, 태그 삭제 및 이름 변경을 다룬다.
- 파일 6개
- 이어진 모듈: ui:utils, schema:api/classification, schema:entity/classification, ui-core:components/application/form-field
