# Product Requirements Document (PRD)

## 1. Project Overview (프로젝트 개요)
- **Project Name**: Local-First Enterprise Doc-Informer
- **Concept**: 외부 서버 전송 없이 로컬 환경에서 비즈니스 문서를 안전하고 정교하게 처리하는 RAG(검색 증강 생성을 통한 질의응답) 시스템.
- **Key Value**: 
    - **Security**: 민감한 기업 문서를 로컬 DB(Chroma)에 저장하여 보안성 확보.
    - **Quality**: Upstage Solar API의 강력한 한국어/영어 처리 능력 활용.
    - **Quantifiable**: Ragas를 통한 정량적 성능 평가로 신뢰성 증명.

## 2. Business Goals & Skill Proof (목표 및 어필 포인트)
이 프로젝트는 단순한 RAG 구현을 넘어, **"엔터프라이즈급 문서 처리 역량"**을 증명하는 것을 목표로 합니다.

| 목표(Goal) | 증명할 역량(Skill Proof) |
| :--- | :--- |
| **고품질 데이터 파싱** | 단순 텍스트 추출을 넘어, 문서의 **계층 구조(Heading, Body)**를 유지하며 Chunking하는 전략적 사고. |
| **정교한 검색(Retrieval)** | Similarity Search 외에 **MMR(Max Marginal Relevance)**을 적용하여 문맥 다양성을 확보하는 알고리즘 이해도. |
| **정확한 답변 생성** | Upstage Solar API 및 System Prompting을 활용한 **할루시네이션(Hallucination) 제어** 능력. |
| **데이터 기반 평가** | '감'이 아닌 **Ragas 지표(Faithfulness, Relevance)**를 통해 성능을 시각적으로 증명하는 객관성. |

## 3. Tech Stack (기술 스택) - "Local-Lean Stack"
- **User Interface**: Streamlit (Python 기반의 경량화된 로컬 웹 대시보드)
- **Engine**: LangChain (RAG 파이프라인 구성)
- **Data Parsing**: PyMuPDF (속도) + Unstructured (구조적 분석)
- **Vector DB**: ChromaDB (Serverless Local Storage, `.db` 파일 관리)
- **Embedding**: HuggingFaceBgeEmbeddings (로컬 CPU 최적화 경량 모델)
- **LLM**: **Upstage Solar API** (Solar-mini)
- **Evaluation**: Ragas (RAG Assessment)

## 4. Key Features & Roadmap (핵심 기능 및 구현 단계)

### Phase 1: Data Ingestion (데이터 증강)
- **기능**: PDF 문서를 업로드하면 제목과 본문을 분리하여 구조화된 형태로 Vector DB에 저장.
- **Input**: 기업 기술 블로그, 금융 보고서, Solar 모델 가이드 (Upstage 관련 문서 추천).
- **Process**: Load -> Split (Structure Aware) -> Embed -> Store (ChromaDB).

### Phase 2: Advanced Retrieval (고급 검색)
- **기능**: 사용자 질문에 대해 가장 관련성 높고 다양한 문맥을 찾아냄.
- **Logic**: 
    - Query Embedding
    - Vector Search (k=5)
    - **MMR Reranking**: 중복된 내용을 제거하고 다양한 정보를 포함하도록 재정렬.

### Phase 3: Reliable Generation (신뢰할 수 있는 답변)
- **기능**: 검색된 문서를 근거로 Solar API가 답변 생성.
- **Prompting**: 
    > "You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. **Always cite the page number.**"

### Phase 4: Performance Evaluation (성능 평가)
- **기능**: 답변 품질을 점수(0.0 ~ 1.0)로 산출하여 UI 또는 터미널에 표시.
- **Metrics**:
    - **Faithfulness**: 답변이 주어진 문맥(Context)에 충실한가?
    - **Answer Relevance**: 답변이 질문의 의도와 맞는가?

## 5. System Architecture (폴더 구조)
```text
local-doc-rag/
├── data/                # [Input] 분석할 PDF 문서들
├── db/                  # [Storage] ChromaDB 로컬 저장소 (git ignore 권장)
├── src/
│   ├── ingest.py        # [ETL] 문서 파싱 및 임베딩 적재
│   ├── chain.py         # [Logic] LangChain RAG 파이프라인 (Retriever + LLM)
│   └── eval.py          # [Test] Ragas 기반 성능 평가 스크립트
├── app.py               # [View] Streamlit 웹 인터페이스
├── .env                 # API Key 관리
└── requirements.txt     # 의존성 패키지 목록
```

## 6. Development Strategy (업스테이지 맞춤 전략)
1.  **Data Selection**: Upstage의 기술 블로그나 논문을 데이터셋으로 활용하여 회사에 대한 관심을 어필.
2.  **Code Styling**: `UpstageEmbeddings`, `ChatUpstage` 등 LangChain 내 공식 통합 클래스를 적극 활용.
3.  **Result Showcase**: README.md 최상단에 "Ragas 평가 점수표"를 배치하여 성능 중심의 개발자임을 강조.
