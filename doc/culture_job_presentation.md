---
marp: true
theme: gaia
class: lead
backgroundColor: #000000
color: #ffffff
backgroundImage: url('images/title.png')
paginate: true
style: |
  section {
    font-family: 'Arial', sans-serif;
    text-shadow: 2px 2px 4px #000000;
  }
  h1 {
    font-size: 3em;
    color: #00ffff;
    text-transform: uppercase;
  }
  h2 {
    color: #ffcc00;
  }
---

# Culture-Link AI
## The Future of Cultural Data
### 공공 데이터를 연결하다, 취업의 미래를 열다

---

## 🏛️ 한국콘텐츠진흥원 (KOCCA)
### Korea Creative Content Agency

**설립**: 2009년 5월 7일
**본원**: 전라남도 나주시 교육길 35 (광주전남혁신도시)

**주요 시설**
- 📍 CKL기업지원센터 (서울 중구)
- 📍 콘텐츠인재캠퍼스 (서울 동대문구)
- 📍 DMS방송제작센터 (서울 마포구 상암동)
- 📍 글로벌게임허브센터 (경기 성남 판교)

**미션**: 게임, 방송, 음악, 웹툰 등 콘텐츠 산업 진흥 및 해외 진출 지원

---

## 🌏 한국관광공사 (KTO)
### Korea Tourism Organization

**설립**: 1962년 6월 26일 (국제관광공사 → 1982년 한국관광공사로 개칭)
**본사**: 강원특별자치도 원주시 세계로 10 (원주혁신도시, 2014년 이전)

**주요 거점**
- 📍 서울센터 (구 본사, 서울 중구)
- 📍 전국 관광안내센터 운영

**미션**: 한국 관광 홍보·마케팅 및 관광단지 개발을 통한 국가 경제 발전 기여

---

## 🎬 영화진흥위원회 (KOFIC)
### Korean Film Council

**설립**: 1973년 4월 3일 (영화진흥공사 → 1999년 영화진흥위원회로 개칭)
**본사**: 부산광역시 해운대구 수영강변대로 130 (2013년 부산 이전)

**주요 시설**
- 📍 본사 (지하 1층~지상 5층): 영화자료실, 표준시사실
- 📍 한국영화아카데미 (부산 수영구)
- 📍 교육센터 (서울 마포구)

**미션**: 한국 영화의 질적 향상 및 영화 산업 진흥

---

![bg brightness:0.3](images/problem.png)

## The Problem
### "정보의 홍수 속에서 길을 잃다"

- **흩어진 공고**: 수십 개의 기관 사이트를 매일 배회해야 하는 현실.
- **숨겨진 정보**: HWP 파일 깊숙이 박겨진 '진짜' 정보들.
- **정보의 비대칭**: 누군가는 알고, 나는 모르는 기회들.

---

![bg brightness:0.3](images/solution.png)

## The Solution: **One-View Dashboard**
### "모든 정보를 단 하나의 화면에"

- **Real-Time Feed**: 한콘진, 관광공사 등 주요 기관 공고 실시간 통합.
- **Hot Keyword Cloud**: 지금 공공기관이 주목하는 이슈(ESG, K-Content) 시각화.
- **Job Dictionary**: AI가 요약한 직무별 핵심 역량 가이드.

---

![bg brightness:0.3](images/user_scenario.png)

## User Scenario: **지민씨의 하루**
### "혼란에서 확신으로"

**Before Culture-Link**
- 오전 9시: 한콘진, 관광공사, 영진위... 10개 사이트 순회 시작
- 오후 2시: HWP 파일 100개 다운로드, 하나씩 열어보기
- 저녁 7시: "내가 뭘 본 거지?" 정보 과부하로 포기

**After Culture-Link**
- 오전 9시: Culture-Link 접속 → 내 관심 키워드 "게임 기획" 입력
- 오전 9시 5분: AI가 추천한 딱 3개 공고 확인, 자소서 비교 분석 완료
- 오전 10시: 커피 마시며 여유롭게 지원서 작성 시작 ☕

---

![bg brightness:0.3](images/tech.png)

## The Core Tech: **Hidden Data Parsing**
### "보이지 않는 것을 보게 하다"

> **RAG (Retrieval-Augmented Generation)**

- **HWP/PDF Deep Parsing**: 단순 텍스트가 아닌 문서의 구조를 이해.
- **Deep Search**: 첨부파일 속 숨겨진 '우대사항', '연봉정보' 추출.
- **AI Matching**: 내 자소서와 공고를 비교 분석하여 합격률 예측.

---

![bg brightness:0.3](images/architecture.png)

## Technical Architecture
### "데이터에서 인사이트까지"

```
[Data Sources] → [Processing Layer] → [User Interface]
     ↓                    ↓                   ↓
  공공기관 API        AI 분석 엔진         대시보드
  웹 크롤링          RAG 파이프라인        챗봇
  HWP/PDF 파싱      벡터 DB 검색         알림 시스템
```

**Tech Stack**: Python, LangChain, ChromaDB, Streamlit, Upstage Solar API

---

## Data Collection Strategy
### "어디서, 무엇을, 어떻게"

| 데이터 소스 | 수집 정보 | 수집 방법 |
|:---|:---|:---|
| **알리오(ALIO)** | 채용 경쟁률, 연봉 정보 | 공개 API |
| **기관 홈페이지** | 공고, 보도자료, 사업계획 | 웹 크롤링 |
| **첨부 파일** | 직무기술서, 우대사항 | HWP/PDF 파싱 |
| **뉴스 기사** | 기관 트렌드, 사업 방향 | 키워드 분석 |

**차별점**: 남들이 못 보는 HWP 속 정보를 AI가 자동 추출!

---

## AI 추천 시스템
### "당신만을 위한 맞춤형 공고"

**주요 채용 사이트 통합**
- 🏛️ [한국콘텐츠진흥원](https://kocca.kr) - 콘텐츠 산업 지원
- 🌏 [한국관광공사](https://kto.visitkorea.or.kr) - 관광 진흥
- 🎬 [영화진흥위원회](https://www.kofic.or.kr) - 영화 산업
- 📚 [한국출판문화산업진흥원](https://www.kpipa.or.kr) - 출판 문화

**AI 추천 알고리즘**
1. 사용자 프로필 분석 (학력, 경력, 관심사)
2. 공고 매칭 점수 계산 (0-100점)
3. 상위 3개 공고 + 지원 팁 제공

---

![bg brightness:0.3](images/roadmap.png)

## Development Roadmap
### "3단계 성장 전략"

**Phase 1: MVP (1-2개월)**
- 한콘진, 관광공사 2개 기관 데이터 통합
- 기본 검색 + RAG 챗봇 구현

**Phase 2: Expansion (3-6개월)**
- 10개 문화권 공공기관으로 확대
- 내 스펙 진단 기능, 맞춤형 알림 추가

**Phase 3: Platform (6-12개월)**
- 커뮤니티 기능 (합격 후기, 자소서 공유)
- B2B 모델: 대학 취업지원센터 납품

---

## Why Culture-Link?

| Feature | User Benefit |
| :--- | :--- |
| **Unified Search** | 시간 절약 (Time Efficiency) |
| **Hidden Info** | 정보 격차 해소 (Information Access) |
| **AI Analysis** | 직무 역량 강화 (Career Growth) |

### "데이터로 문화를 연결하는 힘, 여기서 시작됩니다."

---

# Thank You
## Culture-Link AI

*Designed for the Future of Work*
