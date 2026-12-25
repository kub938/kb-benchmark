# 영역: glossary-classification

용어집, 용어, 분류(Classification), 태그의 목록과 상세, 생성 폼 화면을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/Classifications/ClassificationDetails
분류(Classification) 상세 화면. ClassificationDetails가 태그 목록을 보여 주고 useTagUsageCounts 로 태그별 자산 사용 횟수를 조회한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(ClassificationDetails.interface.ts, ClassificationDetails.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/classification, ui:hooks

## ui:components/Classifications/TagUsageCount
태그가 쓰인 횟수를 표시하는 TagUsageCount 컴포넌트.
- 파일 1개
- 이어진 모듈: ui:utils, schema:entity/classification, ui-core:components/base/skeleton, ui-core:components/foundations

## ui:components/Glossary
용어집 화면의 최상위 GlossaryV1 컴포넌트와 용어집 상태를 보관하는 useGlossaryStore. 용어집과 용어 목록을 관리한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryV1.component.tsx, GlossaryV1.interfaces.ts, useGlossary.store.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui:components/Glossary/GlossaryDetails, ui:components/Glossary/GlossaryTermTab

## ui:components/Glossary/AddGlossary
용어집 추가 화면(AddGlossary). 폼 기본값과 소유자, 검토자 변환, transformGlossaryFormData 로 생성 요청을 만들고 소유자 규칙 위반을 확인한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(AddGlossary.component.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Glossary/hooks, ui-core:components/application/form-field, schema:entity, ui:components/DataContract/ContractDetailFormTab

## ui:components/Glossary/AddGlossaryTermForm
용어집 용어 추가 폼(AddGlossaryTermForm). 폼 값을 getGlossaryTermFormValues 로 채우고 관련 용어와 확장 속성을 buildGlossaryTermSavePayload 로 저장 payload 에 담는다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(AddGlossaryTermForm.component.tsx, AddGlossaryTermForm.interface.ts, AddGlossaryTermForm.utils.ts); 이름은 그대로
- 이어진 모듈: ui-core:components/application/form-field, ui:components/Glossary/GlossaryTermDrawer, schema:entity/data, ui:components/Glossary/hooks

## ui:components/Glossary/GlossaryDetails
용어집 상세 화면 GlossaryDetails 컴포넌트. 용어집 헤더와 용어 탭, 위젯을 배치한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GlossaryDetails.component.tsx, GlossaryDetails.interface.ts); 이름은 그대로
- 이어진 모듈: ui:hooks, ui:utils, ui-core:icons, ui:components/ActivityFeed/ActivityFeedTab

## ui:components/Glossary/GlossaryHeader
용어집과 용어 상세의 헤더 GlossaryHeader. 브레드크럼, 제목, 액션 메뉴를 그리고 GlossaryHeaderWidget 을 포함한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryHeader.component.tsx, GlossaryHeader.interface.tsx, GlossaryHeaderWidget.tsx); 이름은 그대로
- 이어진 모듈: ui-core:icons, ui:utils, ui:hooks, schema:entity/data

## ui:components/Glossary/GlossaryTermBadges
용어집 용어의 동의어와 참조 링크를 배지로 표시하는 컴포넌트. SynonymBadge 와 ReferenceBadge 를 제공한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermBadges.tsx); 이름은 그대로
- 이어진 모듈: ui:components/Glossary/GlossaryTerms/tabs, ui:utils, schema:entity/data, ui-core:components/base/badges

## ui:components/Glossary/GlossaryTermDrawer
용어집 용어를 추가하거나 수정하는 서랍(GlossaryTermDrawer). 열릴 때 마운트되고 닫힐 때마다 onCancel 로 알린다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GlossaryTermDrawer.tsx, GlossaryTermDrawer.types.ts); 이름은 그대로
- 이어진 모듈: ui:components/Glossary/AddGlossaryTermForm, ui:utils, ui:components/Glossary/hooks, ui:components/Glossary

## ui:components/Glossary/GlossaryTermTab
용어집 하위 용어 목록 탭. GlossaryTermTab 이 용어 트리와 이동 확인 모달, 빈 화면(GlossaryTermEmptyPlaceholder)을 그리고 검색 응답 판별 함수를 쓴다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 4개 바뀜(GlossaryTermEmptyPlaceholder.component.tsx, GlossaryTermTab.component.tsx, GlossaryTermTab.interface.ts, GlossaryTermTab.utils.ts); 새 이름: reconcileGlossaryTermHierarchy, mergeChildTermsIntoHierarchy
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/data, ui-core:components/base/buttons

## ui:components/Glossary/GlossaryTerms
용어집 용어 상세 GlossaryTermsV1 컴포넌트와 참조 링크를 편집하는 GlossaryTermReferencesModal 모달.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryTermReferencesModal.component.tsx, GlossaryTermsV1.component.tsx, GlossaryTermsV1.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:icons, ui:hooks

## ui:components/Glossary/GlossaryTerms/tabs
용어집 용어 상세의 탭들. AssetsTabs 자산 탭과 일괄 작업 결과 처리, GlossaryTermReferences, GlossaryTermSynonyms, RelatedTerms 관련 용어 편집을 다룬다.
- 파일 8개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 6개 바뀜(AssetsTabs.component.tsx, AssetsTabs.interface.ts, GlossaryTermReferences.tsx, GlossaryTermSynonyms.tsx, RelatedTerms.tsx, TermsRowEditor.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/data, ui-core:components/base/buttons

## ui:components/Glossary/GlossaryTerms/tabs/WorkFlowTab
용어집 용어의 워크플로 탭. WorkflowHistory 가 용어 단계를 바꾸는 최근 워크플로 실행(getLatestWorkflowRun)을 보여 준다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(WorkflowHistory.component.tsx, WorkflowHistory.utils.ts); 새 이름: getReadableDefinitions
- 이어진 모듈: schema:governance/workflows, ui:utils, ui:rest, ui-core:icons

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

## ui:components/Glossary/hooks
용어집 폼이 쓰는 훅 모음. 사용자·팀·도메인 선택 옵션, 용어집 생성 서랍 useGlossaryCreateDrawer, 필드 설정, 접수 폼과 커스텀 속성 로딩을 둔다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(useEntityReferenceOptions.tsx, useGlossaryFormFields.ts); 새 이름: SearchEntityReferencePicker, PickerFieldProps, getPickerFieldProps, useUserOptions
- 이어진 모듈: ui:components/Glossary/AddGlossary, ui:utils, ui:rest, ui:components/Glossary/AddGlossaryTermForm

## ui:components/Tag/TagChipTooltip
태그 칩에 툴팁을 붙이는 TagChipTooltip 컴포넌트. 칩이 탭 한 번에 링크로만 이동하도록 툴팁 앵커를 탭 순서 밖의 래퍼에 둔다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagChipTooltip.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/tooltip, ui:components/DataAssets/DataAssetsHeader, ui:components/Tag/TagsViewer

## ui:components/Tag/TagSelector
태그 선택기 TagSelector. getTagDisplayLabel, getTagStyle, buildTagLabelFromResult 로 검색 결과를 태그 라벨로 변환한다.
- 파일 3개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TagSelector.tsx, TagSelector.utils.ts); 새 이름: getTagClassificationLabel
- 이어진 모듈: schema:type, ui-core:components/application/filter-select, ui-core:, ui-core:components/application/form-field

## ui:components/Tag/TagsContainerV2
자산 상세 화면에서 태그와 용어집 용어를 보여주고 편집하는 TagsContainerV2 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TagsContainerV2.interface.ts, TagsContainerV2.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:components/Tag/TagsViewer, schema:type

## ui:components/Tag/TagsViewer
태그 목록을 DisplayType 과 LayoutType 에 맞춰 보여주는 TagsViewer 컴포넌트.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(TagsViewer.interface.ts, TagsViewer.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:components/application/tag, ui:components/Tag/TagsContainerV2, schema:type

## ui:components/common/GlossaryTermPicker
용어집 용어 선택기 GlossaryTermPicker. 용어 트리 변환(convertToTreeNodes), useGlossaryTreeData, 용어집 상호 배타 처리(useGlossaryMutualExclusivity)를 둔다.
- 파일 4개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 3개 바뀜(GlossaryTagSuggestionUtils.tsx, GlossaryTermPicker.tsx, useGlossaryTreeData.tsx); 새 이름: glossaryTermValue, glossaryTermToTreeNode
- 이어진 모듈: ui:utils, schema:entity/data, ui-core:components/application/tree-select, ui:components/Glossary/AddGlossaryTermForm

## ui:components/governance/glossary
용어집(Glossary) 설정을 보여 주는 GlossarySettings 컴포넌트.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossarySettings.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:settings, ui-core:components/base/box, ui-core:components/base/buttons

## ui:components/governance/glossary/GlossaryReview
용어집 AI 제안 검토 UI. ProposalCard, ProposalEvidence, ProposalStatusBadge, GlossaryTermAiDraftNotice 가 에이전트의 제안 용어와 근거를 보여준다.
- 파일 5개
- 이어진 모듈: ui:utils/GlossaryReview, ui:utils, ui-core:components/base/box, ui-core:components/foundations

## ui:components/governance/glossary/GlossaryTermMoveCheck
용어집 용어를 다른 부모 아래로 옮길 수 있는지 서버 검사 결과를 알려주는 GlossaryTermMoveCheckAlert.
- 파일 1개
- 이어진 모듈: schema:api/data, ui-core:components/base/alert, ui-core:components/foundations, ui:components/Glossary/GlossaryTermTab

## ui:components/governance/glossary/GlossaryTermProperties
용어집 용어의 커스텀 속성 UI. 속성 목록·행, 추가·수정·삭제 모달, 타입별 값 입력과 영향 확인 모달을 둔다.
- 파일 21개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermPropertyReferenceValue.tsx); 이름은 그대로
- 이어진 모듈: ui:utils/governance/glossary, schema:type, ui-core:components/foundations, ui-core:components/base/box

## ui:pages/ClassificationVersionPage
분류(Classification)의 버전 변경 이력을 비교해 보여주는 ClassificationVersionPage.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(ClassificationVersionPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui:enums, schema:entity/classification, schema:type

## ui:pages/Glossary/GlossaryLeftPanel
용어집 페이지 왼쪽 패널. GlossaryLeftPanel 이 용어집 목록을 보여주고 선택과 추가를 처리한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 2개 바뀜(GlossaryLeftPanel.component.tsx, GlossaryLeftPanel.interface.ts); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, schema:entity/data, schema:entity/policies

## ui:pages/Glossary/GlossaryPage
용어집 메인 페이지. GlossaryPage.component.tsx 가 용어집과 용어의 목록, 상세 화면을 구성한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryPage.component.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui:enums

## ui:pages/GlossaryTermRelationSettings
용어집 용어 관계 유형 설정 페이지. GlossaryTermRelationSettings 와 RelationshipTypeTable·Form 이 관계 유형을 보여 주고 편집하며, 카디널리티 프리셋 변환과 검증 함수를 둔다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(GlossaryTermRelationSettings.tsx); 이름은 그대로
- 이어진 모듈: schema:entity/data, ui-core:icons, ui:components/discovery/personal-space/Profile/tabs/governance, schema:api/data

## ui:pages/TagPage
개별 태그(Tag) 상세 화면 TagPage. 태그 설명, 연결된 자산, 소유자 등을 보여 주고 수정한다.
- 파일 1개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(TagPage.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, ui-core:icons, ui:constants, ui:enums

## ui:pages/TagsPage
분류(Classification)와 태그 관리 화면 TagsPage. 분류, 태그 생성 드로어와 TagsForm, tagFormFields 의 폼 필드, 태그 삭제 및 이름 변경을 다룬다.
- 파일 6개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 5개 바뀜(ClassificationFormDrawer.tsx, TagFormDrawer.tsx, TagsForm.tsx, TagsPage.tsx, tagFormFields.tsx); 이름은 그대로
- 이어진 모듈: ui:utils, schema:api/classification, schema:entity/classification, ui-core:components/application/form-field
