---
marp: true
theme: gaia
class: lead
backgroundColor: #f5f5f5
backgroundImage: url('https://marp.app/assets/hero-background.svg')
paginate: true
---

# Local-First Enterprise Doc-Informer
## 보안과 성능을 모두 잡은 로컬 문서 AI 에이전트

**Upstage Solar API x Local Vector DB**

---

## 1. Project Overview

**"외부 서버 전송 없는 안전한 기업용 AI"**

- **Project Name**: Local-First Enterprise Doc-Informer
- **Core Concept**: 로컬 환경(Local Machine)에서 비즈니스 문서를 안전하게 처리
- **Key Value**:
    - 🔒 **Security**: 데이터 유출 걱정 없는 로컬 저장 (ChromaDB)
    - 🧠 **Smart**: Upstage Solar API의 강력한 문서 이해력
    - 📊 **Proven**: Ragas 기반의 정량적 성능 검증

---

## 2. Why This Project? (Business Goals)

단순한 RAG 구현이 아닌, **"엔터프라이즈급 역량 증명"**이 목표입니다.

| 목표 (Goal) | 증명할 역량 (Skill Proof) |
| :--- | :--- |
| **High-Quality Parsing** | 문서 구조(Heading/Body)를 고려한 정교한 Chunking |
| **Advanced Retrieval** | MMR 알고리즘을 통한 문맥 다양성 확보 |
| **Hallucination Control** | System Prompting을 통한 근거 기반 답변 |
| **Data-Driven Eval** | '감'이 아닌 '수치'로 증명 (Ragas) |

---

## 3. Tech Stack (Local-Lean Stack)

**효율성과 보안을 최적화한 기술 조합**

- **UI**: Streamlit (Python 기반 경량 대시보드)
- **Engine**: LangChain (RAG 파이프라인)
- **LLM**: **Upstage Solar API** (한국어/영어 특화)
- **Vector DB**: **ChromaDB** (Serverless Local Storage)
- **Embedding**: HuggingFace BGE (Local CPU 최적화)
- **Evaluation**: Ragas (성능 평가 프레임워크)

---

## 4. Key Concept: What is Chunking?

**"AI가 소화할 수 있는 크기로 썰어주기"**

- **청킹(Chunking)이란?**
    - 긴 문서를 의미 있는 작은 '조각(Chunk)'으로 나누는 과정.
- **왜 필요한가?**
    - LLM은 한 번에 읽을 수 있는 양(Context Window)에 제한이 있음.
    - 너무 긴 문서는 검색 정확도를 떨어뜨림.
- **어떻게 하는가?**
    - 단순히 글자 수로 쪼개는 것이 아니라, **문단(Paragraph)이나 제목(Header)** 등 **의미 구조**를 유지하며 자르는 것이 핵심 기술.

---

## 5. Key Concept: What is ChromaDB?

**"내 컴퓨터에 사는 똑똑한 데이터베이스"**

- **ChromaDB(크로마DB)란?**
    - AI용 데이터를 저장하기 위해 설계된 **오픈소스 벡터 데이터베이스**.
- **특징**:
    - **Serverless**: 복잡한 서버 설치 없이 파이썬 라이브러리처럼 파일 형태로 로컬에서 즉시 구동.
    - **Vector Search**: 텍스트를 숫자로 변환(Embedding)하여 저장하므로, 단어가 달라도 **의미가 비슷한(Semantic)** 문서를 찾아낼 수 있음.
    - **Privacy**: 데이터가 외부 클라우드가 아닌 내 로컬 디스크에만 저장됨.

---

## 6. Key Features & Roadmap

### Phase 1: Smart Data Ingestion
- PDF 문서의 구조(제목/본문)를 인식하여 파싱
- 의미 단위 청킹(Chunking) 후 로컬 DB 적재

### Phase 2: Advanced Retrieval
- **MMR (Max Marginal Relevance)** 적용
- 중복 제거 및 다양한 관점의 문맥 추출

---

### Phase 3: Reliable Generation
- **Upstage Solar API** 연동
- "반드시 출처 페이지를 인용하라"는 System Prompt 적용
- 할루시네이션(거짓 답변) 최소화

### Phase 4: Performance Evaluation
- **Faithfulness**: 답변이 문서에 얼마나 충실한가?
- **Answer Relevance**: 질문 의도에 맞는가?
- 점수(0.0~1.0)를 대시보드에 실시간 표시

---

## 7. System Architecture

```text
local-doc-rag/
├── data/       # [Input] 보안 문서 (PDF)
├── db/         # [Storage] 로컬 Vector DB
├── src/
│   ├── ingest.py  # 구조적 파싱
│   ├── chain.py   # 검색 & 생성 로직
│   └── eval.py    # 성능 평가
├── app.py      # [View] Streamlit UI
└── .env        # API Key 관리
```

---

## 8. Conclusion

**Local-First Enterprise Doc-Informer**는
단순한 토이 프로젝트가 아닙니다.

**실제 기업 현장의 문제(보안, 정확성, 평가)**를
가장 효율적인 기술 스택으로 해결하는
**준비된 엔지니어의 솔루션**입니다.

---

# Q & A
Thank You!
