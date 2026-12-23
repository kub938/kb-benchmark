# 영역: glossary-classification

용어집, 용어, 분류(Classification), 태그의 목록과 상세, 생성 폼 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Classifications/ClassificationDetails
분류(Classification) 상세 화면. ClassificationDetails가 태그 목록을 보여 주고 useTagUsageCounts 로 태그별 자산 사용 횟수를 조회한다.
- 파일 3개
- 이어진 모듈: ui:utils, schema:entity/classification, ui:constants, ui:context/PermissionProvider

## ui:components/Classifications/TagUsageCount
태그가 쓰인 횟수를 표시하는 TagUsageCount 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/classification, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/Glossary
용어집 화면의 최상위 GlossaryV1 컴포넌트와 용어집 상태를 보관하는 useGlossaryStore. 용어집과 용어 목록을 관리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryV1.component.tsx, GlossaryV1.interfaces.ts, useGlossary.store.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:enums, ui:components/Glossary/GlossaryDetails

## ui:components/Glossary/AddGlossary
새 용어집을 만드는 AddGlossary 폼 컴포넌트. 이름, 설명, 소유자, 태그 등을 입력받아 저장한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddGlossary.component.tsx); 이름은 그대로
- 이어진 모듈: ui:hooks, schema:api/data, ui:components/common/TitleBreadcrumb, ui:utils

## ui:components/Glossary/AddGlossaryTermForm
용어집 용어 추가 폼. AddGlossaryTermForm 과 GlossaryTermIntakeFields 가 입력과 커스텀 속성을 받고, getGlossaryTermFqn 이 FQN 을 만든다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity, schema:entity/data, schema:governance

## ui:components/Glossary/GlossaryDetails
용어집 상세 화면 GlossaryDetails 컴포넌트. 용어집 헤더와 용어 탭, 위젯을 배치한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GlossaryDetails.component.tsx, GlossaryDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/ActivityFeed/ActivityFeedTab, ui:components/Glossary, schema:entity/data

## ui:components/Glossary/GlossaryHeader
용어집과 용어 상세의 헤더 GlossaryHeader. 브레드크럼, 제목, 액션 메뉴를 그리고 GlossaryHeaderWidget 을 포함한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryHeader.component.tsx, GlossaryHeader.interface.tsx, GlossaryHeaderWidget.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, schema:entity/data, ui:enums

## ui:components/Glossary/GlossaryTermBadges
용어집 용어의 동의어와 참조 링크를 배지로 표시하는 컴포넌트. SynonymBadge 와 ReferenceBadge 를 제공한다.
- 파일 1개
- 이어진 모듈: ui:components/Glossary/GlossaryTerms/tabs, ui:utils, schema:entity/data, ui-core:components/base/badges

## ui:components/Glossary/GlossaryTermModal
용어집 용어를 만들거나 수정하는 GlossaryTermModal 모달 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:components/Glossary/AddGlossaryTermForm, schema:entity/data, ui:components/Glossary, ui:components/common/EntityDescription/EntityAttachmentProvider

## ui:components/Glossary/GlossaryTermTab
용어집 하위 용어 목록 탭. GlossaryTermTab 이 용어 트리와 이동 확인 모달, 빈 화면(GlossaryTermEmptyPlaceholder)을 그리고 검색 응답 판별 함수를 쓴다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:components/base/buttons, ui-core:icons

## ui:components/Glossary/GlossaryTerms
용어집 용어 상세 GlossaryTermsV1 컴포넌트와 참조 링크를 편집하는 GlossaryTermReferencesModal 모달.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryTermReferencesModal.component.tsx, GlossaryTermsV1.component.tsx, GlossaryTermsV1.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:enums, ui-core:components/base/buttons

## ui:components/Glossary/GlossaryTerms/tabs
용어집 용어 상세의 탭들. 연결된 자산(AssetsTabs), 실현 자산(GlossaryTermRealizedAssets), 참조, 동의어, 관련 용어(RelatedTerms, TermsRowEditor)를 다룬다.
- 파일 8개
- 이어진 모듈: ui:utils, ui:rest, schema:entity/data, ui:constants

## ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab
용어집 용어의 워크플로 탭에서 승인 등 워크플로 이력을 보여주는 WorkflowHistory 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(WorkflowHistory.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils/GlossaryTerm, schema:entity/data, schema:governance/workflows, ui-core:components/application/empty-placeholder

## ui:components/Glossary/GlossaryUpdateConfirmationModal
용어집이나 용어 변경 시 영향을 알리고 확인받는 GlossaryUpdateConfirmationModal 모달 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryUpdateConfirmationModal.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui:enums, ui:utils, schema:entity

## ui:components/Glossary/GlossaryVersion
용어집의 이전 버전을 비교해 보여주는 GlossaryVersion 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary, schema:type

## ui:components/Glossary/ImportOntologyModal
온톨로지 파일을 용어집으로 가져오는 ImportOntologyModal 모달 컴포넌트와 ImportOntologyModalProps.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ImportOntologyModal.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/file-upload, ui-core:components/application/modals, ui-core:components/base/alert

## ui:components/Tag/TagSelector
태그 선택기 TagSelector. getTagDisplayLabel, getTagStyle, buildTagLabelFromResult 로 검색 결과를 태그 라벨로 변환한다.
- 파일 3개
- 이어진 모듈: schema:type, ui-core:components/application/filter-select, ui-core:, ui-core:components/application/form-field

## ui:components/Tag/TagsContainerV2
자산 상세 화면에서 태그와 용어집 용어를 보여주고 편집하는 TagsContainerV2 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TagsContainerV2.interface.ts, TagsContainerV2.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:components/Tag/TagsViewer, schema:type, ui:components/DataAssets/CommonWidgets/widgets

## ui:components/Tag/TagsViewer
태그 목록을 DisplayType 과 LayoutType 에 맞춰 보여주는 TagsViewer 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TagsViewer.interface.ts, TagsViewer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/tag, ui:components/Tag/TagsContainerV2, schema:type

## ui:components/common/GlossaryTermPicker
용어집 용어 선택기 GlossaryTermPicker. 용어 트리 변환(convertToTreeNodes), useGlossaryTreeData, 용어집 상호 배타 처리(useGlossaryMutualExclusivity)를 둔다.
- 파일 4개
- 이어진 모듈: schema:entity/data, ui:utils, ui-core:components/application/tree-select, ui:components/Glossary/AddGlossaryTermForm

## ui:pages/ClassificationVersionPage
분류(Classification)의 버전 변경 이력을 비교해 보여주는 ClassificationVersionPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ClassificationVersionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/classification, schema:type

## ui:pages/Glossary/GlossaryLeftPanel
용어집 페이지 왼쪽 패널. GlossaryLeftPanel 이 용어집 목록을 보여주고 선택과 추가를 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryLeftPanel.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, schema:entity/policies, ui-core:components/application/app-navigation/base-components

## ui:pages/Glossary/GlossaryPage
용어집 메인 페이지. GlossaryPage.component.tsx 가 용어집과 용어의 목록, 상세 화면을 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, schema:entity/data

## ui:pages/GlossaryTermRelationSettings
용어집 용어 관계 유형 설정 페이지. GlossaryTermRelationSettings 가 RelationshipTypeTable 과 RelationshipTypeForm 으로 관계 유형과 카디널리티를 관리한다.
- 파일 5개
- 이어진 모듈: schema:entity/data, schema:api/data, ui-core:components/foundations, ui-core:

## ui:pages/TagPage
개별 태그(Tag) 상세 화면 TagPage. 태그 설명, 연결된 자산, 소유자 등을 보여 주고 수정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:constants, ui:enums, ui:components/AppRouter

## ui:pages/TagsPage
분류(Classification)와 태그 관리 화면 TagsPage. 분류, 태그 생성 드로어와 TagsForm, tagFormFields 의 폼 필드, 태그 삭제 및 이름 변경을 다룬다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(TagsForm.tsx, TagsPage.tsx, tagFormFields.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:api/classification, schema:entity/classification, ui-core:components/application/form-field
