# TASKS: Local-First Enterprise Doc-Informer

이 문서는 `PRD.md`를 기반으로 한 개발 작업 체크리스트입니다.

## Phase 0: 환경 설정 (Environment Setup)
- [ ] **프로젝트 초기화**
    - [ ] GitHub Repository 생성 및 `git init`
    - [ ] `local-doc-rag` 폴더 구조 생성 (`data/`, `db/`, `src/`)
    - [ ] `.gitignore` 파일 설정 (가상환경, API Key, DB 파일 제외)
- [ ] **가상환경 및 라이브러리 설치**
    - [ ] Python 가상환경 생성 (`python -m venv .venv`)
    - [ ] `requirements.txt` 작성 및 패키지 설치 (`langchain`, `chromadb`, `streamlit`, `pymupdf` 등)
- [ ] **API Key 설정**
    - [ ] `.env` 파일 생성 및 Upstage Solar API Key 발급/저장

## Phase 1: 고성능 데이터 파싱 (Data Ingestion) - `src/ingest.py`
- [ ] **문서 로드 및 파싱**
    - [ ] `data/` 폴더 내 PDF 파일 로드 기능 구현
    - [ ] PyMuPDF/Unstructured 활용하여 Title과 Body를 구분하는 파싱 로직 구현
- [ ] **청킹 (Chunking) 및 임베딩**
    - [ ] 문서 구조를 고려한 Chunking 전략 수립 (RecursiveCharacterTextSplitter 등)
    - [ ] `HuggingFaceBgeEmbeddings` 로컬 임베딩 모델 로드
- [ ] **Vector DB 저장**
    - [ ] ChromaDB 클라이언트 설정 및 임베딩 데이터 적재 (`db/` 폴더)
    - [ ] 저장된 데이터 조회 테스트 (제대로 저장되었는지 확인)

## Phase 2: 검색 엔진 구축 (Retrieval) - `src/chain.py`
- [ ] **기본 검색 구현**
    - [ ] 사용자의 질문(Query)을 벡터화
    - [ ] ChromaDB에서 유사도 기반 검색 (Similarity Search) 구현
- [ ] **고급 검색 (MMR) 적용**
    - [ ] Max Marginal Relevance (MMR) 알고리즘 적용하여 검색 결과 다양성 확보
    - [ ] 검색 결과의 출처(Source Document, Page) 메타데이터 반환 로직

## Phase 3: 답변 생성 및 Solar API 연동 (Generation) - `src/chain.py`
- [ ] **LLM 연동**
    - [ ] `ChatUpstage` (LangChain) 또는 Solar API 연동
    - [ ] System Prompt 작성 (할루시네이션 방지, 페이지 인용 지시)
- [ ] **RAG 체인 완성**
    - [ ] `RetrievalQA` 또는 LCEL(LangChain Expression Language)을 사용하여 Chain 구성
    - [ ] 질문 -> 검색 -> 프롬프트 병합 -> 답변 생성 흐름 테스트

## Phase 4: UI 및 평가 (UI & Evaluation)
- [ ] **Streamlit 대시보드 구현 (`app.py`)**
    - [ ] 파일 업로드 위젯 (선택 사항, Phase 1 연동)
    - [ ] 채팅 인터페이스 (질문 입력 및 답변 출력)
    - [ ] 사이드바에 데이터 소스 표기
- [ ] **정량적 성능 평가 (`src/eval.py`)**
    - [ ] Ragas 라이브러리 설치 및 설정
    - [ ] 테스트용 질문/답변 데이터셋(Ground Truth) 5~10개 준비
    - [ ] Faithfulness, Answer Relevance 점수 계산 및 출력 기능

## Phase 5: 문서화 및 정리
- [ ] `README.md` 작성 (프로젝트 소개, 실행 방법, Ragas 평가 결과표 포함)
- [ ] 최종 코드 리팩토링 및 주석 작성
