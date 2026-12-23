# 영역: ontology-rdf

온톨로지 탐색기 OntologyExplorer 의 G6 그래프, 훅, 그래프 변환 유틸을 다루는 UI 영역.

경로 앞의 service:, ui:, ui-core:, schema: 는 줄인 표시다. 고를 때 이대로 적으면 된다.

## ui:components/OntologyExplorer
온톨로지 탐색기(OntologyExplorer) 화면. G6 그래프, 필터와 설정 패널, AI 어시스턴트, 일괄 작성, 가져오기/내보내기, 라이브러리, 쿼리 콘솔, 개념 편집기를 한데 묶는다.
- 파일 64개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, schema:entity/data, ui:utils

## ui:components/OntologyExplorer/hooks
온톨로지 탐색기의 React 훅 모음. useOntologyExplorer 상태, useGraphData 그래프 데이터, useOntologyGraph G6 연동, useOntologyBulkJobs 일괄 작업 조회를 다룬다.
- 파일 8개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/utils, schema:entity/data, ui:rest

## ui:components/OntologyExplorer/utils
온톨로지 그래프 계산 유틸리티. graphBuilders 노드/엣지 생성, studioGraphLayout 배치, relationsGraphRouting 엣지 경로, 관계 유형 색, 내보내기 병합 ontologyExportMerge 를 가진다.
- 파일 16개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/OntologyExplorer/hooks, schema:entity/data, schema:type

## ui:components/SparqlQueryConsole
SPARQL 질의 콘솔. SparqlQueryConsole 이 편집기, 형식과 추론 옵션, 결과 표, 샘플과 저장된 질의를 제공하고 기본 접두어를 정의한다.
- 파일 2개
- ⚠ 설명을 쓴 뒤 코드가 바뀜: 파일 1개 바뀜(SparqlQueryConsole.component.tsx); 이름은 그대로
- 이어진 모듈: ui-core:components/base/buttons, ui-core:icons, ui:hooks, ui:utils

## ui:components/discovery/knowledge-graph
지식 그래프 화면 KnowledgeGraph. 그래프 밴드, 도구 모음, 범례, 푸터, 노드·그룹 인스펙터, 상세 표(KnowledgeGraphDetails), 관계 묶음 문장과 빈 상태를 담당한다.
- 파일 21개
- 이어진 모듈: ui:utils/discovery/knowledge-graph, ui-core:icons, ui-core:components/foundations, ui-core:components/base/buttons

## ui:components/discovery/knowledge-graph/GraphElements
지식 그래프의 노드 요소. CustomNode 가 엔티티 유형별 아이콘과 라벨을 정하고 MemberVisual 이 구성원 아이콘을 그린다.
- 파일 2개
- 이어진 모듈: ui-core:icons, ui:components/discovery/knowledge-graph, ui-core:components/base/avatar, ui:interface/discovery

## ui:components/governance/ontology/AllOntologiesGraphView
모든 온톨로지를 한 그래프로 보여 주는 AllOntologiesGraphView 와 기본 필터·설정 상수.
- 파일 2개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/governance/ontology/OntologyGraphView, schema:entity/data, ui-core:icons

## ui:components/governance/ontology/OntologyAuthoringWorkspace
온톨로지 작성 작업 공간 OntologyAuthoringWorkspace 와 정의 목록 OntologyDefinitionList.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui:enums, ui:utils, ui-core:

## ui:components/governance/ontology/OntologyAxiomEditor
온톨로지 공리 편집기 OntologyAxiomEditor. buildOntologyAxiomRequest 가 폼 상태를 요청으로 바꾸고 isOntologyAxiomReady 가 입력 완료를 검사한다.
- 파일 2개
- 이어진 모듈: schema:api/data, schema:entity/data, ui:utils, ui-core:components/application/form-field

## ui:components/governance/ontology/OntologyAxiomWorkspace
온톨로지 공리 작업 공간 OntologyAxiomWorkspace 화면.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui:utils, ui:components/governance/ontology/OntologyAuthoringWorkspace, ui:components/governance/ontology/OntologyAxiomEditor

## ui:components/governance/ontology/OntologyConceptEditor
온톨로지 개념 편집기 OntologyConceptEditor. conceptRequest, conceptPatch 가 폼 값을 생성·수정 요청으로 바꾸고 매핑 필드를 정의한다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui-core:components/application/form-field, schema:api/data, ui-core:components/base/badges

## ui:components/governance/ontology/OntologyConceptInspector
온톨로지 개념 인스펙터. 개념 자산, 컬럼 바인딩 편집, 속성 바인딩, 라이브 데이터 탐색(getSearchAroundSteps), 상태 라벨을 보여 준다.
- 파일 7개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, ui:utils, ui:utils/governance/ontology

## ui:components/governance/ontology/OntologyCreateDialog
온톨로지를 새로 만드는 OntologyCreateDialog 다이얼로그.
- 파일 1개
- 이어진 모듈: ui:rest, schema:entity/data, ui-core:components/application/modals, ui-core:components/base/alert

## ui:components/governance/ontology/OntologyCreateForm
온톨로지 생성·수정 폼 OntologyCreateForm. derivePrefix, isValidPrefix 로 접두사를 검증하고 ontologyRequest, ontologyPatch 로 요청을 만든다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/form-field, schema:api/data, schema:entity/data, ui:components/Glossary/AddGlossary

## ui:components/governance/ontology/OntologyEmptyCard
온톨로지 목록이 비었을 때 보여 주는 OntologyEmptyCard.
- 파일 1개
- 이어진 모듈: ui-core:components/base/buttons, ui-core:components/base/card, ui-core:icons, ui:components/common/EmptyPlaceholder

## ui:components/governance/ontology/OntologyEmptyState
온톨로지가 없을 때 안내하는 OntologyEmptyState 화면.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui:components/common/EmptyPlaceholder, ui-core:components/foundations, ui:pages/OntologyExplorerPage

## ui:components/governance/ontology/OntologyGraphView
온톨로지 그래프 보기 OntologyGraphView. 모드 탭(GRAPH_MODES), 검색 슬롯 컨텍스트, 네이티브 데이터 모드(OntologyNativeDataMode), 모델 통계를 다룬다.
- 파일 5개
- 이어진 모듈: ui:components/OntologyExplorer, ui:utils/governance/ontology, ui:components/governance/ontology/AllOntologiesGraphView, ui-core:components/base/buttons

## ui:components/governance/ontology/OntologyIriInput
온톨로지 IRI 입력 컴포넌트 OntologyIriInput 과 옵션 타입 OntologyIriOption, OntologyReferenceOptions.
- 파일 2개
- 이어진 모듈: ui:components/OntologyExplorer, ui:components/governance/ontology/OntologyAxiomEditor, schema:entity/data, ui-core:

## ui:components/governance/ontology/OntologyNativeImportDialog
네이티브 온톨로지 가져오기를 하는 OntologyNativeImportDialog 다이얼로그.
- 파일 1개
- 이어진 모듈: ui-core:components/application/modals, ui:components/OntologyExplorer, ui:components/governance/ontology/OntologyReleaseExportModal, ui:pages/OntologyExplorerPage

## ui:components/governance/ontology/OntologyNativeLibraryDetail
온톨로지 스튜디오에서 네이티브 라이브러리 온톨로지의 상세를 보여 주는 컴포넌트. NativeLibraryCompletion 과 resolveNativeLibraryTarget 으로 대상을 정하고 nativeLibraryOntologyRequest 로 요청을 만든다.
- 파일 2개
- 이어진 모듈: schema:api/data, ui:components/OntologyExplorer, ui-core:icons, ui:hooks

## ui:components/governance/ontology/OntologyNewClassPanel
온톨로지에 새 클래스를 추가하는 패널. 이름 검증(isValidLocalName, isAvailableClassName), 상속 속성 계산(inheritedClassProperties), 자체 속성 입력, placeNewClass 로 위치를 정한다.
- 파일 2개
- 이어진 모듈: ui:utils/governance/ontology, ui-core:components/application/form-field, ui-core:components/base/buttons, ui:components/Glossary/AddGlossary

## ui:components/governance/ontology/OntologyPropertyEditor
온톨로지 속성(property)을 만들고 수정하는 편집기. propertyFormValues 로 폼 값을 만들고 propertyRequest 와 propertyPatch 로 생성 요청과 패치를 구성한다.
- 파일 2개
- 이어진 모듈: schema:entity/data, ui-core:components/application/form-field, ui:utils, ui:utils/governance/ontology

## ui:components/governance/ontology/OntologyPublicationModal
온톨로지 릴리스를 게시(publication)하는 모달 화면. 버전과 검토자를 정하고 게시를 요청하는 OntologyPublicationModal 컴포넌트가 있다.
- 파일 1개
- 이어진 모듈: ui-core:icons, ui-core:components/base/buttons, schema:entity/data, ui-core:components/application/modals

## ui:components/governance/ontology/OntologyReleaseExportModal
온톨로지 릴리스 내보내기와 네이티브 가져오기 화면. 내보내기 형식 카드(ONTOLOGY_RELEASE_EXPORT_FORMATS)와 SHACL, 가져오기 파일 검출·파싱 reducer(nativeImportReducer)를 다룬다.
- 파일 8개
- 이어진 모듈: schema:api/data, ui:utils, ui-core:components/base/buttons, ui:hooks

## ui:components/governance/ontology/OntologyReleasePanel
온톨로지 릴리스 패널. 릴리스 단계(ReleaseStage), 상세, 이력, 이벤트, 검증, 검토자, 내보내기, 버전 편집을 보여 주고 deriveReleasePanelView 로 화면 상태를 정한다.
- 파일 11개
- 이어진 모듈: schema:entity/data, ui-core:components/base/box, ui-core:components/base/buttons, ui-core:components/foundations

## ui:components/governance/ontology/OntologyReleasePicker
온톨로지 스튜디오에서 볼 릴리스를 고르는 선택기 컴포넌트 OntologyReleasePicker. 게시된 릴리스 목록에서 하나를 선택한다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/tree-select, ui:utils, schema:entity/data, ui-core:components/base/buttons

## ui:components/governance/ontology/OntologyReviewBanner
온톨로지 검토 중임을 알리는 배너 OntologyReviewBanner. 검토 대상 릴리스의 상태를 스튜디오 상단에 표시한다.
- 파일 1개
- 이어진 모듈: schema:api/data, schema:entity/data, ui-core:components/base/alert, ui-core:components/base/box

## ui:components/governance/ontology/OntologyReviewPanel
온톨로지 릴리스 검토 패널. OntologyReviewPanel 이 정의(OntologyReviewDefinition)와 릴리스(OntologyReviewRelease) 변경 내용을 보여 주며 검토자가 판단하게 한다.
- 파일 3개
- 이어진 모듈: ui-core:components/foundations, ui:rest, ui-core:components/base/alert, ui-core:components/base/box

## ui:components/governance/ontology/OntologyStudioHeader
온톨로지 스튜디오의 상단 헤더. OntologyStudioHeader 가 탭(OntologyStudioTab) 전환과 제목, 주요 동작 버튼을 제공한다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/page-header, ui-core:components/application/tabs, ui-core:components/base/box, ui-core:components/base/divider

## ui:components/governance/ontology/OntologyStudioScopeMenu
온톨로지 스튜디오의 범위(scope) 선택 메뉴. 네이티브 온톨로지, 용어집, 새 온톨로지 중 작업 대상을 고르는 OntologyStudioScopeMenu 컴포넌트다.
- 파일 1개
- 이어진 모듈: ui-core:icons, schema:entity/data, ui-core:components/base/buttons, ui-core:components/base/dropdown

## ui:components/governance/ontology/OntologyStudioSubBar
온톨로지 스튜디오 헤더 아래의 보조 바 OntologyStudioSubBar. 현재 범위와 버전 등 작업 컨텍스트에 맞는 도구와 상태를 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/application/tabs, ui-core:components/foundations, ui:components/governance/ontology/OntologyStudioHeader, ui:hooks

## ui:components/governance/ontology/OntologyStudioWorkspace
온톨로지 스튜디오 작업 영역의 최상위 컴포넌트 OntologyStudioWorkspace. 헤더, 범위, 그래프와 편집 패널을 묶어 구성한다.
- 파일 1개
- 이어진 모듈: schema:entity/data, ui-core:components/application/tabs, ui-core:components/base/box, ui-core:components/foundations

## ui:components/governance/ontology/OntologyTasksDrawer
온톨로지 작업(task) 서랍. OntologyTasksDrawer 가 목록을, OntologyTaskDetail 이 상세를, OntologyTaskThread 가 검토 결정과 댓글 스레드(buildThreadEntries)를 보여 준다.
- 파일 4개
- 이어진 모듈: ui:utils, schema:api/data, schema:entity/tasks, ui-core:components/base/badges

## ui:components/governance/ontology/OntologyVersionChip
온톨로지의 현재 버전을 칩으로 표시하는 OntologyVersionChip 컴포넌트. 게시 버전이나 작업 중 상태를 간단히 나타낸다.
- 파일 1개
- 이어진 모듈: schema:type, ui-core:components/base/buttons, ui:components/governance/ontology/OntologyReleasePanel, ui:pages/OntologyExplorerPage

## ui:context/OntologyDraft
온톨로지 초안(draft) 상태를 공유하는 React 컨텍스트. OntologyDraftContext 와 OntologyDraftProvider 가 편집 중인 변경을 하위 컴포넌트에 전달한다.
- 파일 2개
- 이어진 모듈: ui-core:components/application/modals, ui-core:components/base/buttons, ui:components/governance/ontology/OntologyGraphView, ui:hooks

## ui:pages/SparqlPlayground
SPARQL 쿼리 플레이그라운드 페이지. SparqlPlayground.component 가 쿼리를 입력해 RDF 저장소에 실행하고 추론 수준을 골라 결과를 보여 준다.
- 파일 1개
- 이어진 모듈: ui-core:components/base/badges, ui-core:components/base/card, ui-core:components/foundations, ui-core:icons
