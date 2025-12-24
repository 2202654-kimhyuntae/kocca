# Tutorial: Building Local-First Enterprise Doc-Informer

이 튜토리얼은 `TASKS.md`의 각 단계를 실제로 수행하기 위한 **상세 가이드**입니다. 각 Phase별로 필요한 명령어와 핵심 코드 스니펫을 제공합니다.

## Phase 0: 환경 설정 (Environment Setup)

가장 먼저 프로젝트의 기초를 다집니다. 터미널을 열고 순서대로 실행하세요.

### 1. 프로젝트 초기화
```bash
# 프로젝트 폴더 생성 및 이동
mkdir local-doc-rag
cd local-doc-rag

# Git 초기화
git init

# 필요한 폴더 구조 생성
mkdir -p data db src
```

### 2. 가상환경 설정
```bash
# 가상환경 생성 (.venv)
python -m venv .venv

# 가상환경 활성화 (Windows)
.venv\Scripts\activate
# 가상환경 활성화 (Mac/Linux)
# source .venv/bin/activate
```

### 3. 패키지 설치
`requirements.txt` 파일을 생성하고 다음 내용을 붙여넣습니다.
```txt
langchain-community
langchain-chroma
langchain-upstage
chromadb
sentence-transformers
pymupdf
streamlit
python-dotenv
ragas
```

설치 명령어를 실행합니다.
```bash
pip install -r requirements.txt
```

### 4. API 설정
Upstage Console에서 API Key를 발급받으세요. `.env` 파일을 만들고 키를 저장합니다.
```env
UPSTAGE_API_KEY=your_api_key_here_sk_...
```

---

## Phase 1: 고성능 데이터 파싱 (Data Ingestion)

문서를 읽어 벡터 DB에 저장하는 `src/ingest.py`를 작성합니다.

### 핵심 개념: 
단순 `load()`가 아니라, **로컬 경로의 `.db` 파일**로 저장하여 매번 임베딩하는 비용을 아낍니다.

```python
# src/ingest.py (Example)
import os
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def ingest_docs():
    # 1. Load PDF
    loader = PyMuPDFLoader("./data/sample.pdf")
    documents = loader.load()
    
    # 2. Split (Chunking)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    splits = text_splitter.split_documents(documents)
    
    # 3. Embed & Store
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory="./db" # 로컬 저장
    )
    print("Ingestion Complete!")

if __name__ == "__main__":
    ingest_docs()
```

---

## Phase 2 & 3: 검색 및 생성 (Retrieval & Generation)

검색과 답변 생성을 담당하는 `src/chain.py`를 작성합니다.

### 핵심 기술: MMR & System Prompt
```python
# src/chain.py (Example)
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_upstage import ChatUpstage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def get_rag_chain():
    # 1. Load Vector DB
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma(persist_directory="./db", embedding_function=embeddings)
    
    # 2. Retriever (MMR 적용)
    retriever = vectorstore.as_retriever(
        search_type="mmr", 
        search_kwargs={"k": 5, "fetch_k": 10}
    )
    
    # 3. Solar API & Prompt
    llm = ChatUpstage(upstage_api_key=os.getenv("UPSTAGE_API_KEY"))
    
    template = """Answer the question based only on the following context:
    {context}
    
    Question: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    
    # 4. Chain Construction
    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain
```

---

## Phase 4: UI 및 평가 (UI & Evaluation)

### UI: Streamlit (`app.py`)
아주 간단하게 웹 인터페이스를 만듭니다.
```python
# app.py
import streamlit as st
from src.chain import get_rag_chain

st.title("📄 Local Enterprise Doc-Informer")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("문서에 대해 물어보세요"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # RAG Chain 실행
    chain = get_rag_chain()
    response = chain.invoke(prompt)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)
```

이 튜토리얼을 따라 차근차근 진행하시면, 포트폴리오로 제출하기 딱 좋은 **"로컬 기반 AI 문서 처리기"**가 완성됩니다! 🚀
