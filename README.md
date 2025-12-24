# 📄 Local-First Enterprise Doc-Informer

> **보안이 생명인 기업을 위한, 로컬 기반의 안전하고 똑똑한 문서 분석 AI 에이전트**
>
> *Upstage Solar API x Local Vector DB (Chroma)*

## 1. 프로젝트 개요 (Overview)
이 프로젝트는 외부 서버로 문서를 전송하지 않고도, **로컬 환경(Local Machine)**에서 기업의 비즈니스 문서를 안전하게 색인(Indexing)하고 질의응답(Q&A)을 수행하는 RAG(검색 증강 생성) 시스템입니다.

**핵심 가치 (Key Value):**
*   🔒 **Local-First Security**: 민감한 PDF 문서가 로컬 Vector DB에만 저장되어 유출 걱정이 없습니다.
*   🧠 **Enterprise Quality**: Upstage Solar API의 강력한 한국어/영어 처리 능력을 활용하여 정확한 답변을 제공합니다.
*   📊 **Proven Performance**: '감'이 아닌 Ragas 지표를 통해 정량적으로 검증된 성능을 제공합니다.

## 2. 주요 기능 (Key Features)
*   **고품질 데이터 파싱 (Smart Ingestion)**: 단순 텍스트 추출이 아닌, 문서의 헤더와 본문 구조를 이해하고 저장합니다.
*   **정교한 검색 (Advanced Retrieval)**: 단순 유사도 검색을 넘어, MMR(Max Marginal Relevance) 알고리즘으로 다양하고 풍부한 문맥을 찾아냅니다.
*   **신뢰할 수 있는 답변 (Reliable Generation)**: 페이지 인용(Citation)을 의무화하여 할루시네이션을 최소화했습니다.

## 3. 기술 스택 (Tech Stack) - "Local-Lean Stack"
구축 효율성과 보안을 모두 잡은 최적의 조합입니다.

| Category | Technology | Reason |
| :--- | :--- | :--- |
| **UI** | **Streamlit** | Python만으로 빠르게 대시보드 구축 가능 |
| **LLM** | **Upstage Solar API** | 한국어/영어 문서 처리에 특화된 고성능 모델 |
| **Engine** | **LangChain** | 모듈화된 RAG 파이프라인 구성 |
| **Vector DB** | **ChromaDB** | 서버 설치가 필요 없는 파일 기반 로컬 DB |
| **Embedding** | **HuggingFace (BGE)** | 로컬 CPU에서도 빠르게 동작하는 경량 모델 |
| **Eval** | **Ragas** | RAG 파이프라인의 성능 정량 평가 |

## 4. 폴더 구조 (Project Structure)
```bash
local-doc-rag/
├── data/                # [Input] 분석할 PDF 문서들
├── db/                  # [Storage] ChromaDB 로컬 저장소
├── src/
│   ├── ingest.py        # [ETL] 문서 파싱 및 임베딩 적재
│   ├── chain.py         # [Logic] 검색(MMR) 및 답변 생성 로직
│   └── eval.py          # [Test] Ragas 성능 평가 스크립트
├── app.py               # [View] Streamlit 웹 인터페이스
├── .env                 # API Key (Upstage)
└── requirements.txt     # 의존성 패키지
```

## 5. 시작하기 (Quick Start)

### 환경 설정
1. 저장소 클론 (Clone)
    ```bash
    git clone https://github.com/Start-Up-Hyuntae/kocca.git
    cd kocca
    ```
2. 가상환경 생성 및 패키지 설치
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    ```
3. 환경변수 설정
    `.env` 파일을 생성하고 Upstage API Key를 입력하세요.
    ```env
    UPSTAGE_API_KEY=your_api_key_here
    ```

### 실행 방법
1. **데이터 적재 (Ingest)**: `data/` 폴더에 PDF를 넣고 실행합니다.
    ```bash
    python src/ingest.py
    ```
2. **앱 실행 (Run App)**: 웹 대시보드를 켭니다.
    ```bash
    streamlit run app.py
    ```

## 6. 성능 평가 (Evaluation)
이 프로젝트는 **Ragas**를 사용하여 다음 지표를 관리합니다. (목표 점수: 0.8 이상)
*   **Faithfulness (충실도)**: 답변이 주어진 문서 내용에 얼마나 기반하는가?
*   **Answer Relevance (관련성)**: 답변이 질문의 의도와 일치하는가?
